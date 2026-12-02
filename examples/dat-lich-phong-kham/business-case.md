# Business Case & Phân tích Phương án (BABOK® 7.5–7.6) — Đặt lịch Khám Phòng khám Medi

## 1. So sánh Phương án Thiết kế (Design Options)
| Mã PA | Phương án | Mô tả | Chi phí 3 năm (TCO) | Rủi ro chính |
| :-: | :--- | :--- | :-: | :--- |
| `OPT-01` | **Tự xây dựng (Custom Build Web + Clinic Portal)** | Phát triển Web Bệnh nhân + Clinic Portal nội bộ, kiểm soát 100% phân quyền bệnh án & tích hợp SMS nội địa | `1.450.000.000 VND` | Cần 12 tuần phát triển & đội bảo trì nội bộ |
| `OPT-02` | **Thuê nền tảng SaaS Y tế (Buy & Configure)** | Thuê phần mềm đặt lịch SaaS theo số bác sĩ/tháng | `1.820.000.000 VND` | Khó tùy biến khóa chỗ 5 phút & lưu dữ liệu bệnh án trên cloud ngoài |
| `OPT-03` | **Giữ nguyên hiện trạng + Tăng nhân sự tổng đài** | Tuyển thêm 4 tổng đài viên trực giờ cao điểm | `2.100.000.000 VND` | Không giải quyết lỗi đặt trùng Excel & không phục vụ 24/7 |

## 2. Phân tích Tài chính 3 năm (Financial Analysis — `OPT-01` Đề xuất)
- **Tỷ lệ chiết khấu (Discount Rate):** `10%` / năm.
- **Vốn đầu tư ban đầu (Year 0):** `850.000.000 VND`; Chi phí vận hành hàng năm (Year 1–3): `200.000.000 VND/năm` → **TCO 3 năm:** `1.450.000.000 VND`.
- **Lợi ích định lượng hàng năm (giảm bỏ về + tiết kiệm nhân sự trực tổng đài):** `780.000.000 VND/năm` (Dòng tiền ròng: `+580.000.000 VND/năm`).
- **NPV (10%, 3 năm):** `+592.374.000 VND` (`> 0`).
- **IRR:** `46.5%`.
- **ROI (3 năm):** `61.4%`.
- **Thời gian hoàn vốn (Payback Period):** `1.47 năm` (`~17.6 tháng`).

## 3. Bảng Chấm điểm Phương án & Đánh giá Nhà cung cấp (Weighted Scorecard)
| Tiêu chí | Trọng số (%) | `OPT-01` (Điểm 1–5) | `OPT-02` (Điểm 1–5) | `OPT-03` (Điểm 1–5) |
| :--- | :-: | :-: | :-: | :-: |
| Tuân thủ bảo mật bệnh án & Phân quyền RBAC | 35% | 5 | 3 | 1 |
| Hiệu quả tài chính (NPV / TCO 3 năm) | 30% | 5 | 3 | 1 |
| Khả năng chống đặt trùng khung giờ 5 phút | 20% | 5 | 4 | 1 |
| Tốc độ triển khai (Time-to-Market) | 15% | 3 | 5 | 4 |
| **Tổng điểm Trọng số** | **100%** | **4.70** | **3.50** | **1.45** |

## 4. Khuyến nghị Phê duyệt
- **Phương án được chọn:** `OPT-01` (Custom Build Web + Clinic Portal) đạt điểm cao nhất (`4.70/5.00`), NPV dương `+592.37M VND`, hoàn vốn sau `17.6 tháng` và đảm bảo tuân thủ tuyệt đối bảo mật hồ sơ y tế.
