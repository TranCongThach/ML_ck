# Bàn giao thành viên C · Dev/Val và Test

Phần C nằm sau `END_MEMBER_B` trong [notebook chung](../../Grid_Based_Clustering_Final.ipynb). Giữ `DEVELOPMENT_MODE` và chạy từ đầu. Nhãn đối chứng cho từng sự kiện được tái tạo cục bộ trong `results/member-c-dev-val/` và kiểm join bằng helper của A.

| Việc | Bằng chứng |
|---|---|
| C01 · Kiểm đầu vào | [Số lượng, scope và provenance](../../results/member-c-dev-val/input-check.csv) |
| C02–C03 · Hai mô hình đối chứng | [Toàn bộ 44 lượt theo cấu hình và scope](../../results/member-c-dev-val/baseline-sweep.csv) và [ứng viên Dev/Val](../../results/member-c-dev-val/baseline-candidates.csv) |
| C04 · Khung đánh giá | Metric chính đề xuất là Silhouette Euclid trên điểm đã gán. Điểm chọn là `coverage × silhouette − (1 − coverage)`. Cấu hình cần có điểm hợp lệ ở cả Dev và Val. Xếp ưu tiên theo điểm Val rồi Dev. |

Đọc Silhouette, DBI và WCSS cùng độ bao phủ và số điểm đã gán. Runtime đo trung vị ba lần `fit_predict` trên một luồng, gồm bước phân cụm và gán nhãn. Grid do B đo có thể cần đo lại theo cùng giao thức runtime trước khi so sánh.

Lượt xác minh phần C chạy các ô notebook theo thứ tự trên Windows với Python 3.12.16, NumPy 2.5.4, pandas 3.0.1 và scikit-learn 1.9.1. Môi trường này khác phiên bản Python và pandas khuyến nghị trong README. Các mốc thời gian chỉ áp dụng cho môi trường đo này.

| Ứng viên | Số cụm Val | Bao phủ Val | Silhouette Val | Điểm xếp hạng Val |
|---|---:|---:|---:|---:|
| K-Means, K=2 | 2 | 100,00% | 0,4397 | 0,4397 |
| DBSCAN, eps=0,03 và min_samples=30 | 5 | 87,10% | −0,0143 | −0,1415 |

DBSCAN là ứng viên đứng đầu trong dải DBSCAN đã thử. Điểm âm trên Val cho thấy cần đọc chất lượng của các cụm cùng số điểm bị bỏ lại. Bảng này chỉ dùng cho lựa chọn trước freeze.

## C05 · Gate B và cấu hình khóa

Người dùng xác nhận có quyền chốt Gate B và cho phép thực hiện vào 12/12/2026. [Hồ sơ đã duyệt](configuration-freeze.json) được commit tại `253cc60` trước khi tính bất kỳ chỉ số Test nào. Cấu hình giữ theo lựa chọn Dev/Val.

- Grid 15×15, hệ số 0,75, kết nối chung cạnh. Ngưỡng Test là `ceil(0,75 × 8344 / 225) = 28` điểm/ô.
- K-Means dùng K = 2, seed 42 và 20 lần khởi tạo mỗi lượt fit.
- DBSCAN dùng eps = 0,03 trên tọa độ chuẩn hóa và min_samples = 30.

## C06–C07 · So sánh trên Test

Cả ba mô hình phân cụm độc lập trên cùng 8.344 điểm bắt đầu đường chuyền thuộc 10 trận Test trong split 1.0. Bước lựa chọn tham số kết thúc trước Test. Bao phủ là số điểm được gán cụm chia cho 8.344. Silhouette, Davies–Bouldin và WCSS tính trên phần được gán của mỗi mô hình. Runtime tính bằng giây, là trung vị ba lượt phân cụm và gán nhãn trên một luồng, ngoài thời gian đo chỉ số.

| Mô hình | Cụm | Đã gán | Nhiễu | Bao phủ | Silhouette ↑ | DBI ↓ | WCSS | Runtime (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Grid 2D | 2 | 7.174 | 1.170 | 85,98% | 0,1459 | 0,9730 | 736,9732 | 0,0002 |
| K-Means | 2 | 8.344 | 0 | 100,00% | 0,4350 | 0,9254 | 522,6204 | 0,0371 |
| DBSCAN | 4 | 6.801 | 1.543 | 81,51% | 0,1385 | 0,7922 | 465,9913 | 0,0590 |

K-Means đạt Silhouette cao nhất và gán toàn bộ điểm trong lần đánh giá này. DBSCAN có DBI thấp nhất trên phần điểm mà mô hình gán được. Grid cho phép diễn giải kết quả theo các ô sân đủ mật độ và các ô liền cạnh. Silhouette và DBI phản ánh hình học của các nhóm đã gán theo định nghĩa từng chỉ số. So sánh WCSS cần đọc cùng số cụm và số điểm đã gán vì hai yếu tố đó khác nhau giữa các mô hình.

## C08–C09 · Hồ sơ kết quả và tích hợp

- [Bảng chỉ số và cấu hình](../../results/member-c-test/metrics.csv) và [nhãn theo event_id](../../results/member-c-test/labels.csv.gz). Nhãn `-1` là nhiễu. File nhãn có 25.032 dòng dữ liệu, đúng 8.344 ID duy nhất cho mỗi mô hình và cùng tập ID giữa ba mô hình.
- Đối chiếu kết quả với freeze theo phạm vi, cấu hình, số dòng, phiên bản schema, hash nguồn và hash membership. Số cụm, số điểm đã gán và số nhiễu trong bảng khớp file nhãn.
- Lượt ghép A/B/C ban đầu qua 100 ca kiểm. Bản nộp có thêm A Final, qua 104 ca kiểm, có bảng Test, hình cụm và thảo luận mô hình dưới mục đánh giá. Để tái lập Test, đặt biến `ML_CK_TEST_OUTPUT` tới thư mục mới và đặt `INCLUDE_FINAL_REPORT = False` nếu chỉ chạy lượt Test. [Notebook nộp](../../Grid_Based_Clustering_Final.ipynb) · [Bàn giao tích hợp](../../results/final/FINAL_HANDOFF.md)

SHA-256 của hai tệp kết quả đã khóa:

- `metrics.csv` → `8eb12cadc71244d1fcbffb65ff040a3bc5dc90045c82e170281b01f0d91f188f`
- `labels.csv.gz` → `2fa24bab208ca3e7f3d75dc763d307aeccad9d2fe67348004fb5f5a45b05ede3`
