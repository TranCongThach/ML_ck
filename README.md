# Grid-based Clustering trên Wyscout Euro 2016

Đồ án đã hoàn tất: Grid 2D, K-Means và DBSCAN được đánh giá trên tập Test với cấu hình đã khóa. Kết quả và cách chạy lại nằm trong [bàn giao cuối](results/final/FINAL_HANDOFF.md), bản notebook đã chạy kèm output là [Grid_Based_Clustering_Final.html](results/final/Grid_Based_Clustering_Final.html). A phụ trách dữ liệu và phân tích mô tả. B phụ trách Grid 2D và thực nghiệm thuật toán. C phụ trách đối chứng, đánh giá và tích hợp notebook theo từng lượt.

## Bắt đầu trên Windows

```powershell
git clone --branch main https://github.com/TranCongThach/ML_ck.git
cd ML_ck
py -3.13 --version
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
.venv\Scripts\python.exe -m pip check
```

1. Xác nhận Python **3.13.14**. Đọc [Team Plan](docs/planning/TEAM_PLAN.md), [Data Contract](docs/DATA_CONTRACT.md), [Early Handoff](results/final-a-verification/a14-a15-early-2026-12-07-4e61c8b2/EARLY_HANDOFF.md) và [Experimental Protocol](docs/planning/EXPERIMENTAL_PROTOCOL_DRAFT.md).
2. Giữ các đầu vào tại đường dẫn tương đối bên dưới. Đối chiếu SHA-256 bằng `Get-FileHash -Algorithm SHA256 <đường-dẫn>`.
3. Mở [notebook nghiên cứu](Grid_Based_Clustering_Final.ipynb) từ root. Chọn Jupyter kernel của `.venv\Scripts\python.exe`, giữ `DEVELOPMENT_MODE` và chạy toàn bộ notebook (khoảng 3,5 phút).
4. Kiểm `X_dev` và `event_ids_dev` (26.633 dòng), `X_val` và `event_ids_val` (8.718 dòng), cùng mask và provenance trong `early_inputs`. X dùng `[x_start_n, y_start_n]`. Kết quả Test đã khóa nằm trong `results/member-c-test/`. Để tái lập Test vào thư mục mới, đặt biến môi trường `ML_CK_TEST_OUTPUT`.

## Dữ liệu và nguồn

| Đầu vào | SHA-256 |
|---|---|
| [JSON Euro 2016](data/raw/events/events_European_Championship.json) | `2ebf16ab36601fe910d1fd6e42aab9c241ffd577bc89ce51826fe780c449a4ef` |
| [CSV fixture baseline](data/processed/passes_cleaned.csv) | `563a4e3a25408f545ef159437144e653ad746d22a037395275f35618ba9e3f34` |
| [Manifest split v1.0](results/final-a-verification/splits/euro2016-split-v1.0.csv) | `5c91dcfbda69e0de9647e5668bcaf315975fedccf8f099c7de7942c9671012e1` |

Dữ liệu sự kiện do **Wyscout** thu thập. Pappalardo, Luca và Massucco, Emanuele (2019), [Events, figshare](https://doi.org/10.6084/m9.figshare.7770599.v1). Bài báo mô tả dữ liệu công bố theo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Raw Euro được trích nguyên byte từ `events.zip`. Fixture là bản dẫn xuất đã lọc Pass của hai trận, làm sạch và chuẩn hóa theo Data Contract. DQ và hình Development là kết quả phân tích dẫn xuất. Có thể lấy lại JSON từ [tệp nguồn chính thức](https://api.figshare.com/v2/file/download/14464685) và đặt đúng đường dẫn trong bảng. [Bài báo Scientific Data](https://doi.org/10.1038/s41597-019-0247-7)

## Phối hợp nhóm

- Phần B, C và A Final đã làm trên các nhánh `feature/member-b-grid`, `feature/member-c-evaluation`, `feature/member-a-final` và đã merge vào `main`.
- Mỗi lượt mô hình trả `event_id` và `cluster_label` nguyên, nối 1:1 theo ID. Grid/DBSCAN dùng `-1` cho noise và K-Means dùng nhãn không âm. Notebook theo thứ tự marker `END_MEMBER_A`, `END_MEMBER_B`, `END_MEMBER_C`, `END_FINAL`, theo quyền sở hữu trong Team Plan.
- Gate A PASS. Gate B PASS ngày 12/12/2026 ([cấu hình khóa](docs/planning/configuration-freeze.json)). Gate C PASS ngày 13/12/2026 ([kết quả Test](docs/planning/MEMBER_C_HANDOFF.md)). Xem thêm [báo cáo kiểm chứng Early](results/final-a-verification/a14-a15-early-2026-12-07-4e61c8b2/CONTRACT_VERIFICATION.md).
