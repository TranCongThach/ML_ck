# Giao thức thực nghiệm Euro 2016

**Trạng thái.** Người dùng đã nghiệm thu A04–A05 và duyệt A06–A09, 31/10/10 theo trận, 2 trận baseline ở Development, seed 20261207, PCG64 và quy tắc phân bổ bên dưới. Protocol 1 vẫn là phương án chính. Chi tiết cấu hình và đánh giá thuộc B/C.

## 1. Đơn vị chia và quy tắc đã duyệt

- Nguồn là cùng snapshot JSON Euro 2016, 51 `match_id`. Chia theo trận để các Pass của một trận chỉ thuộc một split.
- Development 31 trận, Validation 10 trận, Test 10 trận. Phân bổ xấp xỉ 61%/20%/20% theo trận, với 10 trận riêng cho Validation và 10 trận riêng cho Test. Đây là lựa chọn của dự án. Hai trận lịch sử `1694401`, `1694416` nằm trong Development.
- **Seed đã chọn:** `20261207`, một hằng số công bố trước khi xem kết quả; không chọn theo điểm số. **RNG đã duyệt:** `numpy.random.Generator(numpy.random.PCG64(seed))` để cố định họ thuật toán, không dựa vào default RNG có thể đổi theo môi trường.
- **Allocation đã duyệt:** lấy 51 ID sau audit toàn raw; sắp tăng 49 ID ngoài baseline, hoán vị một lần với RNG trên, lấy 29 ID đầu cho Development, 10 ID kế cho Validation, 10 ID cuối cho Test. Hai baseline cộng vào Development.
- Membership version 1.0 được khóa tại [manifest](../../results/final-a-verification/splits/euro2016-split-v1.0.csv) sau kiểm toàn raw và trước trích candidates. Đổi quy tắc cần phê duyệt, lý do và split_version mới.
- Manifest giữ match_id, split, split_version, seed, rng, allocation_rule, source_snapshot_sha256, split_membership_hash và numpy_version. Dùng ID thập phân chuẩn và tên split Development, Validation, Test. Số đếm raw, candidates và retained lưu ở bằng chứng DQ riêng. Hash membership là SHA-256 của các dòng UTF-8 `match_id<TAB>split<LF>` xếp tăng theo `match_id`; hash chỉ gồm membership. Lượt chạy mới đọc và kiểm snapshot, metadata giao thức, hash và allocation đã duyệt. `numpy_version` chỉ được ghi lại, không so khớp: kiểm allocation đã bắt mọi thay đổi của RNG. File đã khóa được giữ nguyên byte.

## 2. Trình tự truy cập dữ liệu

1. A04–A05 tái lập baseline lịch sử để kiểm parity; nhánh này tách khỏi holdout và độc lập với tuning/đánh giá B/C.
2. **Gate A / Development Readiness:** A06 kiểm cấu trúc/ID toàn raw, khóa membership rồi trích candidates tạm. A áp cùng một quy tắc làm sạch và chuẩn hóa cho mọi split; phép biến đổi học tham số nếu có chỉ fit trên Development. Tọa độ `/100` là quy tắc cố định theo miền.
3. **DEVELOPMENT_MODE / Early Data Handoff:** A kiểm schema, ID, row accounting và EDA Development; giao Dev/Val, X/ID, mask, Data Contract và provenance sau A14/A15 Early. B/C chọn và kiểm cấu hình trên Development/Validation theo giao thức được chốt.
4. **Gate B / Configuration Freeze:** trước khi mở Test cho mô hình, B/C lưu snapshot nguồn, split version/hash, cấu hình từng thuật toán, phiên bản Protocol 1, metric chính, noise/coverage/WCSS/runtime và ngưỡng mật độ. Không dùng Test, Full Euro hay `other49` để chọn chúng.
5. **Protocol 1 / Lượt đánh giá Test.** Sau Gate B, cell `bc-frozen-test-run` chạy ba thuật toán trên cùng Test với cấu hình đã khóa khi `ML_CK_TEST_OUTPUT` trỏ đến thư mục mới. Nếu chỉ chạy lượt tái lập Test, đặt `INCLUDE_FINAL_REPORT = False`. Phần chuẩn bị dữ liệu dùng `DEVELOPMENT_MODE`; cờ Final điều khiển riêng phần phân tích sau Gate C.
   Protocol 1 kiểm khả năng chuyển cấu hình sang nhóm trận giữ lại bằng cách phân cụm lại trong scope Test. Mục tiêu là đánh giá cấu hình đã khóa.
