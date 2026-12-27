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


