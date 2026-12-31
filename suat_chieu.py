"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    text = text.strip()
    if text not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return text


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    criterion_check = check_criterion(criterion)
    if criterion_check == "1":
        arr = sorted(shows, key=lambda show:(show[2], show[3]))
    elif criterion_check == "2":
        arr = sorted(shows, key=lambda show:(-show[4], show[2], show[3]))
    else:
        arr = sorted(shows, key=lambda show:(show[1], show[2]))

    return arr


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].strip().upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")
    


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    code_show = find_show(shows, code)
    if code_show[4] == 0:
        raise ValueError(f"Suất {code_show[0]} đã hết vé")
    try:
        seats = int(seats_text)
    except ValueError:
        raise ValueError(f"Số vé phải từ 1 đến {code_show[4]}")

    if seats < 1 or seats > code_show[4]:
        raise ValueError(f"Số vé phải từ 1 đến {code_show[4]}")
    total_seats = code_show[4] - int(seats_text)
    code_show[4] = total_seats
    return (code_show[0], code_show[4])


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    show_open = [show for show in shows if show[4] > 0]
    return sorted(show_open, key=lambda show:(show[2], show[3]))