6. **Gate C / Evaluation Locked.** Bản nộp dùng `INCLUDE_FINAL_REPORT = True` để trình bày kết quả đã khóa và phân tích Full Euro. Cell `final-gate-code` kiểm trạng thái freeze, hash bảng Test, hash nhãn và provenance trước khi thực hiện phần Final. Lượt trình bày mặc định đọc bảng Test đã khóa.

## 3. Câu hỏi và đề xuất trước freeze

| Mục | Đề xuất/câu hỏi cần B/C xác nhận |
|---|---|
| RNG và allocation | Đã được người dùng duyệt cho split version 1.0. |
| Data Contract | Người dùng duyệt kế thừa giao diện. B/C xác nhận tiếp nhận bản `passes21-v1-draft` cùng schema, X/ID, mask, bảng nhãn và metadata. |
| Grid density threshold | Ứng viên để B kiểm chứng là min_points = ceil(alpha * N / b^2), với N là số điểm và b là số ô mỗi trục. B chốt công thức và alpha. Nếu theo cỡ mẫu, công thức và giá trị phải khóa trước Test. Lưới 10×10, t=10 lịch sử chỉ là mốc mô tả. |
| Protocol 1 | Người dùng đã chốt phương án chính. B/C chốt chi tiết cấu hình và đánh giá trước Test. |
| Primary metric | C chốt metric chính và quy tắc chọn cấu hình. Có dùng điểm lịch sử `coverage × silhouette − (1 − coverage)` không? Ghi cả số điểm được chấm và điều kiện Silhouette `2 ≤ số cụm < số điểm được chấm`. |
| Noise handling, coverage | Kế thừa Grid/DBSCAN dùng `-1` và K-Means có nhãn cụm không âm. Mẫu số noise ratio và coverage là toàn đầu vào. B/C chốt tập dùng tính metric và cách ghi số điểm thực tính. |
| WCSS | C xác nhận WCSS áp cho thuật toán nào, trên tập điểm nào và cách báo `N/A` khi không có tâm cụm phù hợp. |
| Runtime measurement | B/C chốt phần thời gian được đo (fit, gán nhãn, metric), đồng hồ đo, số lần chạy và môi trường để so công bằng. |
| Configuration Freeze evidence | B/C lưu cấu hình, rule chọn cấu hình, ngưỡng mật độ, seed, metric chính, tập tính metric, định nghĩa WCSS và cách đo runtime cùng version protocol/snapshot/split trước Test. B/C chốt định dạng hồ sơ. |
| Notebook integration owner | Người dùng chỉ định C tích hợp theo phân công kế thừa. Một người tích hợp mỗi lượt. A giao cell `member-a` trước `END_MEMBER_A`, B/C thêm phần của mình sau marker. C xác nhận tiếp nhận và lịch tích hợp. |

**Hỏi giảng viên nếu còn chưa rõ:** “Thầy/cô có yêu cầu bắt buộc holdout theo trận, giả thuyết định lượng hoặc ablation không? Nếu có, tiêu chí nghiệm thu và phạm vi dữ liệu cho từng mục là gì?”

Hồ sơ [freeze đã duyệt](configuration-freeze.json) và [bàn giao kết quả Test](MEMBER_C_HANDOFF.md) ghi cấu hình, metric, chính sách noise và cách đo runtime đã dùng. Giả thuyết không định lượng chưa được ghi trong hồ sơ freeze. Kết luận hiện tại trình bày so sánh mô tả trên các trận giữ lại.
