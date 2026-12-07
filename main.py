"""Chuong trinh menu dong lenh don online Pharmacity. Chay: python main.py"""
from don_thuoc import (
    make_orders, money, add_order, cancel_order,
    drop_cancelled, merge_duplicates, reverse_in_place,
)


def show_menu():
    """Co san. In menu chinh."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """In tung don theo thu tu va tong so don."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for index, order in enumerate(orders, start=1):
        print(f"{index}. {order[0]} | {order[1]} | {money(order[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Menu phu cho cac thao tac don dep danh sach."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    try:
        choice = input("Chọn thao tác: ").strip()
    except EOFError:
        print("Lựa chọn không hợp lệ.")
        return

    if choice == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        removed = merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vong lap menu chinh; loi thao tac chi hien thong bao va tiep tuc."""
    orders = make_orders()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break

        if choice == "1":
            show_orders(orders)

        elif choice == "2":
            try:
                code = input("Mã đơn: ")
                amount_text = input("Số tiền: ")
                order = add_order(orders, code, amount_text)
                print(f"Đã nhận đơn {order[0]}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Số tiền phải là số nguyên dương")

        elif choice == "3":
            try:
                code = input("Mã đơn: ")
                count = cancel_order(orders, code)
                print(f"Đã hủy {count} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Mã đơn phải có dạng PC và 4 chữ số")

        elif choice == "4":
            clean_menu(orders)

        elif choice == "5":
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
