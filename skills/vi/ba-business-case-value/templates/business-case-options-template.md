# Hồ sơ Kinh doanh (Business Case), Phương án Thiết kế & Phân tích Tài chính

- **Tên dự án:** `<Tên dự án>`
- **Tỷ suất chiết khấu:** `10%` ｜ **Kỳ đánh giá:** `3 năm`

---

## 1. Các Phương án Thiết kế (BABOK 7.5)

| Mã phương án | Hướng tiếp cận | Mô tả & Phân bổ yêu cầu |
| :-: | :---: | :--- |
| `OPT-00` | Không làm gì (Giữ nguyên hiện trạng) | Duy trì mở tài khoản thủ công tại quầy; không tốn đầu tư ban đầu nhưng tỷ lệ bỏ dở 62%. |
| `OPT-01` | Tự xây dựng (Create) | Tự phát triển toàn bộ lõi OCR/Liveness, App khách hàng và Ops Portal. |
| `OPT-02` | Kết hợp (Hybrid) | Mua dịch vụ OCR/Liveness chuẩn hóa (COTS) + tự phát triển App và Ops Portal 4 mắt. |

---

## 2. So sánh Chỉ số Tài chính (BABOK 10.20)

| Mã phương án | TCO 3 năm (USD) | Lợi ích 3 năm (USD) | ROI (%) | NPV (@10%) | IRR (%) | Payback (Hoàn vốn) |
| :-: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPT-00` | `$950,000` | `$0` | `0%` | `-$785,000` | `N/A` | `Không hoàn vốn` |
| `OPT-01` | `$780,000` | `$1,150,000` | `47.4%` | `+$172,000` | `21%` | `24 tháng` |
| `OPT-02` | `$420,000` | `$1,100,000` | `161.9%` | `+$510,000` | `68%` | `11 tháng` |

---

## 3. Ma trận Quyết định có Trọng số & Đánh giá Nhà cung cấp (BABOK 10.16 & 10.49)

| Tiêu chí đánh giá | Trọng số (%) | OPT-00 | OPT-01 | OPT-02 |
| :--- | :-: | :-: | :-: | :-: |
| Mức độ đáp ứng Nghiệp vụ & Tuân thủ | 30% | 1 | 4 | 5 |
| TCO 3 năm & Hiệu quả NPV/ROI | 25% | 1 | 3 | 5 |
| Tốc độ ra mắt & Rủi ro triển khai | 20% | 5 | 2 | 4 |
| Bảo mật, SLA & Độ ổn định nhà cung cấp | 15% | 2 | 4 | 4 |
| Khả năng bảo trì vận hành | 10% | 2 | 3 | 4 |

---

## 4. Khuyến nghị Giải pháp (BABOK 7.6)
- **Phương án khuyến nghị:** **`OPT-02` (Kết hợp)** — tối đa hóa NPV (`+$510,000`), hoàn vốn nhanh nhất (`11 tháng`) và giảm rủi ro tuân thủ.
