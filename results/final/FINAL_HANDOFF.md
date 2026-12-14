# Bàn giao cuối · A10–A17 Final và tích hợp C09

Gate C được mở ngày 13/12/2026 sau khi kết quả Test đã khóa (`29cebf2`). Bản nộp ngày 14/12 lưu trực tiếp các bảng, hình và kết luận trong [notebook chung](../../Grid_Based_Clustering_Final.ipynb). Phần Final nằm giữa hai marker `END_MEMBER_C` và `END_FINAL`.

## Cách chạy

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
.venv\Scripts\python.exe -m pip install jupyterlab
.venv\Scripts\python.exe -m jupyter lab Grid_Based_Clustering_Final.ipynb
```

Có thể mở notebook để demo ngay với output đã lưu. [Bản HTML cùng phiên bản](Grid_Based_Clustering_Final.html). Để chạy lại độc lập và đối chiếu hai kernel, dùng [lệnh tái lập trong README](../../README.md#tái-lập-phần-a-final).

## Môi trường đã xác minh

Windows 11, Python 3.13.14, NumPy 2.5.4, pandas 3.1.1, scikit-learn 1.9.1, SciPy 1.18.1, matplotlib 3.11.2, đúng `requirements-notebook.txt`. Notebook chạy hết bằng kernel Jupyter thật, 104 phép kiểm qua, Baseline parity PASS.

## Kết quả

| Việc | Kết quả |
|---|---|
| Gate C | Freeze `APPROVED`. SHA-256 của `metrics.csv` và `labels.csv.gz` khớp bản đã khóa. Provenance của freeze khớp provenance của A. |
| A10 Final | 51 trận, 43.695 Pass. Tổng Dev + Val + Test và Baseline + Other49 đều bằng Full Euro. |
| A11 Final | Pearson, Spearman, số cặp, độ nhạy E1 và tương quan theo trận. Pearson toàn Euro lệch tối đa 0,0074 so với Development. |
| A12 Final | 2 trận baseline có tỉ lệ Pass ở 1/3 tấn công 19,9%, thấp hơn 49 trận còn lại (24,8%). Độ chính xác gần như nhau (84,3% và 84,5%). |
| A13 Final | Lưới 10 × 10 có bảng theo 51 trận và hình gộp. Full Euro phủ 100/100 ô, trung vị 487,5 Pass/ô. |
| A14–A15 Final | Nhãn Test của ba mô hình nối 1:1 vào `df_passes_test` theo `event_id`, giữ thứ tự hàng. Số cụm, số điểm gán, nhiễu và kích thước cụm khớp `metrics.csv`. Dev/Val có 24 cột: 21 cột contract cộng `grid_cluster`, `kmeans_cluster`, `dbscan_cluster`. |
| A16 | Hai kernel độc lập cho 18 tệp CSV khớp byte. Lượt tích hợp qua 104 ca kiểm. Lượt A riêng qua 93 ca kiểm. [Manifest Final](member-a/run_manifest.json). |
| A17 / C09 | Notebook lưu output, kết luận tiền xử lý và thảo luận Test, kèm HTML đồng bộ, hai bản thực thi và hồ sơ CSV. |

## Kết quả Test đã khóa

| Mô hình | Cụm | Bao phủ | Silhouette ↑ | DBI ↓ |
|---|---:|---:|---:|---:|
| Grid 2D (15×15, α = 0,75) | 2 | 85,98% | 0,1459 | 0,9730 |
| K-Means (K = 2) | 2 | 100,00% | 0,4350 | 0,9254 |
| DBSCAN (eps = 0,03, min_samples = 30) | 4 | 81,51% | 0,1385 | 0,7922 |

Chi tiết cách đọc bảng: [MEMBER_C_HANDOFF.md](../../docs/planning/MEMBER_C_HANDOFF.md).

## Hạn chế cần ghi trong báo cáo

- Grid có một cụm lớn chiếm 6.902/7.174 điểm được gán. Kết nối theo cạnh có thể gộp nhiều ô đủ mật độ thành cùng một vùng. Đọc kết quả cùng tiêu chí chọn cấu hình có phạt phần điểm nhiễu.
- Silhouette dùng khoảng cách Euclid nên bất lợi với cụm có hình dạng tùy ý của Grid và DBSCAN.
- Phần thảo luận mô tả kết quả trên 10 trận giữ lại. Hồ sơ trước Test chưa ghi giả thuyết không định lượng để thực hiện kiểm định xác nhận.
- Ubuntu chưa được xác minh (đã tạm hoãn từ pha A).
