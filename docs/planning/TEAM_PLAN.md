# Kế hoạch triển khai nhóm · Grid-based Clustering 2D

## 1. Tổng quan nghiên cứu

Nhóm nghiên cứu các vùng xuất phát đường chuyền trên sân từ dữ liệu Wyscout Euro 2016. Grid 2D là phương pháp chính. K-Means đại diện cho cách phân cụm theo tâm và DBSCAN đại diện cho cách phân cụm theo mật độ có noise. Phạm vi hiện tại là tọa độ đầu 2D.

Hướng câu hỏi để nhóm xem xét là Grid 2D phân cụm vị trí xuất phát đường chuyền như thế nào so với hai đối chứng xét theo chất lượng cụm, độ bao phủ và chi phí tính toán. Proposal giữ các câu hỏi nghiên cứu hiện có. B/C xác định câu hỏi thực nghiệm, metric chính, giả thuyết không và đơn vị phân tích trước freeze. Một điểm Silhouette pooled chưa đủ cho kiểm định.

## 2. Trạng thái dự án

| Mốc | Trạng thái |
|---|---|
| A01–A09, A10–A13 Development, A14–A15 Early | PASS theo từng phạm vi. Windows Python 3.13.14, NumPy 2.5.4 là mốc chính. Ubuntu tạm hoãn do M3 lệch Spearman. |
| Kiểm chứng Windows | 87/87 ca, parity 4.761/4.761, baseline 0 ô lệch. Notebook đã đổi sau các bản sửa lỗi và phần B/C; bản chạy lại đầy đủ ngày 13/12/2026 nằm trong bàn giao cuối. |
| Bàn giao Early | Đã phát hành qua Git ở `17aef6c`. Giao diện đã được kiểm kỹ thuật khi tích hợp nhãn thật Dev/Val/Test. |
| Gate A / B / C | PASS / PASS (12/12/2026) / PASS (13/12/2026). Notebook nộp đã chạy tích hợp và chứa kết luận so sánh trên Test. [Bàn giao cuối](../../results/final/FINAL_HANDOFF.md). |
| A10–A17 Final | Đủ bảng, hình, nghiệm thu và gói tái lập. [Manifest Final](../../results/final/member-a/run_manifest.json). |

[Báo cáo kiểm chứng contract](../../results/final-a-verification/a14-a15-early-2026-12-07-4e61c8b2/CONTRACT_VERIFICATION.md)

## 3. Dataset và Data Contract

Wyscout Euro 2016 có 51 trận, 78.140 raw events và 43.695 Pass sạch × 21 cột. Hai trận baseline lịch sử `1694401` và `1694416` nằm trong Development, có 1.782 Pass × 21 cột. Split v1.0 theo `match_id` được khóa trước preprocessing thực nghiệm. Seed `20261207`, RNG `PCG64`, membership SHA-256 `1d0f6b23c78a74f62b2ed9051bf1d618654578611cd2d15bfd948ad0668f6775`. [Manifest](../../results/final-a-verification/splits/euro2016-split-v1.0.csv)

| Scope | Trận | X | Event IDs | Sử dụng |
|---|---:|---|---|---|
| Development | 31 | `X_dev (26633, 2)` | `event_ids_dev (26633,)` | Phát triển và thử cấu hình |
| Validation | 10 | `X_val (8718, 2)` | `event_ids_val (8718,)` | Kiểm và chọn cấu hình theo protocol |
| Test | 10 | `X_test (8344, 2)` | `event_ids_test (8344,)` | A kiểm toàn vẹn trước freeze, B/C đánh giá sau Gate B |

X là `float64` với thứ tự `[x_start_n, y_start_n]` trong `[0,1]`. ID `int64` duy nhất và khớp hàng. `early_inputs` gồm Dev/Val, với X, ID, mask và metadata theo scope. `X_2D` và `event_ids_2d` trỏ Development trong `DEVELOPMENT_MODE`.

Mỗi thuật toán trả `event_id` và `cluster_label` nguyên cho từng điểm. ID cụm từ 0 trở lên. Grid và DBSCAN dùng `-1` cho noise, K-Means chỉ có nhãn không âm. Điểm noise vẫn thuộc bảng sạch. Join 1:1 theo `event_id`. Khi tổng hợp dùng `grid_cluster`, `kmeans_cluster`, `dbscan_cluster`. Gắn thuật toán, cấu hình, scope, contract version, SHA-256 raw snapshot, split version, membership hash và protocol version. Hợp đồng `passes21-v1-draft` đã được kiểm trên fixture và nhãn thật của ba mô hình. [Data Contract](../DATA_CONTRACT.md)

## 4. Trách nhiệm thành viên A

