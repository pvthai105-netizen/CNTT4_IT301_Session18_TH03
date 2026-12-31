"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. S02 | 09:15 | P1 | Doraemon | 120 ghế"."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))



def main():
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        match choice:
            case "1":
                criterion = input("Nhập tiêu chí (1: Giờ, 2: Ghế trống, 3: Phim): ")
                try:
                    rows = sort_shows(shows, criterion)
                    show_rows(rows)
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "2":
                code = input("Nhập mã suất: ")
                seats_text = input("Nhập số vé: ")

                try:
                    result = book(shows, code, seats_text)
                    print(f"Đã đặt vé suất {result[0]}, còn {result[1]} ghế")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "3":
                rows = still_open(shows)
                show_rows(rows)

            case "4":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")



if __name__ == "__main__":
    main()