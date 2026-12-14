# Data Contract đường chuyền Euro 2016 — DRAFT

**Owner** · Thành viên A. **Phiên bản đang dùng** · `passes21-v1-draft`. Người dùng đã duyệt schema 21 cột, hai feature và việc kế thừa giao diện giữa kỳ. A14–A15 Early đã kiểm chứng phần A trên Windows. Xác nhận của B/C về việc tiếp nhận giao diện và phê duyệt phát hành vẫn đang chờ. Phiên bản draft trong tài liệu và notebook dùng cùng giá trị.

## 1. Scope và nguồn

- Đơn vị một dòng là một Pass giữ lại, khóa `event_id` duy nhất trong snapshot. Nguồn xác thực: `data/raw/events/events_European_Championship.json`; SHA-256 đã đối chiếu khi chuẩn bị A03: `2ebf16ab36601fe910d1fd6e42aab9c241ffd577bc89ce51826fe780c449a4ef`. CSV `data/processed/passes_cleaned.csv` (SHA-256 `563a4e3a25408f545ef159437144e653ad746d22a037395275f35618ba9e3f34`) chỉ là fixture parity của hai trận lịch sử.
- `df_passes_full`: Pass sạch của 51 trận Euro, chỉ dùng phân tích Full sau Gate C; `df_passes_baseline`: hai trận `1694401`, `1694416`; `df_passes_other49`: 49 trận còn lại, rời baseline. Ba view dùng cùng thứ tự 21 cột. Full Euro và Other49 nằm ngoài đầu vào chọn cấu hình. Phân tích hai phạm vi này chờ Gate C.
- `df_passes_dev`, `df_passes_val`, `df_passes_test`: Pass sạch theo `match_id` từ manifest đã khóa, 31/10/10 trận theo bản giao thức được nhóm xác nhận. Membership version 1.0 nằm ở [manifest đã khóa](../results/final-a-verification/splits/euro2016-split-v1.0.csv). Validation dành cho chọn cấu hình theo protocol; Test chỉ kiểm chất lượng cố định và đánh giá sau Configuration Freeze.
- Sắp hàng theo `match_id`, thứ tự giai đoạn `1H, 2H, E1, E2, P`, `event_sec`, `event_id`, rồi đặt lại index. Trong mỗi scope, X, ID và mask phải khớp cùng hàng và thứ tự. Hai trận baseline là tập con Development theo giao thức đã duyệt. Parity baseline là nhánh tái lập lịch sử riêng, ngoài thực nghiệm holdout.

## 2. Schema chính: đúng 21 cột theo thứ tự

| # | Cột | Kiểu pandas/NumPy | Miền, đơn vị và nguồn |
|---:|---|---|---|
| 1 | `event_id` | `int64` | >0; raw `id`; khóa duy nhất |
| 2 | `match_id` | `int64` | >0; raw `matchId`; khóa chia trận |
| 3 | `team_id` | `int64` | >0; raw `teamId` |
| 4 | `player_id` | `int64` | ≥0; raw `playerId`; 0 là chưa rõ |
| 5 | `match_period` | `string` | `1H`, `2H`, `E1`, `E2`, `P`; raw `matchPeriod` |
| 6 | `event_sec` | `float64` | hữu hạn, ≥0, giây từ đầu giai đoạn; raw `eventSec` |
| 7 | `sub_event_id` | `int64` | >0 trên Pass hợp lệ; raw `subEventId` |
| 8 | `sub_event_name` | `string` | không rỗng; raw `subEventName` |
| 9 | `x_start` | `int64` | [0,100] phần trăm chiều dài sân; `positions[0].x` |
| 10 | `y_start` | `int64` | [0,100] phần trăm chiều rộng sân; `positions[0].y` |
| 11 | `x_end` | `int64` | [0,100] phần trăm chiều dài sân; `positions[1].x` |
| 12 | `y_end` | `int64` | [0,100] phần trăm chiều rộng sân; `positions[1].y` |
| 13 | `pass_outcome` | `string` | `accurate` nếu tag 1801, `not_accurate` nếu 1802, `unknown` nếu thiếu cả hai |
| 14 | `x_start_n` | `float64` | `x_start/100`, [0,1] |
| 15 | `y_start_n` | `float64` | `y_start/100`, [0,1] |
| 16 | `x_end_n` | `float64` | `x_end/100`, [0,1] |
| 17 | `y_end_n` | `float64` | `y_end/100`, [0,1] |
| 18 | `dx_n` | `float64` | `x_end_n - x_start_n` |
| 19 | `dy_n` | `float64` | `y_end_n - y_start_n` |
| 20 | `length_n` | `float64` | `hypot(dx_n, dy_n)`, đơn vị sân chuẩn hóa |
| 21 | `end_unknown` | `bool` | đúng khi cặp điểm cuối là `(0,0)` theo quy ước dự án |