A nhận raw Wyscout, manifest và CSV fixture lịch sử. A chịu trách nhiệm đọc nguồn, chia dữ liệu, preprocessing, duplicate, DQ, feature, EDA, Pearson/Spearman, cross-match, occupancy mô tả, contract, bàn giao và tái lập phần dữ liệu.

| Đã hoàn thành | Đầu ra |
|---|---|
| A01–A09 | Nguồn và lineage, parity baseline, split khóa, schema sạch 21 cột, DQ và mask. |
| A10–A13 Development | EDA không gian, correlation, so sánh theo trận và occupancy trước mô hình trên Development. |
| A14–A15 Early | X/ID/mask Dev/Val, kiểm Test nội bộ, join fixture, bằng chứng Windows và gói kỹ thuật. |

Sau Gate C và phê duyệt pha Final, A thực hiện A10–A13 Final trên Full Euro, A14–A15 Final gồm kiểm join với nhãn thật do B/C cung cấp, A16 tái lập phần A và A17 bàn giao cuối. Phần Grid, đối chứng, chọn tham số và đánh giá mô hình thuộc B/C.

## 5. Kế hoạch triển khai thành viên B

B01–B09 là mã task đề xuất để B rà soát. B kế thừa Grid 2D, kết nối ô dày theo cạnh, nhãn cụm/noise và hình mô hình. Tham số giữa kỳ là mốc lịch sử.

| Task | Mục tiêu | Đầu vào | Đầu ra | Phụ thuộc | Nghiệm thu |
|---|---|---|---|---|---|
| B01 | Xác minh input | Plan, contract, gói Early | Biên bản kiểm Dev/Val | Early được phát hành | Đúng scope, shape, dtype, thứ tự feature, event ID và lineage |
| B02 | Triển khai Grid 2D | X cùng ID | Cell indexing, occupancy, ô dày, kết nối 4-neighbor, nhãn cụm và noise | B01 | Mỗi điểm vào có một nhãn; ô chạm góc riêng rẽ khi không có đường nối theo cạnh |
| B03 | Kiểm thử thuật toán | Fixture biên, ô trống/thưa/dày | Test và kết quả accounting | B02 | Input sai bị từ chối, nhãn tái lập, tổng số điểm cụm và noise bằng đầu vào |
| B04 | Thiết kế ngưỡng mật độ | Cỡ mẫu giữa kỳ và Dev/Val | Các rule ứng viên và lý do | B01, B03 | Giải thích tác động của cỡ mẫu và độ phân giải; Test giữ khóa |
| B05 | Thử tham số | Rule ứng viên và Dev/Val | Log, sensitivity, cấu hình ứng viên | B04, C04 | Ghi tham số, scope và rule chọn; không dùng Test |
| B06 | Trực quan hóa cụm | Nhãn Dev/Val và ID | Bản đồ, kích thước cụm, noise và coverage | B05 | Số điểm trên hình và mẫu số khớp bảng nhãn |
| B07 | Khóa cấu hình Grid | Kết quả B05, giao thức và rule đánh giá | Hồ sơ Grid cho C05 | B05, C04 | Lưu cấu hình, selector, seed và provenance cùng snapshot/split |
| B08 | Chạy Grid trên Test | Test và cấu hình đã khóa | Nhãn Grid Test và log | Gate B | Một lượt theo Protocol 1 trên đúng scope và cấu hình đã khóa |
| B09 | Bàn giao thuật toán | Kết quả B06, B07, B08 | Cell B, ID/nhãn, metadata, bảng và hình | B06–B08 | Join 1:1, hồ sơ đủ tái lập và đúng ownership |

Công thức tham khảo cho B04 là `min_points = ceil(alpha * N / b^2)`, với `N` là số điểm đầu vào của scope và `b` là số ô mỗi trục. B kiểm chứng ngưỡng tuyệt đối hoặc tương đối và quyết định với dữ liệu được phép.

## 6. Kế hoạch triển khai thành viên C

C01–C09 là mã task đề xuất để C rà soát. C kế thừa đối chứng, đánh giá, tổng hợp và tích hợp. A đề xuất C là người tích hợp theo phân công kế thừa; lựa chọn này đã được người dùng chỉ định và còn chờ C xác nhận tiếp nhận.

