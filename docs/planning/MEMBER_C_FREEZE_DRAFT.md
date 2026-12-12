# C05 · Hồ sơ đề xuất khóa cấu hình

**Trạng thái: hồ sơ B07 đã chuẩn bị, chờ nhóm duyệt. Gate B và Gate C vẫn đóng.** Hồ sơ dùng kết quả Development và Validation. Test chưa được dùng để chọn tham số hoặc chạy mô hình. Xem [bàn giao B07](MEMBER_B07_HANDOFF.md) và [cấu hình máy đọc](configuration-freeze-draft.json).

## Cấu hình đề xuất

| Mô hình | Cấu hình đề xuất | Điểm Dev | Điểm Val | Cụm Val | Bao phủ Val | Silhouette Val |
|---|---|---:|---:|---:|---:|---:|
| Grid 2D | b=15, alpha=0.75, kết nối 4 hướng | -0.0202 | -0.0319 | 2 | 86.33% | 0.1214 |
| K-Means | K=2, seed=42, n_init=20 | 0.4244 | 0.4397 | 2 | 100.00% | 0.4397 |
| DBSCAN | eps=0.03, min_samples=30 | -0.1933 | -0.1415 | 5 | 87.10% | -0.0143 |

Đã xếp lại 54 cấu hình Grid tương đối, kết nối 4 hướng. Có 33 cấu hình tính được Silhouette trên cả hai tập. Grid 15×15, alpha=0,75 đứng đầu theo điểm Val trong nhóm đó và trùng ứng viên tạm của B. Ngưỡng Grid theo scope là `ceil(alpha * N / b^2)`, lần lượt 89 trên Dev và 30 trên Val. K-Means và DBSCAN dùng khoảng cách Euclid, trên tọa độ điểm đầu chuẩn hóa như Grid.

## Giao thức đề xuất

- Xếp hạng theo `coverage × silhouette − (1 − coverage)`, ưu tiên Val rồi Dev. Silhouette, DBI tính trên điểm đã gán khi có ít nhất hai cụm và số điểm đã gán lớn hơn số cụm. Báo N/A nếu điều kiện không đạt.
- Coverage và noise ratio dùng toàn bộ đầu vào làm mẫu số. WCSS dùng điểm đã gán và tâm trung bình của từng cụm. So WCSS cùng số cụm và coverage. K-Means dùng seed 42, Grid và DBSCAN giữ thứ tự input cố định theo Data Contract.
- Đề xuất đo runtime trung vị ba lượt trên một luồng, gồm phân cụm và gán nhãn, tách phần tính chỉ số. Cần thống nhất môi trường và cách đo Grid trước khi so tốc độ. Runtime Dev/Val đã lưu từ B và C chưa dùng để xếp hạng tốc độ giữa mô hình.
- Sau khi mở Gate B, thực hiện một lượt đánh giá theo Protocol 1 trên cùng Test. Các lần lặp đo thời gian chỉ dùng cấu hình đã khóa, không dùng để đổi tham số hay chọn nhãn.

## Nguồn đối chiếu

- [Snapshot A](https://github.com/TranCongThach/ML_ck/commit/17aef6c47546209ef03a6851b9758a2b836bb352)
- [Bảng Grid của B](https://github.com/TranCongThach/ML_ck/blob/185694ab0f32097e4e1b35eaf06eef58fd068295/results/member-b-dev-val/grid-sweep-dev-val.csv)
- [Kết quả đối chứng](https://github.com/TranCongThach/ML_ck/tree/7bdba2fcc1cb92935a6b9c1a9d7430843dea25a3/results/member-c-dev-val)
- Data Contract: `passes21-v1-draft`. Split: `1.0`.
- SHA-256 nguồn: `2ebf16ab36601fe910d1fd6e42aab9c241ffd577bc89ce51826fe780c449a4ef`.
- SHA-256 membership: `1d0f6b23c78a74f62b2ed9051bf1d618654578611cd2d15bfd948ad0668f6775`.

## Điều kiện chuyển sang đánh giá cuối

**Kiểm tra tương thích trước tích hợp:** Chạy phần chuẩn bị dữ liệu của nhánh B và ba cấu hình ứng viên trên cùng 8.718 điểm Validation. Số cụm lần lượt là 2, 2 và 5. Silhouette lần lượt là 0,1213798681, 0,4397154163 và −0,0142606339, khớp các log Dev/Val trong dung sai 1e-8. Phép kiểm dùng ba cấu hình đại diện, chưa chạy lại toàn bộ lượt quét của B/C trong notebook ghép.

Git báo xung đột ở notebook và `.gitignore` khi ghép hai nhánh. Khi tích hợp, đối chiếu theo ID và chủ sở hữu của từng cell. Nhánh B có thay đổi ở 11 cell của A, gồm xử lý biên lưới và kiểm phiên bản NumPy. Giữ các cell C sau `END_MEMBER_B` và để A rà thay đổi phần dữ liệu trước khi cập nhật notebook chung.

1. B xác nhận cấu hình Grid và bàn giao B07. Nhóm xác nhận metric, cách đo runtime và hồ sơ freeze.
2. Khi Gate B mở, B08 chạy Grid Test. C06 chạy đối chứng trên cùng scope và kiểm nhãn theo event_id.
3. C07–C08 tổng hợp, đối chiếu cấu hình và provenance rồi khóa kết quả. C09 tích hợp sau khi nhận bàn giao cuối của A và B.
