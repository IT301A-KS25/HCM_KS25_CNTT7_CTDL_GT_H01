"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng bệnh nhân chờ khám của phòng khám SmileCare.

Bệnh nhân đến trước được khám trước. Mỗi phần tử trong hàng là mã hồ sơ (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (bệnh nhân sắp được khám)
        self.tail = None    # node cuối hàng (bệnh nhân vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")

        value = self.head.value

        self.head = self.head.next

        if self.head is None:
            self.head = None
            self.tail = None
        else:
            self.tail = None
            
        self._size -= 1
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return  self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Bệnh nhân có mã hồ sơ value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        if self.head is None:
            return False

        current = self.head
        previous = None

        while current is not None:
            if current.value == value:
                # Xóa node đầu hàng
                if previous is None:
                    self.head = current.next
                else:
                    # Xóa node giữa hoặc cuối
                    previous.next = current.next

                # Nếu xóa node cuối thì cập nhật tail
                if current == self.tail:
                    self.tail = previous

                # Nếu hàng không còn phần tử
                if self.head is None:
                    self.tail = None

                self._size -= 1
                return True

            previous = current
            current = current.next

        return False
