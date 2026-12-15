"""Tự kiểm tra nhanh các trường hợp cơ bản. Chạy trong thư mục smilecare: python tu_kiem_tra.py
Đạt hết ở đây CHƯA CHẮC được đủ điểm: bài được chấm thêm với nhiều dữ liệu và trường hợp biên khác.
Không sửa file này.
"""


def kiem(ten, viec):
    try:
        viec()
        print("ĐẠT       ", ten)
    except Exception as loi:
        print("CHƯA ĐẠT  ", ten, "->", type(loi).__name__, loi)


def bang(nhan, mong, kq):
    assert kq == mong, f"{nhan} phải là {mong!r}, nhận được {kq!r}"


def k42():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    q.enqueue("HS-111")
    q.enqueue("HS-222")
    bang("size() sau 2 lần enqueue", 2, q.size())
    bang("dequeue() lần 1", "HS-111", q.dequeue())
    bang("size() sau 1 lần dequeue", 1, q.size())
    bang("dequeue() lần 2", "HS-222", q.dequeue())


def k43_huy():
    from lich_kham import LichKham
    lich = LichKham()
    lich.dat_kham("HS-111")
    lich.dat_kham("HS-222")
    bang("huy_kham(\"HS-111\")", True, lich.huy_kham("HS-111"))
    bang("ds_kham sau khi huỷ", ["HS-222"], lich.ds_kham)
    bang("hoan_tac()", "HS-111", lich.hoan_tac())
    bang("ds_kham sau khi hoàn tác thao tác huỷ", ["HS-111", "HS-222"], lich.ds_kham)


def k43_dat():
    from lich_kham import LichKham
    lich = LichKham()
    lich.dat_kham("HS-111")
    lich.dat_kham("HS-222")
    bang("hoan_tac()", "HS-222", lich.hoan_tac())
    bang("ds_kham sau khi hoàn tác thao tác đặt lịch", ["HS-111"], lich.ds_kham)


def k45a():
    from de_quy import tong_phut
    bang("tong_phut([20, 35, 15])", 70, tong_phut([20, 35, 15]))
    bang("tong_phut([7])", 7, tong_phut([7]))


def k45b():
    from de_quy import la_doi_xung
    bang("la_doi_xung(\"SCS\")", True, la_doi_xung("SCS"))
    bang("la_doi_xung(\"SC\")", False, la_doi_xung("SC"))


def k44_lam_lai():
    from lich_kham import LichKham
    lich = LichKham()
    lich.dat_kham("X1")
    lich.dat_kham("X2")
    bang("hoan_tac()", "X2", lich.hoan_tac())
    bang("lam_lai() sau khi hoàn tác thao tác đặt lịch", "X2", lich.lam_lai())
    bang("ds_kham sau khi làm lại", ["X1", "X2"], lich.ds_kham)
    bang("hoan_tac() ngay sau khi làm lại", "X2", lich.hoan_tac())
    bang("ds_kham sau khi hoàn tác lần nữa", ["X1"], lich.ds_kham)
    lich.dat_kham("X3")
    bang("lam_lai() sau thao tác mới dat_kham(\"X3\")", None, lich.lam_lai())
    bang("ds_kham cuối ví dụ", ["X1", "X3"], lich.ds_kham)


def k44_xen_ke():
    from lich_kham import LichKham
    lich = LichKham()
    for bs in ["X1", "X2", "X3"]:
        lich.dat_kham(bs)
    lich.huy_kham("X1")
    lich.hoan_tac()
    lich.hoan_tac()
    bang("ds_kham sau 2 lần hoàn tác", ["X1", "X2"], lich.ds_kham)
    bang("lam_lai() lần 1", "X3", lich.lam_lai())
    bang("lam_lai() lần 2 (làm lại thao tác huỷ)", "X1", lich.lam_lai())
    bang("ds_kham sau 2 lần làm lại", ["X2", "X3"], lich.ds_kham)
    bang("hoan_tac() sau khi làm lại", "X1", lich.hoan_tac())
    bang("ds_kham cuối cùng", ["X1", "X2", "X3"], lich.ds_kham)


def k46():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    for bs in ["HS-111", "HS-222", "HS-333"]:
        q.enqueue(bs)
    bang("roi_hang(\"HS-222\")", True, q.roi_hang("HS-222"))
    bang("to_list() sau khi bệnh nhân giữa rời hàng", ["HS-111", "HS-333"], q.to_list())


print("--- PHA 1 ---")
kiem("4.2 LinkedQueue: enqueue, dequeue, size", k42)
kiem("4.3 LichKham: huy_kham rồi hoan_tac", k43_huy)
kiem("4.3 LichKham: dat_kham rồi hoan_tac", k43_dat)
kiem("4.4 LichKham: ví dụ trong đề (làm lại, hoàn tác sau khi làm lại, thao tác mới)", k44_lam_lai)
kiem("4.4 LichKham: hoàn tác, làm lại xen kẽ với thao tác huỷ", k44_xen_ke)
kiem("4.5.a tong_phut", k45a)
kiem("4.5.b la_doi_xung với 2 mã ví dụ (chưa thử mã độ dài chẵn: tự thử theo đề)", k45b)
print("--- PHA 2 ---")
kiem("4.6 roi_hang: bệnh nhân ở giữa hàng (các trường hợp biên: chạy kiem_chung.py)", k46)
