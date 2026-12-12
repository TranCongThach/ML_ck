# B07 · Cấu hình Grid đề xuất bàn giao

**Đã chuẩn bị hồ sơ kỹ thuật B07 từ log của B. Trạng thái chờ nhóm duyệt.**

- Cấu hình là lưới **15×15**, **alpha = 0,75**, kết nối **4 hướng**. Mỗi scope dùng ngưỡng `ceil(alpha × N / b²)`, với N là số điểm đầu vào.
- Development có 26.633 điểm, ngưỡng 89, bao phủ 86,41%. Validation có 8.718 điểm, ngưỡng 30, bao phủ 86,33%. Cả hai có hai cụm. Trên Validation, Silhouette là 0,1214 và điểm xếp hạng là −0,0319.
- Kiểm lại công thức ngưỡng, tổng điểm được gán và nhiễu, phiên bản schema, hash nguồn và hash membership. Cấu hình đứng đầu trên Validation trong 33 cấu hình Grid có Silhouette hợp lệ ở cả Dev và Val.
- [Kết quả gốc của B](https://github.com/TranCongThach/ML_ck/blob/185694ab0f32097e4e1b35eaf06eef58fd068295/results/member-b-dev-val/grid-sweep-dev-val.csv) · [Hồ sơ C05](MEMBER_C_FREEZE_DRAFT.md) · [Cấu hình máy đọc](configuration-freeze-draft.json)

Đã chuẩn bị hàm cho B08/C06 để nhận input Test từ phần A, tái sử dụng `grid_cluster` của B, rồi trả bảng chỉ số và nhãn theo sự kiện. Hàm chỉ chạy khi có hồ sơ được nhóm ký duyệt và input Test do A bàn giao. Nhánh hiện tại chưa đánh giá Test. B09 và C07–C09 cần kết quả sau Gate B.
