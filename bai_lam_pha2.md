# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:** Nguyễn Thị Thu Hiền
- **Lớp:** KCM_KS25_CNTT7
- **Link repository:** https://github.com/IT301A-KS25/HCM_KS25_CNTT7_CTDL_GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** chat gpt 
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://chatgpt.com/share/6b20ab7a-a0b8-83ec-a340-2545695e4478

## 4.6. Bệnh nhân rời hàng chờ

> Chấm trực tiếp trên file smilecare/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file smilecare/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py
..                                                                 [100%]
2 passed in 0.10s

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("HS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có HS-111, bệnh nhân đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng HS-111, HS-222, HS-333; bệnh nhân cuối rời hàng, sau đó thêm HS-444
   roi_hang trả True; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm HS-444: to_list() = ['HS-111', 'HS-222', 'HS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng HS-111, HS-222; gọi roi_hang("HS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['HS-111', 'HS-222']; size() = 2; head is None: False; tail is None: False


| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Hàng rỗng, phương thức trả về False và head, tail đều là None. |
| TH2. Hàng chỉ có 1 bệnh nhân, bệnh nhân đó rời hàng | Đúng | Xóa thành công bệnh nhân duy nhất, head và tail đều được cập nhật thành None, size bằng 0.|
| TH3. Bệnh nhân cuối rời hàng, sau đó thêm 1 bệnh nhân mới | Đúng |Xóa bệnh nhân cuối thành công, tail được cập nhật đúng. Sau đó enqueue bệnh nhân mới, thứ tự hàng vẫn chính xác. |
| TH4. Mã hồ sơ không có trong hàng | Đúng | Không tìm thấy mã hồ sơ, phương thức trả về False và hàng đợi giữ nguyên thứ tự, số lượng.|

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Phải duyệt lần lượt các node trong hàng, trường hợp xấu nhất phải kiểm tra toàn bộ n node. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật liên kết next của node đứng trước để bỏ qua node cần xóa |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?
Không giảm, độ phức tạp vẫn là (O(n)). Danh sách liên kết đôi giúp xóa node thuận tiện hơn nhờ có liên kết prev và next, nhưng vẫn phải duyệt hàng để tìm node có giá trị value