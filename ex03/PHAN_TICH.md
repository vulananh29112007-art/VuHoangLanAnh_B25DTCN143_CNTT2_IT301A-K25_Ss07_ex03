# Phân tích lỗi: bỏ bài hát khỏi danh sách phát

## 1. Sau remove("ZM003"), tail trỏ tới node nào? Node đó còn trong danh sách không?

- Sau lệnh `remove("ZM003")`, `tail` vẫn trỏ tới **node chứa `"ZM003"`**.
- Node `"ZM003"` **không còn nằm trong danh sách chính** nữa, vì lệnh `prev.next = prev.next.next` đã ngắt liên kết từ node `"ZM002"` sang `"ZM003"` (lúc này `ZM002.next` trỏ tới `None`), nhưng thuộc tính `self.tail` không được cập nhật lùi về `"ZM002"`.

## 2. add_last("ZM004") nối vào node nào? Vì sao duyệt từ head không thấy ZM004?

- Lệnh `add_last("ZM004")` nối node mới `"ZM004"` vào sau `self.tail`, tức là nối vào **node `"ZM003"` bị cô lập** (`ZM003 -> ZM004 -> None`), sau đó cập nhật `self.tail = ZM004`.
- Khi gọi `to_text()` để duyệt từ `head`: con trỏ đi từ `ZM001 -> ZM002 -> None` rồi dừng lại. Vì `"ZM002"` không hề có liên kết tới `"ZM003"` hay `"ZM004"` nên bài `"ZM004"` hoàn toàn biến mất khỏi danh sách phát.

## 3. Lệnh cần thêm trong remove để tail đúng khi xóa node cuối

- Trong vòng lặp của `remove`, ngay trước câu lệnh ngắt liên kết `prev.next = prev.next.next`, cần kiểm tra xem node sắp bị xóa (`prev.next`) có phải là node cuối (`self.tail`) hay không; nếu đúng thì lùi `self.tail` về node đứng trước (`prev`):
```python
if prev.next is self.tail:
    self.tail = prev
prev.next = prev.next.next