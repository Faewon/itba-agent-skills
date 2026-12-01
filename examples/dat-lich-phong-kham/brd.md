# Tài liệu Yêu cầu Nghiệp vụ (BRD) — Hệ thống Đặt lịch Khám Trực tuyến Phòng khám Medi

- **Phiên bản:** `v1.0 (Sign-Off)`
- **Miền nghiệp vụ:** Y tế — Đặt lịch khám & Hồ sơ Bệnh án (`DOM-05`)

## 1. Mục tiêu Kinh doanh
- `OBJ-01`: Giảm tỷ lệ bệnh nhân bỏ về do nghẽn tổng đài giờ cao điểm xuống `< 5%` và nâng tỷ lệ đặt lịch tự phục vụ trực tuyến đạt `>= 60%` sau 3 tháng triển khai.

## 2. Phạm vi Hệ thống (Tách Kênh Vận hành)
- **Cổng Web Bệnh nhân (Giai đoạn 1):** Tra cứu bác sĩ theo chuyên khoa, giữ chỗ tạm thời 5 phút, xác nhận lịch hẹn, hủy/đổi lịch và nhận SMS nhắc lịch.
- **Cổng Nội bộ Lễ tân & Bác sĩ (Clinic Portal):** Cấu hình khung giờ khám, tiếp nhận check-in tại quầy (Lễ tân) và ghi nhận hồ sơ bệnh án lâm sàng riêng biệt (chỉ Bác sĩ).
- **Ngoài phạm vi Giai đoạn 1 (Out-of-Scope):** Ứng dụng Mobile iOS/Android và thanh toán trực tuyến qua thẻ quốc tế.

## 3. Luật Nghiệp vụ (`BR-xx`)
| Mã BR | Tên Luật | Quy định Bắt buộc |
| :-: | :--- | :--- |
| `BR-01` | Khóa Khung giờ Chống Đặt trùng | Khi bệnh nhân chọn 1 khung giờ (`schedule_slot`), hệ thống khóa nguyên tử `5 phút` (`TTL = 300s`) chống đặt trùng đồng thời (TOCTOU). |
| `BR-02` | Giới hạn Thời gian Hủy / Đổi lịch | Bệnh nhân chỉ được tự hủy hoặc đổi lịch miễn phí trước giờ khám tối thiểu `2 giờ` (`>= 120 phút`). |
| `BR-03` | Phân tách Quyền Hồ sơ Bệnh án | Vai trò `Lễ tân` chỉ được xem lịch hẹn & thực hiện check-in; nghiêm cấm truy cập trường `chẩn đoán / đơn thuốc` (`medical_record`) của `Bác sĩ`. |

## 4. Yêu cầu Chức năng (`FR-xx` — MoSCoW)
| Mã FR | Phân hệ | Mô tả Chức năng | Ưu tiên | Luật liên kết |
| :-: | :---: | :--- | :---: | :---: |
| `FR-01` | Web Bệnh nhân | Tìm bác sĩ, giữ chỗ khung giờ 5 phút và đặt lịch khám | Must | `BR-01` |
| `FR-02` | Web Bệnh nhân | Hủy hoặc đổi lịch hẹn trực tuyến trước giờ khám | Should | `BR-02` |
| `FR-03` | Clinic Portal | Lễ tân check-in bệnh nhân & Bác sĩ cập nhật hồ sơ khám phân quyền chặt | Must | `BR-03` |

## 5. Yêu cầu Phi chức năng Lượng hóa (`NFR-xx`)
- `NFR-01`: Thời gian tải lịch trống bác sĩ p95 `< 1.0s` tại `500 CCU` giờ cao điểm sáng.
- `NFR-02`: Tỷ lệ khả dụng hàng tháng `>= 99.9%`; bảo trì định kỳ ngoài khung `07:00–20:00`.
- `NFR-03`: Chống đặt trùng khung giờ bằng ràng buộc `UNIQUE` + khóa phân tán `5 phút` (`0` ca double-booking dưới `50` request song song).
- `NFR-04`: Mã hóa `TLS 1.3` trên đường truyền và `AES-256` với SĐT/hồ sơ bệnh án; lưu `AuditLog` mọi thao tác xem/sửa bệnh án.
