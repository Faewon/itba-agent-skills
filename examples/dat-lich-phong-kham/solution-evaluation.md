# Đánh giá Giải pháp Sau Go-Live (BABOK® Chương 8) — Đặt lịch Khám Phòng khám Medi

## 1. Thẻ điểm Cân bằng 4 Chiều (Balanced Scorecard — Đánh giá T+90 ngày)
| Mã KPI | Chiều BSC | Chỉ số Đo lường | Mục tiêu (Target) | Thực tế (Actual) | Chênh lệch (Variance) | Trạng thái |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: |
| `KPI-01` | Financial | Chi phí vận hành tổng đài đặt lịch/tháng | `<= 35M VND` | `31M VND` | `-4M VND` | ĐẠT |
| `KPI-02` | Customer | Tỷ lệ đặt lịch tự phục vụ trực tuyến | `>= 60%` | `64.5%` | `+4.5%` | ĐẠT |
| `KPI-03` | Internal Process | Số ca đặt trùng khung giờ (double-booking) | `0 ca` | `0 ca` | `0` | ĐẠT |
| `KPI-04` | Learning & Growth | Tỷ lệ bác sĩ hoàn tất nhập bệnh án số trong ngày | `>= 95%` | `86.0%` | `-9.0%` | CẦN CẢI THIỆN |

## 2. Đánh giá Hạn chế Giải pháp (`SLIM-xx` — BABOK 8.3)
| Mã SLIM | Mô tả Hạn chế Giải pháp | Tác động Đo lường | Nguyên nhân gốc |
| :-: | :--- | :--- | :--- |
| `SLIM-01` | Màn hình nhập bệnh án của Bác sĩ chưa có mẫu chẩn đoán nhanh (template theo chuyên khoa), phải gõ tay `14` trường mỗi lượt | Kéo dài thời gian nhập hồ sơ thêm `3.2 phút/ca`, khiến `KPI-04` chỉ đạt `86%` | Thiếu tính năng Quick-Template trong Phase 1 MVP |

## 3. Đánh giá Hạn chế Doanh nghiệp (`ELIM-xx` — BABOK 8.4)
| Mã ELIM | Mô tả Hạn chế Doanh nghiệp | Tác động Đo lường | Rào cản Tổ chức |
| :-: | :--- | :--- | :--- |
| `ELIM-01` | 6 bác sĩ lớn tuổi tại cơ sở 2 vẫn có thói quen ghi phiếu giấy rồi nhờ điều dưỡng nhập cuối tuần | Gây trễ đồng bộ hồ sơ bệnh án `24–48 giờ` ở `14%` ca khám | Chưa gắn KPI nhập bệnh án trong ngày vào quy chế thưởng quý & thiếu trợ lý nhập liệu giai đoạn đầu |

## 4. Khuyến nghị Hành động Tăng Giá trị (BABOK 8.5 — Kỷ luật Chi phí Chìm / Sunk Cost)
- **Nguyên tắc Chi phí Chìm (Sunk Cost Discipline):** Không giữ lại quy trình ghi phiếu giấy chỉ vì đã in sẵn biểu mẫu cũ; mọi quyết định tối ưu chỉ tính trên chi phí tăng thêm và giá trị tương lai.
- **Hành động 1 (Giải quyết `SLIM-01`):** Lập `CR-01` bổ sung 20 mẫu chẩn đoán nhanh theo chuyên khoa (`40 giờ dev`, dự kiến giảm thời gian nhập xuống `< 1 phút/ca`).
- **Hành động 2 (Giải quyết `ELIM-01`):** Tổ chức kèm 1-1 cho 6 bác sĩ cơ sở 2 và ban hành quy định chốt bệnh án số trong ngày từ tháng thứ 4.
