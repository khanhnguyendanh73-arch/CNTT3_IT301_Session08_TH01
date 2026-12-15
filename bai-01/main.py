"""Chương trình menu dòng lệnh hàng chờ bưu cục Viettel Post. Chạy: python main.py"""
from hang_cho import make_line, take_ticket, call_next, position, leave, normalize


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    waiting_line = make_line()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(waiting_line.to_text())
            print(f"Đang chờ: {waiting_line.count()} khách")
        elif choice == "2":
            ahead_count = waiting_line.count()
            new_ticket = take_ticket(waiting_line)
            print(f"Đã cấp số {new_ticket}. Phía trước có {ahead_count} khách.")
        elif choice == "3":
            try:
                called_ticket = call_next(waiting_line)
                print(f"Mời khách số {called_ticket} đến quầy.")
            except IndexError:
                print("Không còn khách trong hàng chờ.")
        elif choice == "4":
            raw_ticket = input("Số thứ tự: ")
            try:
                ticket_code = normalize(raw_ticket)
                ticket_pos = position(waiting_line, ticket_code)
                print(
                    f"{ticket_code} đang ở vị trí {ticket_pos}, "
                    f"còn {ticket_pos - 1} khách phía trước."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            raw_ticket = input("Số thứ tự: ")
            try:
                left_ticket = leave(waiting_line, raw_ticket)
                print(f"Khách số {left_ticket} đã rời hàng chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print("Bưu cục đóng cửa. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
