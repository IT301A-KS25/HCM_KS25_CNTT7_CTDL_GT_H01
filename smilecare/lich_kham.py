"""Mục 4.3 và 4.4: danh sách lịch khám trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichKham:
    def __init__(self):
        self.ds_kham = []              # mã hồ sơ theo thứ tự đặt trong lịch khám
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_kham(self, ma_ho_so):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã hồ sơ vào cuối danh sách, ghi ("dat", ma_ho_so).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_kham.append(ma_ho_so)
        self._lich_su.push(("dat", ma_ho_so))
        # HOAN_THIEN (Mục 4.4)

    def huy_kham(self, ma_ho_so):
        """Huỷ lần xuất hiện đầu tiên của ma_ho_so, ghi ("huy", ma_ho_so, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        if ma_ho_so not in self.ds_kham:
            return False

        vi_tri = self.ds_kham.index(ma_ho_so)

        self.ds_kham.pop(vi_tri)

        self._lich_su.push(("huy", ma_ho_so, vi_tri))

        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã hồ sơ.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lich_su.pop()

        if thao_tac[0] == "dat":
            ma_ho_so = thao_tac[1]
            self.ds_kham.append(ma_ho_so)
        else:
            ma_ho_so = thao_tac[1]
            vi_tri = thao_tac[2]
            self.ds_kham.remove(ma_ho_so, vi_tri)

        self._lam_lai.push(thao_tac)
        return ma_ho_so

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_kham (không gọi dat_kham, huy_kham),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã hồ sơ. _lam_lai rỗng thì trả None."""
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lich_su.pop()

        if thao_tac[0] == "dat":
            ma_ho_so = thao_tac[1]
            self.ds_kham.pop()
        else:
            vi_tri = thao_tac[2]
            self.ds_kham.push(vi_tri)

        self._lam_lai.push(thao_tac)
        return ma_ho_so
