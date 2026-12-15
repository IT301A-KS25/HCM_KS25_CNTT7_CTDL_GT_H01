"""Mục 4.1: các hàm có sẵn của hệ thống phòng khám SmileCare. Không sửa file này.

Mỗi bệnh nhân là một dict, ví dụ {"ma_ho_so": "HS-305", "bac_si": "Lan", "phut": 30}.
n là số bệnh nhân trong danh sách.
"""


def tim_benh_nhan(ds_benh_nhan, ma_ho_so):
    """Trả về chỉ số của bệnh nhân có mã hồ sơ ma_ho_so, không có thì trả None."""
    for i in range(len(ds_benh_nhan)):
        if ds_benh_nhan[i]["ma_ho_so"] == ma_ho_so:
            return i
    return None


def loc_trung(ds_benh_nhan):
    """Trả về list mã hồ sơ, bỏ các mã hồ sơ bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for benh_nhan in ds_benh_nhan:
        if benh_nhan["ma_ho_so"] not in ket_qua:
            ket_qua.append(benh_nhan["ma_ho_so"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng bệnh nhân ở đầu danh sách chờ vào phòng khám cho đến khi hết bệnh nhân."""
    da_goi = []
    while len(ds_cho) > 0:
        benh_nhan = ds_cho.pop(0)
        da_goi.append(benh_nhan["ma_ho_so"])
    return da_goi
