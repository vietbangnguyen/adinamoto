# Chương trình chọn hạng vé máy bay

## 1. Mô tả bài toán
- **Mục tiêu:** Xây dựng chương trình giúp người dùng xem giá, chọn hạng vé máy bay và tính tiền vé.
- **Đầu vào (Input):** Số của hạng vé (1. Phổ thông, 2. Phổ thông đặc biệt, 3. Thương gia, 4. Hạng nhất) và số lượng vé.
- **Đầu ra (Output):** Hóa đơn gồm hạng vé, giá vé, số lượng và tổng tiền; báo lỗi nếu nhập không hợp lệ.

## 2. Sơ đồ gọi hàm
```text
main() (điều phối chương trình)
 ├── hien_thi_bang_gia()      -> in ra bảng giá 4 hạng vé
 │    └── lay_thong_tin_ve()  -> lấy tên và giá từng hạng
 ├── chon_hang_ve()           -> người dùng chọn hạng vé (1-4)
 ├── lay_thong_tin_ve()       -> lấy tên và giá của hạng đã chọn
 ├── nhap_so_luong()          -> người dùng nhập số lượng vé
 ├── tinh_tong_tien()         -> tính tổng tiền
 └── in_hoa_don()             -> in hóa đơn
```

## 3. Cách chạy
```text
python datve.py
```

## 4. Thành viên
1. Lưu Công Minh MSV: 261021003767
2. Nguyễn Việt Bằng MSV: 	261021005225
