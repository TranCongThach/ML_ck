# B07 · Cấu hình Grid đề xuất bàn giao

**Cấu hình B07 đã khóa tại Gate B theo quyết định ngày 12/12/2026.**

- Cấu hình là lưới **15×15**, **alpha = 0,75**, kết nối **4 hướng**. Mỗi scope dùng ngưỡng `ceil(alpha × N / b²)`, với N là số điểm đầu vào.
- Development có 26.633 điểm, ngưỡng 89, bao phủ 86,41%. Validation có 8.718 điểm, ngưỡng 30, bao phủ 86,33%. Cả hai có hai cụm. Trên Validation, Silhouette là 0,1214 và điểm xếp hạng là −0,0319.
- Kiểm lại công thức ngưỡng, tổng điểm được gán và nhiễu, phiên bản schema, hash nguồn và hash membership. Cấu hình đứng đầu trên Validation trong 33 cấu hình Grid có Silhouette hợp lệ ở cả Dev và Val.
- [Kết quả gốc của B](https://github.com/TranCongThach/ML_ck/blob/185694ab0f32097e4e1b35eaf06eef58fd068295/results/member-b-dev-val/grid-sweep-dev-val.csv) · [Hồ sơ C05](MEMBER_C_FREEZE_DRAFT.md) · [Cấu hình máy đọc](configuration-freeze-draft.json)

Grid 2D đã chạy trên 8.344 đường chuyền Test với ngưỡng 28 điểm/ô. Kết quả có hai cụm, gán 7.174 điểm và đánh dấu 1.170 điểm là nhiễu. Code Grid của B đã được ghép vào notebook chung. Xem [hồ sơ khóa](configuration-freeze.json) và [kết quả Test](MEMBER_C_HANDOFF.md).
