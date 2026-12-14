"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for idx, order in enumerate(orders, start=1):
        print(f"{idx}. {order[0]} | {order[1]} | {money(order[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy")
    print("2. Gộp đơn trùng liền nhau")
    print("3. Đảo thứ tự (mới nhất lên đầu)")
    sub_choice = input("Chọn thao tác dọn (1-3): ").strip()

    if sub_choice == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif sub_choice == "2":
        merged = merge_duplicates(orders)
        print(f"Đã gộp {merged} đơn trùng. Còn {len(orders)} đơn.")
    elif sub_choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách đơn.")
    else:
        print("Lỗi: Lựa chọn dọn danh sách phải từ 1 đến 3")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            code = input("Mã đơn: ")
            amount_text = input("Số tiền (đồng): ")
            try:
                total = add_order(orders, code, amount_text)
                print(f"Đã nhận đơn. Tổng: {total} đơn.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            code = input("Mã đơn cần hủy: ")
            try:
                count = cancel_order(orders, code)
                print(f"Đã hủy {count} đơn {code.strip().upper()}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            clean_menu(orders)
        elif choice == "5":
            print("Đóng hệ thống đơn thuốc Pharmacity. Tạm biệt!")
            break
        else:
            print("Lỗi: Lựa chọn phải từ 1 đến 5")


if __name__ == "__main__":
    main()