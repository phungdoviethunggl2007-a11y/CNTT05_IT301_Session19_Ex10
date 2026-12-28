# Phân tích và thiết kế: bảng giờ xe trung chuyển

## 1. Input / Output

Quy ước chung trên tập dữ liệu thử chuẩn: `times: list[str]` gồm các chuỗi `"HH:MM"` đã sắp xếp tăng dần (có thể rỗng hoặc chứa phần tử trùng). Các hàm không làm thay đổi `times`.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `next_departures(times, now, k)` | `times`: `list[str]`, `now`: `str`, `k`: `int` | `list[str]` gồm tối đa `k` giờ chạy đầu tiên thỏa mãn `t >= now` | **Bẫy 1 (đúng giờ):** gồm chuyến đúng `now` (vd `now="07:00"` bắt đầu từ `"07:00"`).<br>**Bẫy 2 (giờ trùng):** giữ đủ các chuyến trùng giờ (vd `["07:00", "07:00", "08:45"]`).<br>**Bẫy 3 (giờ sai):** `valid_time(now)` là `False` trả `"Giờ không hợp lệ: {now}"`.<br>**Bẫy 4 (cuối ngày, `k <= 0`, rỗng):** còn ít hơn `k` chuyến trả phần còn lại; không còn chuyến hoặc `times` rỗng trả `[]`; `k <= 0` trả `[]`.<br>**Bẫy 5 (lớn, bất biến):** lát cắt tạo list mới, không sửa `times`, chạy $O(\log n + k)$. |
| `board_line(times, now)` | `times`: `list[str]`, `now`: `str` | `str` dạng `"Chuyến kế tiếp: HH:MM"` với chuyến đầu tiên thỏa mãn `t >= now` | **Bẫy 1 (đúng giờ):** lúc `"07:00"` trả `"Chuyến kế tiếp: 07:00"`, lúc `"21:00"` trả `"Chuyến kế tiếp: 21:00"`, lúc `"21:01"` trả `"Hết chuyến hôm nay"`.<br>**Bẫy 2 (giờ trùng):** lấy phần tử đầu tiên ở vị trí `bisect_left`, không bỏ sót chuyến trùng.<br>**Bẫy 3 (giờ sai):** `valid_time(now)` là `False` trả `"Giờ không hợp lệ: {now}"`.<br>**Bẫy 4 (cuối ngày, rỗng):** quá giờ cuối hoặc `times == []` trả `"Hết chuyến hôm nay"`.<br>**Bẫy 5 (lớn, bất biến):** chỉ đọc theo chỉ số, không sửa `times`, chạy $O(\log n)$. |
| `departures_between(times, start, end)` | `times`: `list[str]`, `start`: `str`, `end`: `str` | `list[str]` gồm các giờ chạy thỏa mãn `start <= t <= end` | **Bẫy 1 (đúng giờ):** gồm cả chuyến đúng `start` và đúng `end`.<br>**Bẫy 2 (giờ trùng):** khung `["07:00", "07:00"]` trả `["07:00", "07:00"]`.<br>**Bẫy 3 (giờ/khung sai):** kiểm tra `start` trước rồi `end`, sai trả `"Giờ không hợp lệ: {t}"`; nếu `start > end` trả `"Khung giờ không hợp lệ: {start} - {end}"` (không trả `[]`).<br>**Bẫy 4 (rỗng / không có chuyến):** `times == []` hoặc không có chuyến trong khung trả `[]`.<br>**Bẫy 5 (lớn, bất biến):** lát cắt tạo list mới, không sửa `times`, chạy $O(\log n + m)$. |

## 2. Chọn `bisect_left` hay `bisect_right`

Vì chuỗi `"HH:MM"` có đủ 2 chữ số cho giờ và phút theo chuẩn 24 giờ, thứ tự từ điển trùng khớp hoàn toàn với thứ tự thời gian trong ngày.

- **`next_departures(times, now, k)` — chọn `bisect_left(times, now)`:**
  Theo quy ước **"đúng giờ vẫn còn"**, chuyến có giờ bằng `now` vẫn đang xếp hàng nên phải được giữ lại. `bisect_left` trả về chỉ số đầu tiên mà mọi phần tử từ đó trở đi đều `>= now`. Nếu dùng `bisect_right`, toàn bộ các chuyến trùng `now` sẽ bị bỏ qua (tái diễn lỗi 07:00 nhảy sang 08:45).
