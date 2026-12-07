"""Nghiep vu danh sach don thuoc online Pharmacity.

Moi don la [ma_don, trang_thai, so_tien]. Cac ham don dep sua truc tiep list.
"""
import re

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Co san. Tra ve ban sao danh sach mau."""
    return [order[:] for order in SAMPLE]


def money(amount):
    """Co san. 120000 -> '120.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def _normalize_code(code):
    """Chuan hoa va kiem tra ma don."""
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    normalized = code.strip().upper()
    if re.fullmatch(r"PC\d{4}", normalized) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    return normalized


def add_order(orders, code, amount_text):
    """Them don moi trang thai MOI vao cuoi danh sach."""
    normalized_code = _normalize_code(code)

    try:
        # Chi chap nhan chuoi so nguyen duong, khong chap nhan so thuc.
        if isinstance(amount_text, bool):
            raise ValueError
        amount = int(str(amount_text).strip())
        if amount <= 0 or str(amount) != str(amount_text).strip():
            raise ValueError
    except (TypeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên dương")

    new_order = [normalized_code, "MOI", amount]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Huy tat ca don cung ma dang MOI; tra ve so don da huy."""
    normalized_code = _normalize_code(code)
    cancelled = 0

    for order in orders:
        if order[0] == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1

    if cancelled == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")

    return cancelled


def compact(orders):
    """Don don MOI len dau bang mot luot va swap tai cho.

    Tra ve (so don MOI, so phep gan phan tu vao list). Moi swap gan hai o list.
    Thu tu cac don MOI duoc giu nguyen; thu tu don HUY khong can giu.
    """
    write_index = 0
    assignments = 0

    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if read_index != write_index:
                orders[write_index], orders[read_index] = (
                    orders[read_index], orders[write_index]
                )
                assignments += 2
            write_index += 1

    return write_index, assignments


def drop_cancelled(orders):
    """Bo don HUY tai cho: don MOI len dau, cat phan duoi dung mot lan."""
    kept, _ = compact(orders)
    removed = len(orders) - kept
    del orders[kept:]
    return removed


def merge_duplicates(orders):
    """Gop cac don trung ma nam lien nhau, giu don dau tien moi nhom."""
    if not orders:
        return 0

    write_index = 1
    for read_index in range(1, len(orders)):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed = len(orders) - write_index
    del orders[write_index:]
    return removed


def reverse_in_place(orders):
    """Dao list bang hai chi so tu hai dau vao giua."""
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
