"""Bảng giờ xe trung chuyển từ kho tổng GHN: tra chuyến kế tiếp và chuyến trong khung giờ bằng bisect."""
from bisect import bisect_left, bisect_right


def valid_time(t):
    """Có sẵn. True nếu t đúng dạng "HH:MM" với giờ 00–23, phút 00–59."""
    return len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit() and int(t[:2]) < 24 and int(t[3:]) < 60


def next_departures(times, now, k):
    """List tối đa k giờ chạy đầu tiên từ now trở đi (gồm chuyến đúng now); times đã xếp tăng dần."""
    if not valid_time(now):
        return f"Giờ không hợp lệ: {now}"
    if k <= 0:
        return []
    # Chọn bisect_left vì quy ước "đúng giờ vẫn còn": lấy từ chuyến đầu tiên >= now (kể cả giờ trùng).
    start_idx = bisect_left(times, now)
    return times[start_idx : start_idx + k]


def board_line(times, now):
    """Dòng bảng điện tử: "Chuyến kế tiếp: HH:MM" hoặc "Hết chuyến hôm nay"; giờ sai trả thông báo."""
    if not valid_time(now):
        return f"Giờ không hợp lệ: {now}"
    # Chọn bisect_left vì quy ước "đúng giờ vẫn còn": tại đúng giờ chạy, chuyến đó vẫn là chuyến kế tiếp.
    next_idx = bisect_left(times, now)
    if next_idx >= len(times):
        return "Hết chuyến hôm nay"
    return f"Chuyến kế tiếp: {times[next_idx]}"


def departures_between(times, start, end):
    """List giờ chạy trong khung [start, end], gồm cả hai đầu; khung sai hoặc giờ sai trả thông báo."""
    if not valid_time(start):
        return f"Giờ không hợp lệ: {start}"
    if not valid_time(end):
        return f"Giờ không hợp lệ: {end}"
    if start > end:
        return f"Khung giờ không hợp lệ: {start} - {end}"
    # Chọn bisect_left cho đầu dưới vì khung [start, end] gồm cả đầu start (>= start).
    left_idx = bisect_left(times, start)
    # Chọn bisect_right cho đầu trên vì khung [start, end] gồm cả đầu end (<= end, vượt qua mọi bản trùng của end).
    right_idx = bisect_right(times, end)
    return times[left_idx:right_idx]


if __name__ == "__main__":
    times = ["05:30", "06:15", "07:00", "07:00", "08:45", "10:30", "13:00", "16:20", "21:00"]
    for now in ["06:50", "07:00", "21:00", "21:01", "7:00"]:
        print(now, "|", board_line(times, now))
    print(next_departures(times, "07:00", 3))
    print(next_departures(times, "20:00", 3))
    print(departures_between(times, "07:00", "13:00"))
    print(departures_between(times, "13:00", "07:00"))
    print(board_line([], "06:00"))
