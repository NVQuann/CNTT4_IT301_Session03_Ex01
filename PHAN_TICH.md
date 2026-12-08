# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                                               | Kết quả in ra khi hợp lệ                                                      | Thông báo trong các bẫy                                                                                                                                                     |
| --------- | ----------------------------------------------------------------- | ----------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1         | Không nhập                                                        | Mỗi đơn một dòng kèm số thứ tự, rồi `Tổng: <số đơn> đơn, thu hộ <tổng tiền>đ` | Không có                                                                                                                                                                    |
| 2         | Mã, người nhận, quận, tiền thu hộ (str); mã `strip()` + `upper()` | `Đã thêm đơn <mã>. Hiện có <n> đơn`                                           | `Lỗi: <thông báo>` khi mã trống, mã trùng (kể cả `gh1001`), người nhận trống, quận trống, tiền không phải số nguyên không âm (`-5000`, `12.5`, `abc`); danh sách giữ nguyên |
| 3         | Mã đơn (str); `strip()` + `upper()`                               | `Tìm thấy: <đơn> (đã so sánh <k> mã)`                                         | `Không tìm thấy đơn <mã> (đã so sánh <n> mã)`                                                                                                                               |
| 4         | Tên quận (str), không phân biệt hoa thường                        | `Quận <tên> có <k> đơn`                                                       | Quận không có đơn thì k = 0                                                                                                                                                 |
| Menu      | Lựa chọn 1-5 (str)                                                | Chạy chức năng rồi in lại menu; chọn 5 thì `Đã lưu ca làm việc. Tạm biệt!`    | `abc`, `7`, `2.5`, Enter trống: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5` rồi hỏi lại                                                                            |

## 2. Luồng chương trình

```
orders = make_orders()
lặp mãi:
    in menu, nhập choice
    nếu choice không phải số nguyên 1-5: in thông báo lỗi, hỏi lại
    choice 1: in danh sách và dòng tổng
    choice 2: nhập 4 trường, gọi add_order
              ValueError -> in "Lỗi: <thông báo>"; ngược lại in xác nhận
    choice 3: nhập mã, chuẩn hóa, duyệt từ đầu, đếm so sánh,
              dừng khi gặp; in kết quả kèm số lần so sánh
    choice 4: nhập quận, duyệt hết danh sách, đếm; in kết quả
    choice 5: in lời chào, thoát vòng lặp
```

## 3. Số lần so sánh của tra cứu

| Trường hợp  | 5 đơn mẫu | n đơn |
| ----------- | --------- | ----- |
| Mã ở đầu    | 1         | 1     |
| Mã ở cuối   | 5         | n     |
| Mã không có | 5         | n     |

Tốt nhất: 1 bước. Xấu nhất: n bước.

## 4. Big-O

| Chức năng        | Big-O thời gian | Lý do                                      |
| ---------------- | --------------- | ------------------------------------------ |
| 1. Xem danh sách | O(n)            | Duyệt n đơn một lần để in và cộng tiền     |
| 2. Thêm đơn      | O(n)            | Duyệt kiểm tra trùng mã; `append` chỉ O(1) |
| 3. Tra cứu       | O(n)            | Tìm tuyến tính, xấu nhất so sánh cả n mã   |
| 4. Đếm theo quận | O(n)            | Luôn duyệt hết n đơn                       |