- **`board_line(times, now)` — chọn `bisect_left(times, now)`:**
  Tương tự, chuyến kế tiếp là phần tử đầu tiên `>= now`. `bisect_left(times, now)` trỏ đúng vào chuyến đầu tiên từ `now` trở đi; nếu bằng `len(times)` nghĩa là không còn chuyến nào trong ngày.
- **`departures_between(times, start, end)` — chọn `bisect_left` cho biên trái và `bisect_right` cho biên phải:**
  Theo quy ước **"gồm cả hai đầu"** (`[start, end]`):
  - **Biên trái (`left_idx = bisect_left(times, start)`):** đứng tại phần tử đầu tiên `>= start`, nên bao gồm mọi chuyến đúng `start` (kể cả khi có nhiều chuyến trùng `start`).
  - **Biên phải (`right_idx = bisect_right(times, end)`):** đứng ngay sau phần tử cuối cùng `<= end` (tức phần tử đầu tiên `> end`), nên lát cắt `times[left_idx:right_idx]` lấy trọn cả các chuyến đúng `end` (kể cả khi trùng `end`). Nếu dùng `bisect_left` cho biên phải sẽ làm mất các chuyến đúng `end`.

**Bảng kết quả trên list kịch bản** `times = ["05:30", "06:15", "07:00", "07:00", "08:45", "10:30", "13:00", "16:20", "21:00"]` (độ dài 9, chỉ số `0..8`):

| Giờ | `bisect_left` | `bisect_right` | Ý nghĩa thực tế trên `times` |
|---|---|---|---|
| `"07:00"` | `2` | `4` | `times[2]` là `"07:00"` đầu tiên (còn 2 chuyến 07:00 ở chỉ số 2, 3); `times[4]` là `"08:45"`. |
| `"13:00"` | `6` | `7` | `times[6]` là `"13:00"`; `times[7]` là `"16:20"`, nên biên phải của khung `[..., "13:00"]` là `7` để gồm `"13:00"`. |
| `"21:01"` | `9` | `9` | Bằng `len(times) == 9`, không còn chuyến nào từ `"21:01"` trở đi. |

## 3. Thiết kế từng bước và lưu đồ

### 3.1. Thiết kế từng bước

**Hàm `next_departures(times, now, k)`**
- **B1:** Kiểm tra `valid_time(now)`. Nếu `False`, trả về `f"Giờ không hợp lệ: {now}"`.
- **B2:** Nếu `k <= 0`, trả về `[]`.
- **B3:** Tính `start_idx = bisect_left(times, now)`.
- **B4:** Trả về lát cắt `times[start_idx : start_idx + k]`.

**Hàm `board_line(times, now)`**
- **B1:** Kiểm tra `valid_time(now)`. Nếu `False`, trả về `f"Giờ không hợp lệ: {now}"`.
- **B2:** Tính `next_idx = bisect_left(times, now)`.
- **B3:** Nếu `next_idx >= len(times)`, trả về `"Hết chuyến hôm nay"`.
- **B4:** Ngược lại, trả về `f"Chuyến kế tiếp: {times[next_idx]}"`.

**Hàm `departures_between(times, start, end)`**
- **B1:** Kiểm tra `valid_time(start)`. Nếu `False`, trả về `f"Giờ không hợp lệ: {start}"`.
- **B2:** Kiểm tra `valid_time(end)`. Nếu `False`, trả về `f"Giờ không hợp lệ: {end}"`.
- **B3:** Nếu `start > end`, trả về `f"Khung giờ không hợp lệ: {start} - {end}"`.
- **B4:** Tính biên trái `left_idx = bisect_left(times, start)` và biên phải `right_idx = bisect_right(times, end)`.
- **B5:** Trả về lát cắt `times[left_idx:right_idx]`.

### 3.2. Lưu đồ hàm `departures_between(times, start, end)`

```mermaid
flowchart TD
    A["Bắt đầu: times, start, end"] --> B{"valid_time(start)?"}
    B -- "Sai" --> C["Trả về: Giờ không hợp lệ: start"]
    B -- "Đúng" --> D{"valid_time(end)?"}
    D -- "Sai" --> E["Trả về: Giờ không hợp lệ: end"]
    D -- "Đúng" --> F{"start > end?"}
    F -- "Đúng" --> G["Trả về: Khung giờ không hợp lệ: start - end"]
    F -- "Sai" --> H["left_idx = bisect_left(times, start)"]
    H --> I["right_idx = bisect_right(times, end)"]
    I --> J["Trả về: times[left_idx:right_idx]"]
```

