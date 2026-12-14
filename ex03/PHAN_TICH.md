# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh sách đơn** | Không cần nhập (`orders`: `list[list]`) | In từng đơn dạng `"<i>. <mã> \| <trạng thái> \| <tiền>"`, kết thúc bằng `"Tổng: <n> đơn"`. | - Danh sách rỗng `[]`: in `"Chưa có đơn nào."`. |
| **2. Nhận đơn** | `code` (`str` dạng `PC` + 4 chữ số), `amount_text` (`str` số nguyên dương) | Thêm `[code, "MOI", amount]` vào cuối `orders`, in `"Đã nhận đơn. Tổng: <n> đơn."`. | - Mã đơn sai định dạng (thiếu/thừa ký tự, không bắt đầu bằng `PC`, 4 ký tự sau không phải số): `"Lỗi: Mã đơn phải có dạng PC và 4 chữ số"`.<br>- Số tiền $\le 0$, số thực hoặc chứa chữ: `"Lỗi: Số tiền phải là số nguyên dương"`. |
| **3. Hủy đơn** | `code` (`str` dạng `PC` + 4 chữ số) | Đổi toàn bộ đơn trùng mã đang `"MOI"` sang `"HUY"`, in `"Đã hủy <k> đơn <MÃ>."`. | - Mã sai định dạng: `"Lỗi: Mã đơn phải có dạng PC và 4 chữ số"`.<br>- Không có đơn nào mang mã đó hoặc tất cả đã `"HUY"` từ trước: `"Lỗi: Không có đơn <MÃ> đang chờ"`. |
| **4. Dọn danh sách** | `sub_choice` (`str`: `"1"`, `"2"` hoặc `"3"`) | - `"1"`: bỏ mọi đơn `"HUY"` tại chỗ, in `"Đã bỏ <k> đơn hủy. Còn <n> đơn."`.<br>- `"2"`: gộp các đơn trùng mã liền nhau tại chỗ, in `"Đã gộp <k> đơn trùng. Còn <n> đơn."`.<br>- `"3"`: đảo ngược danh sách tại chỗ, in `"Đã đảo thứ tự danh sách đơn."`. | - Nhập `sub_choice` ngoài `"1"`–`"3"`: `"Lỗi: Lựa chọn dọn danh sách phải từ 1 đến 3"`.<br>- Chạy trên danh sách rỗng hoặc 1 phần tử: không lỗi, trả về `0` đơn bị bỏ/gộp. |
| **Menu chính** | `choice` (`str`: `"1"`–`"5"`) | Điều hướng vào chức năng tương ứng; chọn `"5"` thoát chương trình. | - Nhập ngoài `"1"`–`"5"`: `"Lỗi: Lựa chọn phải từ 1 đến 5"`. |

## 2. Luồng chương trình

```text
1. Khởi tạo danh sách đơn mẫu orders = make_orders() gồm 9 đơn (có lẫn đơn "HUY" và đơn trùng mã liền nhau).
2. Lặp vô tận:
   - In menu chính (1..5) và nhận lựa chọn choice từ người dùng.
   - choice == "1": gọi show_orders(orders) để hiển thị danh sách hoặc báo rỗng.
   - choice == "2": đọc code và amount_text -> gọi add_order() trong khối try-except ValueError.
   - choice == "3": đọc code -> gọi cancel_order() chuyển trạng thái các đơn đang chờ sang "HUY".
   - choice == "4": gọi clean_menu(orders) -> hiển thị menu phụ (1: drop_cancelled, 2: merge_duplicates, 3: reverse_in_place).
   - choice == "5": thoát vòng lặp và kết thúc chương trình.
   - Trường hợp khác: báo lỗi nhập sai menu chính và quay lại vòng lặp.