"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    order_count = len(orders)
    total_amount = 0
    for order in orders:
        total_amount += order[3]
    return (order_count, total_amount)


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    target_code = code.strip().upper()
    compare_count = 0
    for order in orders:
        compare_count += 1
        if order[0] == target_code:
            return (order, compare_count)
    return (None, compare_count)


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    clean_code = code.strip().upper()
    clean_name = name.strip()
    clean_district = district.strip()
    clean_cod = cod_text.strip()

    if clean_code == "":
        raise ValueError("Mã đơn không được để trống")
    found_order = find_order(orders, clean_code)[0]
    if found_order is not None:
        raise ValueError(f"Mã đơn {clean_code} đã tồn tại")
    if clean_name == "":
        raise ValueError("Người nhận không được để trống")
    if clean_district == "":
        raise ValueError("Quận không được để trống")
    if not clean_cod.isdecimal():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    new_order = [clean_code, clean_name, clean_district, int(clean_cod)]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    target_district = district.strip().lower()
    district_count = 0
    # Đếm các đơn có quận trùng với quận cần đếm
    for order in orders:
        if order[2].strip().lower() == target_district:
            district_count += 1
    return district_count