# Phân tích Chiến lược (BABOK® Chương 6) — Hệ thống Đặt lịch Khám Trực tuyến Phòng khám Medi

## 1. Đóng khung BACCM™ (6 Khái niệm Cốt lõi)
| Khái niệm | Định nghĩa cho Phòng khám Medi |
| :--- | :--- |
| **Change** | Chuyển đổi quy trình đặt lịch khám qua tổng đài điện thoại thủ công sang Cổng Web Bệnh nhân tự phục vụ tích hợp Clinic Portal phân quyền chặt. |
| **Need** | Tỷ lệ bệnh nhân bỏ về do nghẽn tổng đài giờ cao điểm sáng đạt `18%`; Lễ tân tốn trung bình `6 phút/cuộc gọi` nhập lịch tay gây trùng khung giờ (`4%` ca khám). |
| **Solution** | Cổng Web Bệnh nhân khóa chỗ nguyên tử `5 phút` (`TTL=300s`) kết nối Clinic Portal tách riêng vai trò Lễ tân (Check-in) và Bác sĩ (Hồ sơ bệnh án mã hóa). |
| **Stakeholder** | Ban Giám đốc Phòng khám (Sponsor), Trưởng khoa, Bác sĩ, Lễ tân, Đội IT nội bộ, Bệnh nhân ngoại trú. |
| **Value** | Giảm tỷ lệ bỏ về xuống `< 5%`, nâng đặt lịch tự phục vụ đạt `>= 60%` sau 3 tháng, giữ `0` ca double-booking. |
| **Context** | Phòng khám đa khoa 3 cơ sở tại TP.HCM, cao điểm `07:30–10:30` đạt `500 CCU`, chịu quy định bảo mật dữ liệu y tế & Nghị định 13/2023/NĐ-CP. |

## 2. Phân tích Hiện trạng & Nguyên nhân gốc (Current State & Root Cause — 5 Whys)
- **Triệu chứng:** Bệnh nhân chờ nghe máy tổng đài trung bình `11 phút` và `4%` lịch hẹn bị đặt trùng cùng bác sĩ.
- **5 Whys:** (1) Tổng đài quá tải → (2) 100% đặt lịch qua 4 line điện thoại → (3) Không có kênh đặt lịch trực tuyến → (4) Lễ tân ghi lịch bằng bảng tính Excel rời từng cơ sở → (5) Thiếu cơ sở dữ liệu tập trung có ràng buộc `UNIQUE` và khóa khung giờ nguyên tử.
- **Ma trận SWOT:**
  - **Strengths:** Đội ngũ 35 bác sĩ chuyên khoa uy tín; dữ liệu lịch sử 45.000 bệnh nhân.
  - **Weaknesses:** Quy trình đặt lịch thủ công; chưa tách quyền truy cập bệnh án giữa Lễ tân và Bác sĩ.
  - **Opportunities:** `82%` bệnh nhân sử dụng smartphone sẵn sàng đặt lịch web; giảm tải chi phí trực tổng đài.
  - **Threats:** Rủi ro lộ thông tin bệnh án (PII/PHI); chuỗi phòng khám đối thủ đã có đặt lịch online 24/7.

## 3. Trạng thái Tương lai & Đánh giá Mức độ Sẵn sàng (Future State & Enterprise Readiness)
- **Mục tiêu đo lường (`OBJ-01`):** Đặt lịch tự phục vụ đạt `>= 60%`, tỷ lệ bỏ về `< 5%`, `0` sự cố rò rỉ dữ liệu bệnh án.
- **Sẵn sàng Văn hóa & Vận hành:** 100% Lễ tân và Bác sĩ cần đào tạo thực hành `4 giờ` trước Go-Live; giữ song song tổng đài cho bệnh nhân cao tuổi trong 60 ngày đầu.

## 4. Chiến lược Chuyển đổi & Yêu cầu Chuyển đổi (`TRN-xx`)
| Mã TRN | Hạng mục Chuyển đổi | Thời hạn Tồn tại | Tiêu chí Hoàn tất |
| :-: | :--- | :--- | :--- |
| `TRN-01` | Chuẩn hóa & di trú danh mục 35 bác sĩ và lịch khám 30 ngày tới từ Excel vào CSDL mới | Trước Go-Live `T-3` ngày | `100%` bác sĩ & ca khám khớp đối soát `0` sai lệch |
| `TRN-02` | Chạy song song tổng đài truyền thống + Cổng Web và tổ chức đào tạo Lễ tân/Bác sĩ | `60 ngày` sau Go-Live | `100%` nhân sự vượt bài test thao tác RBAC check-in/bệnh án |
