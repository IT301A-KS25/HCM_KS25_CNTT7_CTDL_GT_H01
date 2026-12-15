"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_phut(ds_phut):
    """Tổng số phút khám trong list ds_phut, tính bằng đệ quy.
    Ví dụ: tong_phut([20, 35, 15]) trả 70; tong_phut([]) trả 0."""
    if ds_phut is None:
        return 0
    return ds_phut[0] + tong_phut[ds_phut[1:]]


def la_doi_xung(ma):
    """Mã giảm giá đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("SCS") trả True; la_doi_xung("SC") trả False."""
    # SUA_LOI
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])


# print(tong_phut([20, 35, 15]))
