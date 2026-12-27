"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    criterion = text.strip()
    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return criterion


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    criterion = check_criterion(criterion)
    return sorted(shows, key=lambda show: _show_key(show, criterion))


def _show_key(show, criterion):
    _, film, time, room, seats = show
    if criterion == "1":
        return time, room
    if criterion == "2":
        # Chỉ đổi chiều số ghế, giữ giờ và phòng theo thứ tự tăng.
        return -seats, time, room
    return film, time


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    show = find_show(shows, code)
    show_code, _, _, _, available = show
    if available == 0:
        raise ValueError(f"Suất {show_code} đã hết vé")

    message = f"Số vé phải từ 1 đến {available}"
    try:
        quantity = int(seats_text)
    except ValueError:
        raise ValueError(message) from None
    if "_" in seats_text or not 1 <= quantity <= available:
        raise ValueError(message)

    # Chỉ cập nhật lịch sau khi đã xác thực số vé.
    remaining = available - quantity
    show[4] = remaining
    return show_code, remaining


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    return sort_shows([show for show in shows if show[4] > 0], "1")
