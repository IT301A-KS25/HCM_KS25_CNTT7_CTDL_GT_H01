"""Mục 4.8 (Pha 2): chạy roi_hang với 4 trường hợp biên và in kết quả. Không sửa file này.
Chạy trong thư mục smilecare: python kiem_chung.py
"""
from hang_doi import LinkedQueue


def tao(*ds_ma_ho_so):
    q = LinkedQueue()
    for ma_ho_so in ds_ma_ho_so:
        q.enqueue(ma_ho_so)
    return q


def in_hang(q):
    return (f"to_list() = {q.to_list()}; size() = {q.size()}; "
            f"head is None: {q.head is None}; tail is None: {q.tail is None}")


def truong_hop(so, ten, viec):
    print(f"TH{so}. {ten}")
    try:
        viec()
    except Exception as loi:
        print("   Lỗi:", type(loi).__name__, loi)


def th1():
    q = tao()
    kq = q.roi_hang("HS-111")
    print(f"   roi_hang trả {kq}; {in_hang(q)}")


def th2():
    q = tao("HS-111")
    kq = q.roi_hang("HS-111")
    print(f"   roi_hang trả {kq}; {in_hang(q)}")


def th3():
    q = tao("HS-111", "HS-222", "HS-333")
    kq = q.roi_hang("HS-333")
    print(f"   roi_hang trả {kq}; {in_hang(q)}")
    q.enqueue("HS-444")
    print(f"   Sau khi thêm HS-444: {in_hang(q)}")


def th4():
    q = tao("HS-111", "HS-222")
    kq = q.roi_hang("HS-999")
    print(f"   roi_hang trả {kq}; {in_hang(q)}")


truong_hop(1, "Hàng rỗng, gọi roi_hang(\"HS-111\")", th1)
truong_hop(2, "Hàng chỉ có HS-111, bệnh nhân đó rời hàng", th2)
truong_hop(3, "Hàng HS-111, HS-222, HS-333; bệnh nhân cuối rời hàng, sau đó thêm HS-444", th3)
truong_hop(4, "Hàng HS-111, HS-222; gọi roi_hang(\"HS-999\") (không có trong hàng)", th4)
