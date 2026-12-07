# PHÂN TÍCH – Pharmacity Order Cleanup CLI

## 1. Input / Output từng chức năng

| Chức năng | Input | Output thành công | Lỗi / trường hợp biên |
|---|---|---|---|
| `make_orders()` | Không có | Bản sao 9 đơn mẫu | Mỗi đơn được sao chép riêng để thao tác không làm đổi `SAMPLE` |
| Xem danh sách | Danh sách đơn | In từng dòng `<i>. <mã> \| <trạng thái> \| <tiền>` và `Tổng: <n> đơn` | Danh sách rỗng: `Chưa có đơn nào.` |
| Nhận đơn `add_order` | Mã `PC` + 4 chữ số; số tiền | Thêm `[MÃ, "MOI", số_tiền]` vào cuối và trả đơn mới | Mã sai: `Mã đơn phải có dạng PC và 4 chữ số`; tiền không phải số nguyên dương: `Số tiền phải là số nguyên dương`. Mã chữ thường/khoảng trắng ngoài được chuẩn hóa |
| Hủy đơn `cancel_order` | Mã đơn | Chuyển mọi đơn cùng mã đang `MOI` sang `HUY`; trả số đơn hủy | Mã sai: lỗi định dạng mã; không có đơn đang chờ: `Không có đơn <MÃ> đang chờ`. Đơn đã HUY không bị đổi lại |
| `compact` | Danh sách đơn | Dồn mọi `MOI` lên đầu, giữ thứ tự MOI; trả `(số_MOI, số_lần_gán)` | Danh sách rỗng trả `(0, 0)`; danh sách chỉ có HUY trả `(0, 0)` |
| Bỏ đơn hủy | Danh sách đơn | Bỏ toàn bộ HUY; in `Đã bỏ <k> đơn hủy. Còn <n> đơn.` | Không có HUY thì `k = 0`; danh sách rỗng vẫn an toàn; thứ tự MOI không đổi |
| Gộp đơn trùng | Danh sách đơn | Giữ đơn đầu mỗi nhóm mã trùng liền nhau; in `Đã gộp <k> đơn trùng. Còn <n> đơn.` | `A, B, A` không gộp; danh sách rỗng hoặc một đơn không lỗi |
| Đảo thứ tự | Danh sách đơn | Đảo tại chỗ; in `Đã đảo thứ tự danh sách.` | Rỗng hoặc một đơn giữ nguyên, không lỗi |
| Menu chính | Lựa chọn 1–5 | Gọi chức năng; 5 in `Đã chốt danh sách đơn. Tạm biệt!` | Sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Menu phụ | Lựa chọn 1–3 | Gọi thao tác dọn tương ứng | Sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Tạo danh sách bằng `make_orders()`.
2. In menu chính trong vòng lặp.
3. Chọn 1: gọi `show_orders`.
4. Chọn 2: nhập mã và tiền; gọi `add_order`; bắt `ValueError` để in `Lỗi: <thông báo>`.
5. Chọn 3: nhập mã; gọi `cancel_order`; in số đơn được hủy hoặc lỗi.
6. Chọn 4: hiện menu phụ. Lựa chọn 1 gọi `drop_cancelled`; 2 gọi `merge_duplicates`; 3 gọi `reverse_in_place`.
7. Chọn 5: in lời chào tạm biệt và thoát. Các dữ liệu sai chỉ báo lỗi, không làm dừng vòng lặp.

### Mã giả `compact`

```text
write = 0
assignments = 0
for read từ 0 đến len(orders)-1:
    nếu orders[read] có trạng thái MOI:
        nếu read khác write:
            hoán đổi orders[write] và orders[read]
            assignments += 2
        write += 1
trả về (write, assignments)
```

Mỗi đơn MOI được đưa về vị trí `write` kế tiếp. Khi hoán đổi, đơn HUY bị đẩy về phía sau. Vì chỉ tăng `write` sau khi gặp MOI nên thứ tự tương đối giữa các đơn MOI được giữ nguyên.

## 3. Chạy tay `compact` trên 9 đơn mẫu

Quy ước: `M` là MOI, `H` là HUY; `w` là chỉ số ghi, `r` là chỉ số đọc. Chỉ số bắt đầu từ 0. Một lần hoán đổi gán hai phần tử của list nên tính 2 lần gán.

Danh sách ban đầu:

```text
[1001M, 1002H, 1003M, 1003M, 1004H, 1005M, 1005M, 1005M, 1006M]
```

