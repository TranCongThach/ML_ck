"""Reproduce and compare Member A Final in two isolated Jupyter kernels."""

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from jupyter_client import KernelManager
from nbclient import NotebookClient
from nbconvert import HTMLExporter


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = Path("Grid_Based_Clustering_Final.ipynb")
EVIDENCE = Path("results/final/member-a")
FREEZE = "docs/planning/configuration-freeze.json"
INPUTS = (
    "data/raw/events/events_European_Championship.json",
    "data/processed/passes_cleaned.csv",
    "results/final-a-verification/splits/euro2016-split-v1.0.csv",
    FREEZE,
    "results/member-c-test/metrics.csv",
    "results/member-c-test/labels.csv.gz",
    "requirements.txt",
    "requirements-notebook.txt",
)
A_FINAL_CELLS = {
    "final-gate-code", "final-a10-a13-code", "final-a11-code", "final-a12-code", "final-a13-code",
}

# This cell runs in both kernels before the executed notebooks are saved.
# It uses notebook variables and exports the same artifacts in either run.
EXPORT_CELL = """
import gzip

output = Path('member-a-evidence')
output.mkdir()
for scope, frame in scope_views.items():
    slug = scope.lower().replace(' ', '-')
    data = frame.to_csv(index=False, lineterminator='\\n').encode('utf-8')
    (output / f'passes-{slug}.csv.gz').write_bytes(gzip.compress(data, mtime=0))

test_join = join_final_labels(scope_views['Test'], pd.read_csv(FINAL_TEST_DIR / 'labels.csv.gz'), final_freeze)
tables = {
    'scope-overview': final_overview,
    'by-team': final_eda_groups['team_id'],
    'by-period': final_eda_groups['match_period'],
    'pearson': corr_full['pearson'],
    'spearman': corr_full['spearman'],
    'correlation-n': corr_full['n'],
    'e1-sensitivity': final_e1_sensitivity,
    'correlation-by-match': final_corr_by_match,
    'baseline-other49': final_comparison,
    'other49-distribution': final_other_distribution,
    'occupancy-by-match': final_grid_by_match,
    'test-label-join': test_join[['event_id', 'grid_cluster', 'kmeans_cluster', 'dbscan_cluster']],
}
for name, table in tables.items():
    table.to_csv(output / f'{name}.csv', index=name not in ('test-label-join', 'correlation-by-match'),
                 lineterminator='\\n')

packages = ('numpy', 'pandas', 'matplotlib', 'scipy', 'scikit-learn', 'ipykernel')
run_info = dict(
    provenance=early_provenance,
    scopes={scope: list(frame.shape) for scope, frame in scope_views.items()},
    environment={'python': sys.version.split()[0], **{p: installed_version(p) for p in packages}},
    feature_order=list(FEATURE_COLUMNS),
    protocol=final_freeze['protocol_version'],
    figures={name: count for name, count in EDA_LAYOUT.items() if name.startswith('final-')},
)
(output / 'run.json').write_text(json.dumps(run_info), encoding='utf-8')
"""


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hash_manifest_input(root, relative):
    data = (root / relative).read_bytes()
    if relative == FREEZE:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def summarize_execution(notebook):
    cells = [cell for cell in notebook.cells if cell.cell_type == "code" and cell.source.strip()]
    outputs = [output for cell in cells for output in cell.outputs]
    if [cell.execution_count for cell in cells] != list(range(1, len(cells) + 1)):
        raise ValueError("The notebook did not execute in order.")
    if any(output.output_type == "error" for output in outputs):
        raise ValueError("An executed cell contains an error.")
    streams = "".join(output.text for output in outputs if output.output_type == "stream")
    suites = re.findall(r"Ran (\d+) tests? in [\d.]+s\s+OK", streams)
    return {
        "executed_cells": len(cells),
        "tests": sum(map(int, suites)),
        "figures": sum("image/png" in output.get("data", {}) for output in outputs),
        "tables": sum("<table" in output.get("data", {}).get("text/html", "") for output in outputs),
    }


