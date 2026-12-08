"""Danh sách phát nhạc: danh sách liên kết đơn có head, tail, size."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None    # bài sẽ phát đầu tiên
        self.tail = None    # bài cuối danh sách
        self.size = 0       # số bài trong danh sách

    def add_last(self, code):
        # Cho sẵn, đã đúng: thêm bài vào cuối danh sách
        node = Node(code)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def to_text(self):
        # Cho sẵn, đã đúng
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])

    def remove_first(self):
        # Phát xong bài đầu: lấy bài đầu ra khỏi danh sách và trả về mã bài
        if self.head is None:
            raise IndexError("danh sách phát đang trống")

        code = self.head.value
        self.head = self.head.next
        # Nếu danh sách chỉ có 1 node và vừa bị lấy ra thì tail cũng phải về None
        if self.head is None:
            self.tail = None
        self.size -= 1
        return code

    def remove(self, code):
        # Người nghe bỏ một bài: xóa bài có mã code, trả True nếu xóa được
        if self.head is None:
            return False

        # Trường hợp 1: bài cần xóa nằm ngay ở đầu danh sách (head)
        if self.head.value == code:
            self.head = self.head.next
            # Nếu xóa node duy nhất thì cập nhật tail về None
            if self.head is None:
                self.tail = None
            self.size -= 1
            return True

        # Trường hợp 2: bài cần xóa nằm ở giữa hoặc cuối danh sách
        prev = self.head
        while prev.next is not None:
            if prev.next.value == code:
                # Nếu node bị xóa đang là node cuối (tail) thì lùi tail về prev
                if prev.next is self.tail:
                    self.tail = prev
                prev.next = prev.next.next
                self.size -= 1
                return True
            prev = prev.next
        return False


if __name__ == "__main__":
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003"]:
        playlist.add_last(code)
    # Người nghe bỏ bài cuối, rồi thêm một bài mới
    print("Bỏ ZM003:", playlist.remove("ZM003"))
    playlist.add_last("ZM004")
    print("Danh sách phát:", playlist.to_text())
    # Người nghe bỏ bài đang đứng đầu
    print("Bỏ ZM001:", playlist.remove("ZM001"))
    print("Danh sách phát:", playlist.to_text())
    # Phát lần lượt cho tới hết danh sách
    print("Phát xong:", playlist.remove_first())
    print("Phát xong:", playlist.remove_first())
    print("Số bài còn lại:", playlist.size)
    print("Bài cuối danh sách:", playlist.tail)
    # Danh sách đã hết bài nhưng ứng dụng vẫn gọi phát tiếp
    try:
        playlist.remove_first()
    except IndexError as error:
        print(f"Không phát được: {error}")