| Bước | r | Đơn đọc | w trước xử lý | Hành động | List sau bước |
|---:|---:|---|---:|---|---|
| 1 | 0 | 1001M | 0 | Đã đúng vị trí, không gán; w=1 | `[1001M,1002H,1003M,1003M,1004H,1005M,1005M,1005M,1006M]` |
| 2 | 1 | 1002H | 1 | Bỏ qua | `[1001M,1002H,1003M,1003M,1004H,1005M,1005M,1005M,1006M]` |
| 3 | 2 | 1003M | 1 | Đổi chỗ vị trí 1 và 2; +2; w=2 | `[1001M,1003M,1002H,1003M,1004H,1005M,1005M,1005M,1006M]` |
| 4 | 3 | 1003M | 2 | Đổi chỗ vị trí 2 và 3; +2; w=3 | `[1001M,1003M,1003M,1002H,1004H,1005M,1005M,1005M,1006M]` |
| 5 | 4 | 1004H | 3 | Bỏ qua | `[1001M,1003M,1003M,1002H,1004H,1005M,1005M,1005M,1006M]` |
| 6 | 5 | 1005M | 3 | Đổi chỗ vị trí 3 và 5; +2; w=4 | `[1001M,1003M,1003M,1005M,1004H,1002H,1005M,1005M,1006M]` |
| 7 | 6 | 1005M | 4 | Đổi chỗ vị trí 4 và 6; +2; w=5 | `[1001M,1003M,1003M,1005M,1005M,1002H,1004H,1005M,1006M]` |
| 8 | 7 | 1005M | 5 | Đổi chỗ vị trí 5 và 7; +2; w=6 | `[1001M,1003M,1003M,1005M,1005M,1005M,1004H,1002H,1006M]` |
| 9 | 8 | 1006M | 6 | Đổi chỗ vị trí 6 và 8; +2; w=7 | `[1001M,1003M,1003M,1005M,1005M,1005M,1006M,1002H,1004H]` |

Kết quả: 7 đơn MOI ở đầu, 2 đơn HUY ở cuối. Có 6 lần hoán đổi, mỗi lần gán 2 phần tử list, nên `assignments = 12`. `compact` không thay đổi độ dài danh sách.

## 4. So sánh xóa bằng `remove` và dồn tại chỗ

### Cách cũ: `remove` trong vòng lặp

Mỗi lần xóa một phần tử ở giữa list, Python phải dịch các phần tử phía sau sang trái một vị trí. Nếu có nhiều đơn HUY xen kẽ, tổng số phần tử phải dịch có thể là:

```text
(n-1) + (n-2) + ... + 1 = n(n-1)/2 = O(n²)
```

Với 200.000 đơn, trường hợp xấu có thể cần dịch xấp xỉ 20 tỷ phần tử. Ngoài ra, xóa khi đang duyệt dễ làm bỏ sót phần tử kế tiếp.

### Cách mới: dồn tại chỗ

`compact` duyệt list một lượt bằng `read_index`, chỉ số `write_index` đánh dấu vị trí tiếp theo dành cho đơn MOI. Khi gặp MOI ở vị trí khác `write_index`, hoán đổi hai phần tử. Mỗi phần tử được đọc tối đa một lần, vì vậy thời gian `O(n)`, bộ nhớ phụ `O(1)`.

`drop_cancelled` gọi `compact`, sau đó dùng `del orders[kept:]` đúng một lần để cắt phần đuôi. Phần cắt chỉ xóa một đoạn liên tục ở cuối list, không cần dịch các phần tử còn lại. Vì vậy thao tác này chấp nhận được và toàn bộ thuật toán vẫn `O(n)`.

## 5. Độ phức tạp các hàm

Gọi `n` là số đơn trong danh sách.

| Hàm | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---:|---:|---|
| `make_orders` | `O(n)` | `O(n)` | Sao chép danh sách mẫu |
| `add_order` | Trung bình `O(1)` | `O(1)` | Thêm cuối list; có thể có chi phí cấp phát khi list tăng dung lượng |
| `cancel_order` | `O(n)` | `O(1)` | Duyệt toàn bộ đơn để hủy mọi mã trùng đang MOI |
| `compact` | `O(n)` | `O(1)` | Một lượt đọc, hoán đổi tại chỗ |
| `drop_cancelled` | `O(n)` | `O(1)` | Dồn một lượt và cắt đuôi một lần |
| `merge_duplicates` | `O(n)` | `O(1)` | Một lượt đọc/ghi, chỉ so sánh mã liền kề |
| `reverse_in_place` | `O(n)` | `O(1)` | Hoán đổi hai đầu cho đến giữa |
| `show_orders` | `O(n)` | `O(1)` | In từng đơn |

Các hàm nghiệp vụ không gọi `input()` hoặc `print()`. Các thao tác dọn sửa chính list tại chỗ; không dùng `pop`, `remove`, `insert`, `reverse()`, slicing đảo ngược hoặc `reversed()`.