Không thêm split, reason, mask, nhãn hay metadata chạy vào bảng 21 cột. Cột string không rỗng; tất cả cột chính không null. Dữ liệu sai schema/ID/metadata quan trọng làm dừng; E2/E3 được loại với reason trong bảng riêng. Tọa độ gốc Wyscout theo phần trăm sân từ góc nhìn đội tấn công; x tăng về phía tấn công và hình đặt y=0 ở trên.

## 3. Feature, ID và mask

- Grid 2D, K-Means và DBSCAN dùng cùng hai feature theo thứ tự `[x_start_n, y_start_n]`, cùng snapshot và cùng scope cho các phép so sánh.
- Trong `DEVELOPMENT_MODE`, `X_2D_SCOPE = 'Development'`, `X_2D` trỏ `X_dev` và `event_ids_2d` trỏ `event_ids_dev`. X có dtype `float64`, shape `(N,2)`, hữu hạn trong [0,1] theo đúng thứ tự `x_start_n`, `y_start_n`. ID có dtype `int64`, shape `(N,)`, duy nhất và khớp hàng với X và view.
- `X_dev`, `X_val`, `X_test` và `event_ids_dev`, `event_ids_val`, `event_ids_test`: cùng quy tắc shape/kiểu/thứ tự, lấy từ đúng `df_passes_dev/val/test`. Giao diện `early_inputs` chỉ chứa `Development` và `Validation`, với `X`, `event_ids`, `masks` và `metadata`. Metadata gồm `scope`, `schema_version`, `source_snapshot_sha256`, `split_version`, `split_membership_hash` và `feature_order`. X/ID Test chỉ có trong kernel để A kiểm toàn vẹn.
| Scope | Trận | X shape | Event ID shape | Sử dụng trong Early |
|---|---:|---|---|---|
| Development | 31 | `(26633, 2)` | `(26633,)` | Phát triển theo giao thức |
| Validation | 10 | `(8718, 2)` | `(8718,)` | Chọn cấu hình theo giao thức |
| Test | 10 | `(8344, 2)` | `(8344,)` | A kiểm toàn vẹn nội bộ |

- Metadata ngoài X gồm `match_id`, `team_id`, `match_period`, `pass_outcome`, các cờ DQ và ID. X 2D chỉ gồm tọa độ đầu. pass_outcome là trường mô tả, không dùng làm nhãn chuẩn clustering.
- Mask theo khóa `(scope, event_id)`. `start_valid` dùng mọi Pass giữ lại, gồm E1. `end_valid = not end_unknown` cho EDA điểm cuối, delta và độ dài. `direction_valid = end_valid and length_n > 0` cho góc/hướng. `outcome_known = pass_outcome != 'unknown'` cho tỷ lệ accurate, mẫu số là accurate + not_accurate. `accurate_bin` là biến EDA ngoài schema, null có chủ đích khi outcome unknown. Pha A06–A09 lưu mask trong bộ nhớ theo scope, index event_id theo đúng thứ tự view và bốn cột bool. A14 Early xác minh lại ID theo thứ tự X và giữ mask ngoài schema 21 cột.
- E1 là `end_unknown`; E2 positions sai cấu trúc và E3 tọa độ sai kiểu/miền được ghi reason riêng; E4 đầu bằng cuối, E5 player_id=0 và E6 outcome unknown được suy ra, có thể giao nhau. `end_unknown` không đồng nghĩa outcome unknown. Giữ E1 trong Grid 2D; delta/length vẫn lưu theo schema parity nhưng chỉ phân tích điểm cuối khi `end_valid`.