| Task | Mục tiêu | Đầu vào | Đầu ra | Phụ thuộc | Nghiệm thu |
|---|---|---|---|---|---|
| C01 | Kiểm contract nhận nhãn | Gói Early, protocol | Biên bản input và kiểm join | Early được phát hành | X/ID/scope và provenance tương thích, join theo ID |
| C02 | Triển khai K-Means và DBSCAN | X/ID Dev/Val | Cell đối chứng | C01 | Cùng feature, snapshot và scope với Grid, đúng quy ước nhãn |
| C03 | Thử cấu hình đối chứng | Dev/Val và rule đánh giá | Cấu hình ứng viên, seeds, logs | C02, C04 | Có rule chọn và bằng chứng Dev/Val; Test giữ khóa |
| C04 | Chuẩn hóa khung đánh giá | C01, đề xuất metric | Metric chính cần chốt, định nghĩa, mẫu và runtime | C01 | Có điều kiện hợp lệ, mẫu số, quy tắc N/A và policy noise |
| C05 | Tổng hợp Configuration Freeze | C03, C04 và hồ sơ Grid B07 | Hồ sơ chung cho Gate B | C03, C04, B07 | Ba cấu hình, protocol, seeds, noise/sample policy và runtime protocol khóa trước Test |
| C06 | Đánh giá held-out | Cấu hình khóa, Test, nhãn Grid | Nhãn đối chứng, chỉ số so sánh và log | Gate B; nhãn B08 để tổng hợp | Cùng Test scope và lineage cho ba mô hình, giữ cấu hình đã khóa |
| C07 | So sánh và thảo luận | Kết quả C06 | Bảng so sánh, chi phí và giới hạn | C06 | Báo rõ tập tính, coverage, mẫu số và giới hạn kết luận |
| C08 | Khóa đánh giá | C06–C07 và freeze | Hồ sơ Gate C | C06, C07 | Kết quả Test khớp snapshot, split, cấu hình và protocol đã khóa |
| C09 | Tích hợp notebook | Cell A/B/C và kết quả Final | Notebook tích hợp, bằng chứng kiểm và kết luận | B09, C08 và bàn giao Final của A | Giữ marker, ownership, thứ tự chạy và tương thích contract |

## 7. Giao thức thực nghiệm

- **Dev/Val:** B và C dùng cùng snapshot, split, feature và ID. Hai nhánh mô hình được phát triển song song sau Early. Test, Full Euro và Other49 nằm ngoài tập chọn cấu hình.
- **Gate B · Configuration Freeze:** khóa cấu hình ba thuật toán, ngưỡng và rule chọn, seeds, metric chính, mẫu tính và noise, định nghĩa WCSS, runtime và provenance.
- **Protocol 1:** chạy riêng mỗi thuật toán trên cùng Test bằng cấu hình đã khóa. Đánh giá khả năng chuyển cấu hình sang các trận giữ lại. Test không dùng để điều chỉnh lại cấu hình.
- **Gate C · Evaluation Locked:** khóa kết quả Test kèm provenance và đối chiếu freeze. A chỉ mở phân tích Full Euro và các việc Final phụ thuộc khi gate và phê duyệt có đủ bằng chứng.

Slide 4–9 hướng dẫn câu hỏi, giả thuyết không, đối chứng công bằng, chia trước preprocessing, logs/checkpoints và thảo luận dựa trên số liệu. Slide 6 đưa ví dụ tỷ lệ. Nhóm giữ 31/10/10 để Val và Test có 10 trận riêng. Slide 10–13 giới thiệu các loại thực nghiệm; performance và efficiency là hướng phù hợp để B/C xem xét. Ablation cần phép so có kiểm soát khi bỏ/thay thành phần. Sweep dùng để khảo sát độ nhạy tham số. [Giao thức](EXPERIMENTAL_PROTOCOL_DRAFT.md)

## 8. Chỉ số đánh giá

| Chỉ số | Quy tắc cần chốt với B/C |
|---|---|
| Silhouette và Davies–Bouldin Index | Silhouette là ứng viên metric chính. Kiểm điều kiện hợp lệ, gồm tối thiểu hai cụm và ít cụm hơn số điểm thực tính. Báo N/A kèm lý do khi không hợp lệ. |
| WCSS | Công bố số cụm, định nghĩa tâm, tập tính và coverage tương ứng. Diễn giải cùng chỉ số khác. |
| Số cụm, Noise ratio, Coverage | Báo số cụm không tính noise, `N_noise/N_input` và `N_assigned/N_input`. Nếu metric loại noise, báo số điểm thực tính. Tập giao các điểm được gán chỉ là đánh giá bổ sung. |
| Runtime | Khóa phần được đo, môi trường, số lần lặp và cách tổng hợp. |
| ARI/NMI | Slide 14 nêu là chỉ số ngoại bộ. Chỉ dùng khi có mục đích so phân hoạch và dữ liệu tham chiếu phù hợp. `pass_outcome` dùng mô tả đường chuyền. |

Slide 14 xếp WCSS/Silhouette vào chỉ số nội bộ. Slide 18 mô tả đảo trục ROC. Theo hình slide 22 và bảng 24–25, trục x là FPR, trục y là TPR. ROC-AUC thuộc classification và ngoài phạm vi phân cụm hiện tại.

