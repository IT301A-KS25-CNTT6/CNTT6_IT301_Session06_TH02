"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
import sys

from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block

# Bảo đảm in được tiếng Việt có dấu trên mọi console (Windows cp1252, ...)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def show_menu():
    """In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Xem sơ đồ ghế và số ghế còn trống
            print(render(hall))
            (free, total) = free_count(hall)
            print("Còn trống " + str(free) + "/" + str(total) + " ghế")

        elif choice == "2":
            # Đặt ghế
            seat_text = input("Nhập tên ghế cần đặt: ").strip()
            try:
                booked_seat = book(hall, seat_text)
                print("Đã đặt ghế " + booked_seat + ".")
            except ValueError as err:
                print("Lỗi: " + str(err))

        elif choice == "3":
            # Hủy ghế
            seat_text = input("Nhập tên ghế cần hủy: ").strip()
            try:
                canceled_seat = cancel(hall, seat_text)
                print("Đã hủy ghế " + canceled_seat + ".")
            except ValueError as err:
                print("Lỗi: " + str(err))

        elif choice == "4":
            # Tìm k ghế ngồi cùng nhau
            raw_k = input("Nhập số người: ").strip()
            try:
                # Chỉ chấp nhận chuỗi số nguyên hợp lệ (không nhận rỗng, số thập phân, chữ cái)
                if raw_k == "" or not raw_k.isdigit():
                    raise ValueError("Số người phải là số nguyên từ 1 đến 10")

                k = int(raw_k)
                if k < 1 or k > 10:
                    raise ValueError("Số người phải là số nguyên từ 1 đến 10")

                block = find_block(hall, k)
                if block is None:
                    print("Không còn đủ ghế liền nhau")
                else:
                    (first_seat, last_seat) = block
                    print("Gợi ý: " + first_seat + " đến " + last_seat)
            except ValueError as err:
                print("Lỗi: " + str(err))

        elif choice == "5":
            # Thoát chương trình
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
