"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    hang = LinkedQueue()

    hang.enqueue("BN01")
    hang.enqueue("BN02")
    hang.enqueue("BN03")

    # Bệnh nhân cuối rời hàng
    assert hang.roi_hang("BN03") == True

    # Thêm bệnh nhân mới
    hang.enqueue("BN04")

    # Kiểm tra thứ tự bệnh nhân
    assert hang.to_list() == ["BN01", "BN02", "BN04"]



def test_roi_benh_nhan_dau_hang():
    hang = LinkedQueue()

    hang.enqueue("BN01")
    hang.enqueue("BN02")

    # Bệnh nhân đầu rời hàng
    assert hang.roi_hang("BN01") == True

    # Kiểm tra bệnh nhân tiếp theo được lấy ra
    assert hang.dequeue() == "BN02"
    assert hang.is_empty() == True
