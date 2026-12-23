"""Chương trình menu dòng lệnh quản lý hạn dùng Pharmacity. Chạy: python main.py"""
from han_dung import make_lots, add_lot, sort_by_expiry, next_to_sell, expired


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - LÔ THUỐC THEO HẠN DÙNG =====")
    print("1. Xem lô theo hạn dùng")
    print("2. Nhập lô mới")
    print("3. Xuất lô hết hạn trước")
    print("4. Lô đã hết hạn tính đến ngày")
    print("5. Thoát")


def show_lots(lots):
    """Có sẵn. In từng lô "L04 | Siro ho | 2026-08-05"."""
    for code, drug, date in lots:
        print("%s | %s | %s" % (code, drug, date))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    lots = make_lots()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            if not lots:
                print("Kho trống")
            else:
                show_lots(sort_by_expiry(lots))
        elif choice == "2":
            # Đọc đủ 3 trường nhập liệu trước khi kiểm tra để giữ đúng thứ tự luồng nhập
            code = input("Mã lô: ")
            drug = input("Tên thuốc: ")
            date_text = input("Hạn dùng (YYYY-MM-DD): ")
            try:
                added_code = add_lot(lots, code, drug, date_text)
                print(f"Đã nhập lô {added_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                code, drug, date = next_to_sell(lots)
                print(f"Xuất lô {code} ({drug}, hạn {date})")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            today_text = input("Tính đến ngày (YYYY-MM-DD): ")
            try:
                expired_lots = expired(lots, today_text)
                if not expired_lots:
                    print("Không có lô hết hạn")
                else:
                    show_lots(expired_lots)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print(f"Còn {len(lots)} lô trong kho. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
