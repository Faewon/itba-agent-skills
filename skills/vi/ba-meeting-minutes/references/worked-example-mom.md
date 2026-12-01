# Ví dụ mẫu chuẩn: Chuyển Ghi chú thô → Biên bản Họp & Email Xác nhận

## 1. Input (Ghi chú thô của BA)
```text
Họp khảo sát – Phòng khám Medi – 15/11, 9h–10h
Có: chị Lan (QL phòng khám), anh Tú (IT), Hùng (BA)
- Hiện đặt lịch qua điện thoại, giờ cao điểm gọi không được, bệnh nhân bỏ về
- Muốn BN tự chọn bác sĩ + khung giờ
- Nhắc lịch qua SMS trước 1 ngày? -> anh Tú check chi phí SMS, hạn 20/11
- Thanh toán trước: chị Lan chưa quyết
- Chốt: giai đoạn 1 làm web, app sau
- Hùng gửi BRD nháp trước 25/11
```

## 2. Output chuẩn (Biên bản họp — Không tự bịa thông tin)

### BIÊN BẢN HỌP KHẢO SÁT NGHIỆP VỤ (MOM)
- **Dự án:** Hệ thống Đặt lịch khám trực tuyến – Phòng khám Medi
- **Chủ đề:** Khảo sát yêu cầu ban đầu (Phase 1)
- **Thời gian:** 15/11, 09:00 – 10:00
- **Hình thức / Địa điểm:** `[CẦN XÁC NHẬN]`
- **Người ghi biên bản:** Hùng (BA)

#### 1. Thành phần tham dự
| STT | Họ tên | Vai trò / Đơn vị |
| :-: | :--- | :--- |
| 1 | Chị Lan | Quản lý phòng khám |
| 2 | Anh Tú | Bộ phận IT |
| 3 | Hùng | Business Analyst (BA) |

#### 2. Nội dung trao đổi chính
- **Hiện trạng & Khó khăn (As-Is):** Hiện tại bệnh nhân đặt lịch qua điện thoại; vào giờ cao điểm đường dây bận không gọi được dẫn đến mất bệnh nhân.
- **Yêu cầu & Kỳ vọng (To-Be):**
  - Cho phép bệnh nhân tự chọn bác sĩ và khung giờ khám trực tuyến.
  - Đề xuất gửi tin nhắn SMS nhắc lịch trước 01 ngày *(đang chờ kiểm tra chi phí)*.

#### 3. Các quyết định đã chốt (Decisions)
| Mã | Nội dung đã thống nhất | Người phê duyệt |
| :-: | :--- | :--- |
| `DEC-01` | Giai đoạn 1 triển khai trên nền tảng **Web**; ứng dụng di động (**App**) để giai đoạn sau. | Chị Lan (`[CẦN XÁC NHẬN]` thêm nếu cần Ban GĐ duyệt) |

#### 4. Đầu việc tiếp theo (Action Items)
| STT | Nội dung công việc | Người phụ trách | Thời hạn |
| :-: | :--- | :--- | :---: |
| 1 | Kiểm tra chi phí dịch vụ gửi tin nhắn SMS nhắc lịch | Anh Tú (IT) | 20/11 |
| 2 | Gửi bản dự thảo BRD nháp cho buổi rà soát tiếp theo | Hùng (BA) | 25/11 |

#### 5. Câu hỏi mở & Điểm cần xác nhận (Open Questions)
| Mã | Nội dung chưa chốt / Thiếu thông tin | Bên cần phản hồi |
| :-: | :--- | :--- |
| `OQ-01` | `[CẦN XÁC NHẬN]` Giai đoạn 1 có yêu cầu bệnh nhân **thanh toán trước** khi đặt lịch hay không? | Chị Lan |
| `OQ-02` | `[CẦN XÁC NHẬN]` Sau khi có báo giá SMS từ anh Tú, phòng khám có chốt đưa tính năng nhắc lịch SMS vào Phase 1 không? | Chị Lan, Anh Tú |
| `OQ-03` | `[CẦN XÁC NHẬN]` Chính sách hủy/đổi lịch khám và giới hạn số lượt đặt mỗi khung giờ là bao nhiêu? | Chị Lan |

#### 6. Email xác nhận gửi khách hàng (Confirmation Email)
- **Tiêu đề:** `[Phòng khám Medi] Xác nhận biên bản họp khảo sát ngày 15/11 – Đặt lịch khám Phase 1`
- **Nội dung:**
  > Kính gửi Chị Lan và Anh Tú,
  >
  > Cảm ơn Anh/Chị đã dành thời gian tham gia buổi họp khảo sát hôm nay. Hùng (BA) xin gửi tóm tắt các nội dung đã thống nhất và đầu việc tiếp theo:
  > - **Quyết định đã chốt (`DEC-01`):** Phase 1 triển khai trên nền tảng Web; ứng dụng di động (App) dời sang giai đoạn sau.
  > - **Action Items:** Anh Tú kiểm tra báo giá SMS Gateway trước **20/11**; Hùng (BA) gửi bản dự thảo BRD trước **25/11**.
  > - **Điểm cần xác nhận (`OQ-01`..`OQ-03`):** Chính sách thanh toán trước khi đặt lịch, quyết định đưa SMS vào Phase 1 và quy định hủy/đổi lịch.
  >
  > Anh/Chị vui lòng phản hồi điều chỉnh (nếu có) trong vòng **24–48 giờ làm việc**; nếu không có ý kiến khác, team dự án xin phép ghi nhận biên bản trên làm căn cứ đặc tả BRD.
  >
  > Trân trọng,
  > Hùng (Business Analyst)