## 4. Bộ dữ liệu thử

Dữ liệu nền: `times = ["05:30", "06:15", "07:00", "07:00", "08:45", "10:30", "13:00", "16:20", "21:00"]`.

| Bẫy | Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| Bẫy 1 (đúng giờ) | `board_line(times, "07:00")` | `'Chuyến kế tiếp: 07:00'` | `'Chuyến kế tiếp: 07:00'` |
| Bẫy 1 (quá giờ cuối) | `board_line(times, "21:01")` | `'Hết chuyến hôm nay'` | `'Hết chuyến hôm nay'` |
| Bẫy 2 (giờ trùng, `next_departures`) | `next_departures(times, "07:00", 3)` | `['07:00', '07:00', '08:45']` | `['07:00', '07:00', '08:45']` |
| Bẫy 2 (giờ trùng, khung 1 điểm) | `departures_between(times, "07:00", "07:00")` | `['07:00', '07:00']` | `['07:00', '07:00']` |
| Bẫy 3 (giờ sai dạng) | `board_line(times, "7:00")` | `'Giờ không hợp lệ: 7:00'` | `'Giờ không hợp lệ: 7:00'` |
| Bẫy 3 (khung ngược) | `departures_between(times, "13:00", "07:00")` | `'Khung giờ không hợp lệ: 13:00 - 07:00'` | `'Khung giờ không hợp lệ: 13:00 - 07:00'` |
| Bẫy 3 (giờ `end` sai) | `departures_between(times, "07:00", "12:60")` | `'Giờ không hợp lệ: 12:60'` | `'Giờ không hợp lệ: 12:60'` |
| Bẫy 4 (ít hơn `k` chuyến) | `next_departures(times, "20:00", 3)` | `['21:00']` | `['21:00']` |
| Bẫy 4 (`k = 0`) | `next_departures(times, "05:00", 0)` | `[]` | `[]` |
| Bẫy 4 (list rỗng) | `board_line([], "06:00")` | `'Hết chuyến hôm nay'` | `'Hết chuyến hôm nay'` |
| Bẫy 5 (50.000 giờ, 10.000 truy vấn & bất biến) | `10.000` lần `board_line(big, q)` với `len(big) = 50.000`; kiểm tra `times_copy == times` | `times_copy == times` (`True`) và thời gian `< 2s` | `unchanged: True`, thời gian `0.0114s` (`< 2s`) |

## 5. Độ phức tạp

Gọi $n = \text{len}(\text{times})$ là số giờ chạy trong ngày và $k$ là số chuyến cần lấy (hoặc $m = \text{right\_idx} - \text{left\_idx}$ là số chuyến nằm trong khung `[start, end]`).

| Hàm | Thời gian (bisect + cắt) | Không gian phụ | So với duyệt tuần tự list |
|---|---|---|---|
| `board_line` | $O(\log n)$ | $O(1)$ | Duyệt list mất $O(n)$ mỗi lần cập nhật; với $q = 10{,}000$ truy vấn và $n = 50{,}000$, duyệt tuần tự cần tới $\approx 5 \times 10^8$ phép so sánh, còn `bisect_left` chỉ cần $\approx 10{,}000 \times \lceil \log_2 50{,}000 \rceil \approx 1.6 \times 10^5$ phép so sánh (nhanh hơn hàng nghìn lần). |
| `next_departures` | $O(\log n + \min(k, n))$ | $O(\min(k, n))$ cho list lát cắt mới | Duyệt list mất $O(n)$ để tìm vị trí đầu tiên $\ge \text{now}$, đặc biệt chậm khi `now` nằm về cuối ngày; `bisect_left` nhảy thẳng tới vị trí bắt đầu trong $O(\log n)$ rồi chỉ cắt tối đa $k$ phần tử. |
| `departures_between` | $O(\log n + m)$ | $O(m)$ cho list lát cắt mới | Duyệt list luôn quét qua toàn bộ $n$ phần tử ($O(n)$) dù khung giờ chỉ có $m \ll n$ chuyến; dùng `bisect_left` + `bisect_right` tìm 2 biên trong $O(\log n)$ và chỉ mất $O(m)$ để tạo kết quả. |