## 4. Manifest, lineage và hợp đồng nhãn

- Manifest scope để riêng từng match_id và split, kèm split_version, seed, rng, allocation_rule, source_snapshot_sha256, split_membership_hash và numpy_version. Hash là SHA-256 trên cặp `match_id<TAB>split<LF>` đã sắp tăng theo match ID, UTF-8; số đếm sau preprocessing nằm ở bằng chứng DQ theo match và scope. Không ghi bổ sung vào file membership đã khóa.
- Một lần chạy của một thuật toán cho một bảng nhãn với `event_id` kiểu int64 và `cluster_label` kiểu số nguyên. Mỗi ID đầu vào có đúng một nhãn. ID cụm từ 0 trở lên. Grid 2D và DBSCAN dùng `-1` cho noise; K-Means chỉ có ID cụm không âm. Mọi sự kiện, gồm điểm noise, vẫn có mặt trong bảng sạch 21 cột. Nhãn nằm ở artifact riêng hoặc bảng sau join. Nếu tổng hợp ba thuật toán, dùng `grid_cluster`, `kmeans_cluster` và `dbscan_cluster` như bảng xuất giữa kỳ để giữ ba cột riêng.
- Bên tạo nhãn ghi `algorithm`, `configuration`, phiên bản protocol, `scope`, `schema_version`, `source_snapshot_sha256`, `split_version` và `split_membership_hash` theo từng lượt. Trường `schema_version` chứa version Data Contract. Giữ metadata của lượt tạo nhãn để đối chiếu khi nhận.
- `join_cluster_labels(frame, prepared, labels, label_metadata)` dùng `prepared` và view cùng scope Dev/Val. Helper A kiểm scope/version/snapshot/split, kiểu ID, ID trùng, thiếu hoặc dư, nhãn thiếu và thứ tự ID của view. Join 1:1 theo `event_id`, trả bảng mới theo thứ tự view. Nhãn `-1` là một giá trị có chủ đích, khác với nhãn thiếu. B/C kiểm kiểu và miền nhãn theo thuật toán, đối chiếu cấu hình/protocol trước khi đưa vào helper. Validator A đã nghiệm thu giữ nguyên và bảo toàn giá trị nhãn khi join.
- **Nguồn và trạng thái** · `MIDTERM_VERIFIED` cho tên cột tổng hợp, nhãn nguyên và mã noise lịch sử. `USER_APPROVED` cho việc kế thừa và dùng hai cột trao đổi `event_id`/`cluster_label`. Lượt tích hợp Final đã kiểm kỹ thuật trên nhãn thật của Dev/Val/Test. Bằng chứng nằm trong [notebook](../Grid_Based_Clustering_Final.ipynb) và [manifest Final](../results/final/member-a/run_manifest.json). `TEAM_ACCEPTED` chỉ cập nhật khi có xác nhận của B/C. Đổi version khi có quyết định được ghi nhận và cập nhật đồng bộ tài liệu, notebook và metadata.

## 5. Quy tắc truy cập Test

Trong pha Early, Test, Full Euro và Other49 chỉ dùng để kiểm toàn vẹn theo schema, quy tắc cố định và mask. Trước Gate B, Test không dùng để chọn feature, preprocessing, tham số, ngưỡng hoặc metric. A có thể kiểm schema, ID, duplicate, missing, rule cố định, row accounting và mask trên Test. B/C chỉ chạy Protocol 1 trên Test sau Configuration Freeze. Full Euro, `other49` và EDA Test chi tiết chỉ mở sau Gate C khớp provenance. Phần chưa mở ghi `NOT_RUN`. Kernel dùng chung vẫn có biến chuẩn bị từ raw và Test. Gate kiểm soát cách sử dụng trong quy trình nghiên cứu. Xem [hướng dẫn Early](../results/final-a-verification/a14-a15-early-2026-12-07-4e61c8b2/EARLY_HANDOFF.md).
