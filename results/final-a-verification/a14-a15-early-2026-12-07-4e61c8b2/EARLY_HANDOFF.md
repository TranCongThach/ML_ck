# Early Data Handoff · Thành viên A

**Gói kỹ thuật READY · Giao diện nhóm PENDING · Phát hành NOT_RELEASED.** Phiên bản `passes21-v1-draft`. Người dùng đã duyệt kế thừa phân công và quy ước nhãn. B/C xác nhận tiếp nhận giao diện và người dùng duyệt phát hành. Tuning và Configuration Freeze diễn ra sau khi nhận gói Dev/Val.

## Tệp và đầu vào cần dùng

| Tệp | Mục đích |
|---|---|
| [Notebook nguồn](../../../Grid_Based_Clustering_Final.ipynb) | Tạo Dev/Val và chạy kiểm Early tại Section A13–A15. |
| [Data Contract](../../../docs/DATA_CONTRACT.md) · [Giao thức](../../../docs/planning/EXPERIMENTAL_PROTOCOL_DRAFT.md) | Schema 21 cột, feature, mask, ID, nhãn và thứ tự các gate. |
| [Split manifest v1.0](../splits/euro2016-split-v1.0.csv) | Membership, seed, RNG, snapshot và checksum. |
| [DQ Dev/Val](dev-val-quality.csv) · [Kiểm chứng contract](CONTRACT_VERIFICATION.md) | Row accounting, cờ E1–E6, số mask hợp lệ và kết quả kiểm Early. |
| [Hình Development](../development-a10-a13-2026-12-07/run-7e8eec71/) | Tám tệp PNG 01–08 mô tả dữ liệu Development, correlation, cross-match và occupancy. |
| [Requirements notebook](../../../requirements-notebook.txt) · [Requirements cơ sở](../../../requirements.txt) | Các bản ghim cho Windows Python 3.13.14. |
| [JSON Euro gốc](../../../data/raw/events/events_European_Championship.json) · [CSV fixture](../../../data/processed/passes_cleaned.csv) | Raw và đầu vào parity baseline. Hash nằm trong Data Contract. |

Giữ bố cục tương đối. Cài `requirements-notebook.txt` với Windows Python 3.13.14 và chạy `python -m pip check` trong môi trường của mình. Từ root, mở notebook với kernel tương ứng, giữ `RUN_MODE = 'DEVELOPMENT_MODE'` và chạy từng phần A đến hết Section A15 Early. Notebook tự tạo view, X, ID và mask trong kernel.

## B · Dev/Val và trả nhãn

- Dùng `X_dev` / `event_ids_dev` và `X_val` / `event_ids_val`. `early_inputs` chứa X, ID, mask và metadata theo scope. `X_2D` / `event_ids_2d` trỏ Development. Dùng thứ tự `[x_start_n, y_start_n]` và giữ ID int64.
- Mỗi lần chạy xuất `event_id` và một `cluster_label` số nguyên cho mọi điểm vào. Grid 2D và DBSCAN dùng `-1` cho noise, K-Means chỉ dùng nhãn không âm. Giữ noise trong bảng sạch, kiểm kiểu/miền ở bên tạo nhãn. B/C gắn thuật toán, cấu hình, version protocol và metadata scope/contract/snapshot/split của lần chạy.
- B sở hữu Grid 2D, tham số, nhãn và hình mô hình. Dùng 4-neighbor theo kế thừa. Tham số giữa kỳ là mốc lịch sử. B và C phối hợp khóa cấu hình trước Test.

## C · Nhận nhãn, so sánh và tích hợp

- Dùng cùng X, ID và scope cho các mô hình. Với Dev, gọi `join_cluster_labels(df_passes_dev, early_inputs['Development'], labels, label_metadata)`. Với Val dùng view và prepared của Validation. Dùng metadata thực tế của lượt tạo nhãn để helper đối chiếu. Nếu ghép kết quả ba mô hình vào một bảng, dùng `grid_cluster`, `kmeans_cluster`, `dbscan_cluster` cho ba cột riêng.
- Mask gắn `event_id` theo thứ tự view. `start_valid` gồm E1. `end_valid` áp dụng khi cần điểm cuối. `direction_valid` còn yêu cầu độ dài dương. `outcome_known` dùng mô tả kết quả chuyền. Outcome nằm ngoài nhãn tham chiếu của phân cụm.
- Theo phân công người dùng duyệt, C tích hợp notebook mỗi lượt. A bàn giao cell `member-a` trước marker duy nhất `END_MEMBER_A`; C tích hợp B/C sau marker. Khi ghép kiểm ID, loại, source, thứ tự, tag, output phần A, tương thích version contract và thứ tự thực thi. Mọi sửa logic A cần A duyệt.
- Test chỉ cho A kiểm toàn vẹn trong Early. Sau Configuration Freeze, Protocol 1 chạy riêng trên Test với cấu hình đã khóa. Phân tích Full Euro và Other49 chờ Evaluation Locked. Kernel chung đọc raw, nên giới hạn Test là kiểm soát workflow.

## Xác nhận còn chờ

B/C xác nhận giao diện `passes21-v1-draft`, định dạng artifact/provenance, và C xác nhận tiếp nhận tích hợp. Sau đó người dùng duyệt phát hành gói Early. B/C chốt tham số, metric chính, chính sách mẫu, WCSS, runtime, seeds và hồ sơ freeze trước Test.