def execute(work, source, inputs, member_a_only):
    for relative in inputs:
        destination = work / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / relative, destination)
    if any(hash_file(work / relative) != digest for relative, digest in inputs.items()):
        raise ValueError("A staged input differs from the source snapshot.")

    notebook = nbformat.read(io.StringIO(source), as_version=4)
    if member_a_only:
        notebook.cells = [
            cell for cell in notebook.cells
            if "member-a" in cell.metadata.get("tags", []) or cell.id in A_FINAL_CELLS
        ]
    notebook.cells.append(nbformat.v4.new_code_cell(EXPORT_CELL, id="verification-export"))
    kernel = KernelManager(kernel_name="python3")
    kernel.kernel_spec.argv[0] = sys.executable
    env = os.environ.copy()
    env.pop("ML_CK_TEST_OUTPUT", None)
    env.update(
        PYTHONDONTWRITEBYTECODE="1", MPLCONFIGDIR=str(work / "mpl-config"),
        OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
    )
    label = "Member A" if member_a_only else "Integrated"

    def progress(cell, **_):
        if cell.cell_type == "code" and cell.source.strip():
            print(f"{label}: {cell.id}", flush=True)

    NotebookClient(notebook, km=kernel, timeout=600, record_timing=False, on_cell_start=progress).execute(
        cwd=str(work), env=env, cleanup_kc=True,
    )
    notebook.cells.pop()
    nbformat.validate(notebook)
    if any(hash_file(work / relative) != digest for relative, digest in inputs.items()):
        raise ValueError(f"{label} run changed a protected input.")
    evidence = work / "member-a-evidence"
    info = json.loads((evidence / "run.json").read_bytes())
    outputs = {path.name: hash_file(path) for path in sorted(evidence.iterdir()) if path.name != "run.json"}
    if any(info["figures"].values()):
        raise ValueError(f"{label} run produced clipped annotations: {info['figures']}")
    return notebook, info, outputs


def main(output_dir):
    if output_dir.exists():
        raise FileExistsError(f"Choose a new output directory: {output_dir}")
    source_path = ROOT / NOTEBOOK
    source_bytes = source_path.read_bytes()
    inputs = {relative: hash_file(ROOT / relative) for relative in INPUTS}
    with TemporaryDirectory(prefix="member-a-final-") as temporary:
        work = Path(temporary)
        integrated, all_info, all_outputs = execute(work / "integrated", source_bytes.decode("utf-8"), inputs, False)
        member_a, a_info, a_outputs = execute(work / "member-a", source_bytes.decode("utf-8"), inputs, True)
        if any(all_info[key] != a_info[key] for key in ("provenance", "scopes", "environment", "feature_order", "protocol")):
            raise ValueError("The two kernels disagree on data provenance, scope, or environment.")
        mismatches = sorted(name for name in all_outputs.keys() | a_outputs.keys()
                            if all_outputs.get(name) != a_outputs.get(name))
        if mismatches or len(all_outputs) != 18:
            raise ValueError(f"Expected 18 matching exports. Mismatches: {mismatches}")
        if source_path.read_bytes() != source_bytes or any(hash_file(ROOT / p) != h for p, h in inputs.items()):
            raise ValueError("A source file changed while the comparison was running.")
        integrated_stats = summarize_execution(integrated)
        a_stats = summarize_execution(member_a)
        if integrated_stats["tests"] != 104 or a_stats["tests"] != 93:
            raise ValueError(f"Unexpected test counts: {integrated_stats}, {a_stats}")
        if "Baseline parity: PASS" not in "".join(
            o.text for c in integrated.cells if c.id == "a03-code" for o in c.outputs if o.output_type == "stream"
        ):
            raise ValueError("The integrated run did not report baseline parity PASS.")

        clean_root = work / "integrated"
        freeze = json.loads((clean_root / FREEZE).read_bytes())
        output_dir.mkdir(parents=True)
        (output_dir / EVIDENCE).mkdir(parents=True)
        for name in all_outputs:
            shutil.copy2(work / "integrated" / "member-a-evidence" / name, output_dir / EVIDENCE / name)
        a_path = EVIDENCE / "executed-member-a.ipynb"
        nbformat.write(integrated, output_dir / NOTEBOOK)
        nbformat.write(member_a, output_dir / a_path)
        html = NOTEBOOK.with_suffix(".html").name
        (output_dir / "results/final" / html).write_text(HTMLExporter().from_notebook_node(integrated)[0], encoding="utf-8")
        manifest = {
            "status": "PASS",
            "scope": "Member A Final",
            "schema_version": all_info["provenance"]["schema_version"],
            "provenance": all_info["provenance"],
            "environment": all_info["environment"],
            "feature_order": all_info["feature_order"],
            "scope_shapes": all_info["scopes"],
            "protocol_version": all_info["protocol"],
            "frozen_configuration": freeze["models"],
            "verification": {
                "independent_kernels": 2,
                "identical_csv_between_runs": len(all_outputs),
                "inputs_match_before_and_after_both_runs": True,
                "integrated": integrated_stats,
                "member_a": a_stats,
                "baseline_parity": "PASS",
            },
            "input_digest_policy": {FREEZE: "SHA-256 after normalizing CRLF to LF"},
            "inputs": {p: hash_manifest_input(clean_root, p) for p in inputs},
            "outputs": {(EVIDENCE / name).as_posix(): digest for name, digest in all_outputs.items()},
            "verified_notebooks": {p.as_posix(): hash_file(output_dir / p) for p in (NOTEBOOK, a_path)},
        }
        (output_dir / EVIDENCE / "run_manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
        )
    print(f"PASS: {len(all_outputs)} byte-identical CSV exports. Evidence: {output_dir / EVIDENCE}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path, help="New directory for the verified notebooks and CSVs.")
    main(parser.parse_args().output_dir.resolve())
