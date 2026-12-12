# Bàn giao thành viên C · Dev/Val

Phần C nằm sau `END_MEMBER_A` trong [notebook chung](../../Grid_Based_Clustering_Final.ipynb). Giữ `DEVELOPMENT_MODE` và chạy từ đầu. Nhãn đối chứng cho từng sự kiện được tái tạo cục bộ trong `results/member-c-dev-val/` và kiểm join bằng helper của A.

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

**C05 · Chuẩn bị freeze.** Xác nhận quy tắc C04 với B, nhận cấu hình Grid B07 và đối chiếu schema, snapshot, split và membership hash. Ghi cấu hình và seed của cả ba mô hình, quy ước nhiễu, tập tính chỉ số, cách đo runtime và phiên bản protocol. Trình nhóm duyệt trước khi mở Test.

Ứng viên tạm từ nhánh B là lưới 15×15 và hệ số ngưỡng tương đối 0,75, với kết nối 4 hướng. B07 cần đối chiếu lại theo quy tắc C04. Hai ứng viên đối chứng nằm trong bảng ứng viên trên nhánh này. Trạng thái C05 là **chờ xác nhận**, Gate B và Gate C vẫn đóng.

**C06–C09 · Sau freeze.** Sau Gate B, chạy đối chứng trên Test một lượt bằng cấu hình khóa, nhận nhãn Grid B08 và tổng hợp cả ba mô hình. Khóa kết quả ở Gate C trước khi tích hợp bàn giao cuối A/B. Nhánh này chưa chạy mô hình trên Test.
