# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch | Lựa chọn `1`, rồi tiêu chí `1`, `2` hoặc `3` (chuỗi) | In các suất đã xếp, kể cả suất hết vé; ví dụ `1. S02 \| 09:15 \| P1 \| Doraemon \| 120 ghế`. | Cùng giờ ở tiêu chí 1: phòng nhỏ trước. Cùng số ghế ở tiêu chí 2: giờ sớm trước, rồi phòng nhỏ trước. Cả ba tiêu chí chỉ xếp một lần trên list mới, không đổi lịch gốc. Tiêu chí sai: `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`. |
| 2. Đặt vé | Lựa chọn `2`, mã suất và số vé (chuỗi) | Bỏ khoảng trắng quanh mã, không phân biệt hoa thường. Đặt 80 vé cho `S05` in `Đã đặt vé suất S05, còn 0 ghế`. | Mã lạ: `Lỗi: Không có suất <mã>`. Suất hết vé: `Lỗi: Suất <mã> đã hết vé`. Số vé không nguyên, rỗng hoặc ngoài khoảng: `Lỗi: Số vé phải từ 1 đến <ghế trống>`. Không trừ ghế khi báo lỗi. |
| 3. Xem suất còn vé | Lựa chọn `3` (chuỗi) | Chỉ in suất có ghế trống lớn hơn 0, xếp theo giờ rồi theo phòng. | Suất hết vé ban đầu hoặc vừa về 0 đều bị loại khỏi kết quả. Nếu không còn suất nào, không in dòng suất. |
| 4. Thoát | Lựa chọn `4` (chuỗi) | `Tạm biệt!` rồi kết thúc. | Không thay đổi lịch. |
| Lựa chọn khác | Ví dụ `0`, chữ hoặc chuỗi rỗng | Không thực hiện thao tác. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi quay lại menu. |

## 2. Luồng chương trình

1. Khởi tạo `shows` theo thứ tự lên lịch bằng `make_shows()`. In menu, đọc lựa chọn và bỏ khoảng trắng hai đầu.
2. Nếu chọn `1`, in menu phụ rồi kiểm tra tiêu chí. Gọi `sort_shows()` một lần và in kết quả. Hàm trả list ngoài mới, không thay đổi thứ tự hoặc nội dung dòng trong lúc xếp.
3. Nếu chọn `2`, đọc mã và số vé. `book()` tìm suất theo mã, kiểm tra hết vé trước, rồi kiểm tra số vé. Chỉ khi hợp lệ mới trừ ghế trống và trả mã cùng số ghế còn lại để CLI in.
4. Nếu chọn `3`, lọc suất có ghế trống rồi gọi `sort_shows()` theo tiêu chí `1`. Nếu chọn `4`, in lời chào và kết thúc.
5. Lỗi dữ liệu được ném bằng `ValueError` ở hàm nghiệp vụ; CLI thêm tiền tố `Lỗi: ` rồi quay lại menu. Các hàm nghiệp vụ không gọi `input()` hoặc `print()`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

| Tiêu chí | Khóa | Thứ tự |
|---|---|---|
| `1` | `(giờ, phòng)` | Giờ tăng, cùng giờ thì số phòng tăng. |
| `2` | `(-ghế_trống, giờ, phòng)` | Ghế giảm, rồi giờ và số phòng tăng. |
| `3` | `(tên_phim, giờ)` | Tên phim A–Z theo thứ tự chuỗi Python, cùng phim thì giờ tăng. |

Python so tuple từ trái sang phải: thành phần khác đầu tiên quyết định thứ tự. Nếu mọi thành phần đều bằng nhau, `sorted()` ổn định nên giữ thứ tự lên lịch giữa các suất đó. Giờ có dạng `HH:MM` nên thứ tự chuỗi khớp với thứ tự thời gian; phòng là số nguyên. Số ghế được đổi dấu để `-120 < -80 < -42 < 0`, đưa suất còn nhiều ghế lên trước nhưng không đảo giờ hay phòng.

| Suất theo thứ tự lên lịch | Khóa tiêu chí 2 | Vị trí sau khi xếp |
|---|---|---:|
| `S01` | `(-42, '19:30', 3)` | 5 |
| `S02` | `(-120, '09:15', 1)` | 1 |
| `S03` | `(-42, '09:15', 2)` | 3 |
| `S04` | `(0, '21:50', 1)` | 6 |
| `S05` | `(-80, '14:00', 2)` | 2 |
| `S06` | `(-42, '19:30', 1)` | 4 |

Kết quả: `S02 → S05 → S03 → S06 → S01 → S04`. Trong nhóm 42 ghế, `S03` có giờ sớm hơn. Hai suất 19:30 còn lại xếp `S06` (phòng 1) trước `S01` (phòng 3).

## 4. Vì sao reverse=True sai

Nếu dùng khóa `(ghế trống, giờ, phòng)` với `reverse=True`, cả ba thành phần đều được xếp giảm dần. Trong nhóm 42 ghế, `19:30` đứng trước `09:15`; giữa hai suất 19:30, phòng `3` lại đứng trước phòng `1`. Kết quả sai của nhóm là `S01 → S06 → S03` thay vì `S03 → S06 → S01`. Toàn lịch khi dùng khóa sai thành `S02 → S05 → S01 → S06 → S03 → S04`.

## 5. Big-O, sorted và list.sort()

Với `n` suất và khóa có kích thước giới hạn, `sort_shows()` gọi `sorted()` đúng một lần và tính khóa một lần cho mỗi suất. Thời gian xấu nhất là `O(n log n)`; Python có thể xử lý trong `O(n)` nếu dữ liệu đã theo thứ tự khóa. Bộ nhớ phụ là `O(n)` cho list kết quả, khóa và vùng trộn. Vì vậy cả ba tiêu chí đều có thể xử lý dữ liệu lớn mà không phải sắp xếp nhiều lượt.

`sorted(shows, key=...)` tạo list ngoài mới từ các phần tử của `shows`, rồi xếp list mới. Hai list vẫn tham chiếu đến cùng các dòng suất; khi chỉ xem, chương trình không sửa dòng nào. Ngược lại, `shows.sort()` xếp tại chỗ nên làm mất thứ tự lên lịch và trả `None`, không trả bản sao hay trả lại `shows`.
