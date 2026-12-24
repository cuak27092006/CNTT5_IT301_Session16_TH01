## 1. Input / Output & Xử lý bẫy
- Quy ước tên: `ten.strip()`, so sánh trùng dùng `casefold()`.
- Quy ước giá: số nguyên `int` (không nhận `bool`, `float`, chuỗi thập phân, chữ), từ `1000` đến `500000`.
- Lỗi chuẩn (in sau `Lỗi:`):
  - `Giá phải là số nguyên từ 1000 đến 500000`
  - `Tên mặt hàng không được để trống`
  - `Mặt hàng đã có: <tên>`
  - `Không có mặt hàng <tên>`
  - `Số mặt hàng phải từ 1 đến <n>`

| Chức năng | Input | Output | Bẫy xử lý |
| :--- | :--- | :--- | :--- |
| 1. Xem bảng giá | `items` | Danh sách đã xếp tăng dần | Bẫy 3, 4: không sửa `items`, cùng giá xếp theo tên |
| 2. Thêm mặt hàng | `items`, `ten`, `gia` | `Đã thêm <ten>` | Bẫy 1, 2: trùng tên / giá sai không đổi `items` |
| 3. Đổi giá | `items`, `ten`, `gia_moi` | `Đã cập nhật <ten>` | Bẫy 1, 2: không có tên / giá sai không đổi `items` |
| 4. Xem k món rẻ nhất | `items`, `k` | `k` món đầu sau xếp | `k` ngoài `[1, n]` hoặc không phải số nguyên |
| 5. Thoát | `5` | In số mặt hàng, dừng | Không lỗi |

## 2. Selection sort trên bản chép
1. Chép sâu từng cặp: `copy_items = [[name, price] for name, price in items]`.
2. Vòng ngoài `i` từ `0` đến `n - 2`, đặt `min_idx = i`.
3. Vòng trong `j` từ `i + 1` đến `n - 1`, tìm phần tử nhỏ nhất theo `(price, name.casefold(), name)`.
4. Đổi chỗ `copy_items[i]` và `copy_items[min_idx]` nếu `min_idx != i`.

Lưu đồ:
`Bắt đầu -> Chép sâu -> i = 0 -> (i < n-1?) --No--> Trả về copy_items`
`         |Yes`
`   min_idx = i; quét j = i+1..n-1 -> swap(i, min_idx) -> i += 1`

Chạy tay 5 món mẫu `[("Cà chua", 25000), ("Hành lá", 8000), ("Cà rốt", 22000), ("Khoai tây", 32000), ("Cải ngọt", 18000)]`:
- Lượt 0: `Hành lá(8000), Cà chua(25000), Cà rốt(22000), Khoai tây(32000), Cải ngọt(18000)`
- Lượt 1: `Hành lá(8000), Cải ngọt(18000), Cà rốt(22000), Khoai tây(32000), Cà chua(25000)`
- Lượt 2: `Hành lá(8000), Cải ngọt(18000), Cà rốt(22000), Khoai tây(32000), Cà chua(25000)`
- Lượt 3: `Hành lá(8000), Cải ngọt(18000), Cà rốt(22000), Cà chua(25000), Khoai tây(32000)`

## 3. Độ phức tạp & Chép sâu
- Số phép so sánh: `n * (n - 1) / 2` (với `n = 2000` là `1.999.000` lần).
- Dù gần xếp xong vẫn tốn như nhau vì phải quét hết đoạn chưa xếp để tìm min.
- Phải chép từng cặp `[tên, giá]` vì chép list ngoài vẫn chia sẻ tham chiếu list con; đổi giá ở một nơi sẽ làm lệch bảng kia.