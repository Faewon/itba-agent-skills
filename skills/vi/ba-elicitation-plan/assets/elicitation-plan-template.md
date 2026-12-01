# KẾ HOẠCH KHẢO SÁT YÊU CẦU & BỘ CÂU HỎI PHỎNG VẤN THEO VAI TRÒ

- **Tên dự án:** `<Tên dự án / Sáng kiến>`
- **Phiên bản:** `v1.0 (Bản nháp)`
- **Người lập (BA):** `<Họ tên BA>`
- **Thời gian khảo sát dự kiến:** `<YYYY-MM-DD đến YYYY-MM-DD>`

---

## 1. Mục tiêu Khảo sát & Ranh giới Phạm vi
- **Bối cảnh / Lý do khởi tạo:** `<Mô tả nỗi đau hiện trạng, yêu cầu pháp lý hoặc mục tiêu kinh doanh>`
- **Mục tiêu khảo sát cụ thể:**
  - `EOBJ-01`: Làm rõ chỉ số KPI mục tiêu (`OBJ-xx`), ngân sách/tiến độ và ranh giới MVP Ngày 1 (`[CẦN XÁC NHẬN]`).
  - `EOBJ-02`: Khai thác đầy đủ luồng ngoại lệ vận hành, nguyên tắc kiểm soát kép Maker-Checker, cam kết SLA và luật tuân thủ (`BR-xx`).
  - `EOBJ-03`: Xác minh khả năng tích hợp API hệ thống lõi, chất lượng dữ liệu lịch sử, giờ khóa sổ EOD và tiêu chuẩn bảo mật.
- **Ngoài phạm vi khảo sát đợt này:** `<Các phân hệ, kênh giao dịch hoặc tệp khách hàng chưa khảo sát trong giai đoạn này>`

---

## 2. Phân tích Tài liệu Trước Phỏng vấn & Nhật ký Khoảng trống (`GAP-xx`)
*Hoàn thành bước này trước khi đặt lịch họp để tập trung hỏi xoáy vào điểm mâu thuẫn thay vì hỏi lại thông tin đã có.*

| Mã GAP | Tài liệu nguồn đã đọc | Sự thật nền tảng đã xác thực (`DOC-xx`) | Khoảng trống / Mâu thuẫn chưa rõ (`GAP-xx`) | Nhóm vai trò cần hỏi |
| :-: | :--- | :--- | :--- | :--- |
| `GAP-01` | `<SOP / Quy chế hiện hành>` | `<Quy định đã ghi rõ trong tài liệu>` | `<Điểm mâu thuẫn, quy định lỗi thời hoặc ngưỡng [CẦN XÁC NHẬN]>` | `OPS-RISK` |
| `GAP-02` | `<Đặc tả API / Log sự cố>` | `<Thông số kỹ thuật hoặc sản lượng hiện tại>` | `<Thiếu cơ chế xử lý lỗi, chống trùng hoặc giờ EOD [CẦN XÁC NHẬN]>` | `IT-CORE` |

---

## 3. Lịch Phiên Khảo sát & Kỹ thuật Áp dụng

| Mã phiên | Kỹ thuật BABOK | Vai trò Stakeholder & Chân dung | Thời lượng & Hình thức | Mục tiêu phiên & Mã GAP liên quan |
| :-: | :--- | :--- | :--- | :--- |
| `SES-01` | Phỏng vấn sâu 1-1 | `<Sponsor / Product Owner>` (`EXEC`) | `45 phút` | Chốt KPI `OBJ-xx`, mốc thời gian cứng và thứ tự ưu tiên MVP. |
| `SES-02` | Quan sát thực địa + Phỏng vấn | `<Trưởng bộ phận Vận hành / Tuân thủ>` (`OPS-RISK`) | `60 phút` | Bóc tách ngoại lệ As-Is, quy tắc Maker-Checker và giải quyết `GAP-01`. |
| `SES-03` | Phân tích giao tiếp & Phỏng vấn IT | `<Trưởng nhóm Core IT / Kiến trúc / ATTT>` (`IT-CORE`) | `60 phút` | Kiểm chứng API hệ thống cũ, schema DB, giờ chạy batch và `GAP-02`. |
| `SES-04` | Hội thảo điều phối (Workshop) | `<Nhóm liên phòng ban có thẩm quyền chốt>` (`ALL`) | `90 phút` | Xử lý xung đột quy tắc liên khối và khóa phương án To-Be. |

---

## 4. Ngân hàng Câu hỏi Phỏng vấn Phân tầng theo Vai trò (`Q-xx`)
*Rào chắn: Sử dụng câu hỏi mở và câu hỏi tình huống (`Như thế nào`, `Chuyện gì xảy ra khi`, `Nhờ anh/chị mô tả`, `Trong điều kiện nào`). Giữ tỷ lệ câu hỏi đóng Có/Không ở mức `0%` (ngưỡng trần tối đa `<= 40%`).*

| Mã câu hỏi | Vai trò / Chân dung nhận câu hỏi | Mã GAP | Câu hỏi Chính (Mở / Đào sâu Tình huống) | Câu hỏi Đào sâu (Follow-up Probe) |
| :-: | :--- | :-: | :--- | :--- |
| `Q-01` | Sponsor / Lãnh đạo (`EXEC`) | — | Những chỉ số KPI định lượng nào sẽ xác định sự thành công của dự án sau 90 ngày golive, và số liệu nền hiện tại đang được theo dõi như thế nào? | Nếu gặp rủi ro tiến độ tích hợp, nhóm tính năng nào có thể lùi sang Giai đoạn 2 mà vẫn bảo toàn mục tiêu cốt lõi? |
| `Q-02` | Vận hành / Tuân thủ (`OPS-RISK`) | `GAP-01` | Nhờ anh/chị mô tả chi tiết quy trình xử lý khi hồ sơ gặp lỗi xác thực tự động, và trong những điều kiện nào bắt buộc phải duyệt kép Maker-Checker? | Ở khâu nào nhân viên hiện vẫn phải dùng file Excel hoặc nhóm chat ngoài luồng để theo dõi các ca bị kẹt? |
| `Q-03` | CNTT / Hệ thống Core (`IT-CORE`) | `GAP-02` | Hệ thống đầu nguồn và Core xử lý như thế nào khi xảy ra gửi lặp lúc cao điểm hoặc trong giờ khóa sổ EOD, và cơ chế nào đang ngăn tạo bản ghi trùng/mồ côi? | Những trường dữ liệu lịch sử nào đang bị rỗng (NULL) hoặc chưa chuẩn hóa định dạng có nguy cơ gây lỗi tích hợp? |

---

## 5. Checklist Sẵn sàng Trước Phiên Họp
- [ ] Gửi tài liệu tóm tắt Pre-Read và danh sách câu hỏi trước tối thiểu `24 giờ làm việc`.
- [ ] Xác nhận quyền truy cập sàn vận hành và quy định che dữ liệu nhạy cảm (nếu thực hiện quan sát thực địa).
- [ ] Chuẩn bị sơ đồ luồng nháp (strawman) để neo thảo luận trong buổi Workshop (`SES-04`).
- [ ] Sẵn sàng mẫu Biên bản họp (`ba-meeting-minutes`) để gửi xác nhận trong vòng `24–48 giờ` sau phiên họp.
