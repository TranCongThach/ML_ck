# Kiểm chứng Data Contract · A14–A15 Early

**Run `a14-a15-early-2026-12-07-4e61c8b2`.** Kernel Windows Python 3.13.14 chạy 30 cell code từ A00 đến A15 Early. `pip check` đạt. Notebook nguồn và executed notebook hợp lệ theo nbformat. Bố cục sạch chỉ cần notebook, hai tệp dữ liệu đầu vào, manifest và hai tệp requirements. Dùng cùng môi trường Windows đã kiểm để chạy đủ 30 cell trong lượt bố cục sạch.

| Scope | Matches | Rows | X Shape | X Dtype | ID Shape | ID Dtype | Status |
|---|---:|---:|---|---|---|---|---|
| Development | 31 | 26.633 | (26633, 2) | float64 | (26633,) | int64 | PASS |
| Validation | 10 | 8.718 | (8718, 2) | float64 | (8718,) | int64 | PASS |
| Test | 10 | 8.344 | (8344, 2) | float64 | (8344,) | int64 | PASS · kiểm toàn vẹn |

- **Contract `passes21-v1-draft`.** Hai feature `x_start_n`, `y_start_n` hữu hạn trong [0,1]. X, ID duy nhất và bốn mask bool cùng thứ tự với view. E1 tiếp tục hợp lệ cho tọa độ đầu. Gate kiểm tập trận và event ID rời nhau, hợp lại bằng Full Euro, và đối chiếu từng event với trận trong nguồn đã chuẩn bị.
- **Fixture Early 31/31.** Join 1:1 đầy đủ và đảo thứ tự đạt. Thiếu/thừa/trùng, ID sai dtype, label thiếu, scope/version/snapshot/split sai bị từ chối. Fixture dùng nhãn tổng hợp. Nhãn nghiên cứu thật chưa được B/C cung cấp.
- **Hồi quy 56/56.** Full Euro 43.695×21, baseline 1.782×21, 0 ô lệch. Bốn mask theo sáu scope giữ nguyên digest. DQ, correlation, cross-match và occupancy Development khớp mốc Windows Recovery. Đối chiếu 4.761 giá trị ở `rtol=0`, `atol=1e-12`, sai số tối đa quan sát bằng 0. Tám PNG Development trùng byte.
- **Lineage.** Split 1.0, seed 20261207, PCG64, membership SHA-256 `1d0f6b23c78a74f62b2ed9051bf1d618654578611cd2d15bfd948ad0668f6775`. Manifest CSV SHA-256 `5c91dcfbda69e0de9647e5668bcaf315975fedccf8f099c7de7942c9671012e1`. Hash raw và CSV fixture khớp [Data Contract](../../../docs/DATA_CONTRACT.md).

Gate A PASS. Gate B/C CLOSED. Technical handoff READY. Team interface PENDING. Early handoff NOT_RELEASED. Full Euro Analysis và Final Member A Verification NOT_RUN. Xem [hướng dẫn Dev/Val](EARLY_HANDOFF.md).