## 9. Quy trình tích hợp notebook

- Nhánh đề xuất: `main` là snapshot chung đã kiểm; `feature/member-b-grid` thuộc B và `feature/member-c-evaluation` thuộc C. Hai nhánh tạo từ cùng commit bàn giao Early sau khi được phát hành. Mỗi người phát triển tại nhánh của mình và bàn giao diff để C tích hợp từng lượt.
- `Grid_Based_Clustering_Final.ipynb` là notebook nghiên cứu duy nhất. Logic đặt trong notebook. A sở hữu cell `member-a` trước đúng một marker `END_MEMBER_A`. B/C thêm cell của mình sau marker. Module giữa kỳ phục vụ đối chiếu lịch sử.
- C rà cell ID, source, loại, thứ tự, tags, outputs và tương thích contract trước và sau khi ghép. Giải quyết conflict notebook bằng đối chiếu theo cell và owner. Giữ thay đổi phần A chờ A duyệt. Kiểm thứ tự thực thi trong kernel mới bằng bản sao. Chỉ cập nhật nhánh chung bằng thao tác giữ lịch sử. Force push và tự động merge notebook đang có conflict nằm ngoài workflow.


## 10. Tiêu chí nghiệm thu

| Thành viên | Bằng chứng cần có | Điều kiện đạt |
|---|---|---|
| A | Contract, DQ, raw/split hash, X/ID/mask, parity, kernel và gói bàn giao | Input đúng schema/lineage/feature; tái lập được; Early và Final có bằng chứng riêng |
| B | Cell Grid, test, bảng nhãn, log Dev/Val, hồ sơ freeze và hình | Đủ case kiểm, nhãn hợp lệ, configuration freeze trước Test, kết quả truy về sự kiện được |
| C | Đối chứng, bảng metrics, provenance và notebook tích hợp | Cùng scope và input, báo mẫu số/noise/coverage, giữ khóa đánh giá, kiểm notebook theo ownership |

Nghiệm thu dựa trên bằng chứng và thiết kế công bằng. Thứ hạng Grid, K-Means và DBSCAN được báo theo kết quả thực tế.

## 11. Lộ trình và phụ thuộc

| Mốc | Điều kiện bắt đầu | Việc tiếp theo |
|---|---|---|
| Gói Early | A kỹ thuật READY, B/C xác nhận giao diện, người dùng duyệt phát hành | A bàn giao qua GitHub. B01 và C01 bắt đầu song song từ cùng commit |
| Dev/Val | B01 và C01 đạt cho nhánh tương ứng | B02–B07 và C02–C05 giao nhau ở khung đánh giá và hồ sơ freeze. C có thể phát triển đối chứng trong khi B triển khai Grid |
| Gate B | B07 và C05 hoàn chỉnh, có phê duyệt gate | B08 và C chạy trên Test. C06 tổng hợp khi nhận nhãn B08 |
| Gate C | C06–C08 hoàn chỉnh, kết quả khớp freeze và có phê duyệt gate | A10–A13 Final, A14–A15 Final, A16 và A17 theo kế hoạch A |
| Tích hợp cuối | Cell và kết quả Final của A/B/C đã bàn giao | C09, Integrated Verification, nộp cuối |

## 12. Tài liệu cần đọc và Quick Start

1. Sau khi snapshot Early được phát hành, clone repo chung.

   ```powershell
   git clone https://github.com/TranCongThach/ML_ck.git
   cd ML_ck
   ```

2. Đọc [README](../../README.md), kế hoạch này, [Data Contract](../DATA_CONTRACT.md), [Early Handoff](../../results/final-a-verification/a14-a15-early-2026-12-07-4e61c8b2/EARLY_HANDOFF.md) và [Experimental Protocol](EXPERIMENTAL_PROTOCOL_DRAFT.md).
3. Xác nhận Python 3.13.14, tạo môi trường, cài requirements và kiểm phụ thuộc.

   ```powershell
   py -3.13 --version
   py -3.13 -m venv .venv
   .venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
   .venv\Scripts\python.exe -m pip check
   ```

4. Đặt raw và CSV fixture vào vị trí tương đối theo Data Contract và đối chiếu hash. Dùng manifest v1.0 đã khóa. Snapshot bàn giao cung cấp hai tệp này. README ghi nguồn và cách đối chiếu SHA-256.
5. Mở [notebook](../../Grid_Based_Clustering_Final.ipynb) từ root, chọn kernel `.venv`, giữ `DEVELOPMENT_MODE` và chạy phần A đến hết A15 Early. Đối chiếu X, ID, mask và metadata Dev/Val trước khi bắt đầu task đúng ownership.
