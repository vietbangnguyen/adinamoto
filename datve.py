# ----- Hàm 1: Lấy thông tin hạng vé -----
def lay_thong_tin_ve(lua_chon):
    """
    Lấy tên hạng vé và giá vé theo số đã chọn.

    Args:
        lua_chon (str): Số của hạng vé, từ "1" đến "4".

    Returns:
        ten_hang (str): Tên hạng vé.
        gia_ve (int): Giá một vé (VND).
    """
    if lua_chon == "1":
        return "Phổ thông", 1500000
    elif lua_chon == "2":
        return "Phổ thông đặc biệt", 2500000
    elif lua_chon == "3":
        return "Thương gia", 4500000
    else:
        return "Hạng nhất", 8000000


# ----- Hàm 2: Hiển thị bảng giá -----
def hien_thi_bang_gia():
    """
    In bảng giá các hạng vé ra màn hình.

    Args:
        Không có.

    Returns:
        None: Hàm chỉ in ra màn hình.
    """
    print("===== BẢNG GIÁ VÉ MÁY BAY =====")
    print("Chuyến bay: Hà Nội - TP. Hồ Chí Minh")

    for so in ["1", "2", "3", "4"]:
        ten_hang, gia_ve = lay_thong_tin_ve(so)
        print(f"{so}. {ten_hang}: {gia_ve:,} VND")


# ----- Hàm 3: Chọn hạng vé -----
def chon_hang_ve():
    """
    Yêu cầu khách chọn hạng vé, nhập sai thì nhập lại.

    Args:
        Không có.

    Returns:
        str: Số của hạng vé, từ "1" đến "4".
    """
    while True:
        lua_chon = input("Chọn hạng vé (1-4): ")
        if lua_chon in ["1", "2", "3", "4"]:
            return lua_chon
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    

# ----- Hàm 4: Nhập số lượng vé -----
def nhap_so_luong():
    """
    Yêu cầu khách nhập số lượng vé, nhập số nhỏ hơn 1 thì nhập lại.

    Args:
        Không có.

    Returns:
        int: Số lượng vé (lớn hơn 0).
    """
    so_luong = int(input("Nhập số lượng vé: "))
    while so_luong <= 0:
        print("Số lượng phải lớn hơn 0!")
        so_luong = int(input("Nhập số lượng vé: "))
    return so_luong

# ----- Hàm 5: Tính tổng tiền -----
def tinh_tong_tien(gia_ve, so_luong):
    """
    Tính tổng số tiền phải trả.

    Args:
        gia_ve (int): Giá một vé (VND).
        so_luong (int): Số lượng vé.

    Returns:
        int: Tổng tiền (VND).
    """
    return gia_ve * so_luong


# ----- Hàm 6: In hóa đơn -----
def in_hoa_don(ten_hang, gia_ve, so_luong, tong_tien):
    """
    In hóa đơn đặt vé.

    Args:
        ten_hang (str): Tên hạng vé.
        gia_ve (int): Giá một vé (VND).
        so_luong (int): Số lượng vé.
        tong_tien (int): Tổng tiền (VND).

    Returns:
        None: Hàm chỉ in ra màn hình.
    """
    print()
    print("===== HÓA ĐƠN =====")
    print(f"Hạng vé   : {ten_hang}")
    print(f"Giá một vé: {gia_ve:,} VND")
    print(f"Số lượng  : {so_luong}")
    print(f"Tổng tiền : {tong_tien:,} VND")
    print("Cảm ơn quý khách!")


# ----- Hàm chính: chạy chương trình -----
def main():
    """
    Gọi lần lượt các hàm để đặt vé.

    Args:
        Không có.

    Returns:
        None: Hàm chỉ điều khiển chương trình.
    """
    hien_thi_bang_gia()
    lua_chon = chon_hang_ve()
    ten_hang, gia_ve = lay_thong_tin_ve(lua_chon)
    so_luong = nhap_so_luong()
    tong_tien = tinh_tong_tien(gia_ve, so_luong)
    in_hoa_don(ten_hang, gia_ve, so_luong, tong_tien)


main()


