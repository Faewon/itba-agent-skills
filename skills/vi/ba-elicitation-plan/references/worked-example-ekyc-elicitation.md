# Ví dụ Thực chiến: Kế hoạch Khảo sát Dự án Mở Tài khoản eKYC NFC Ngân hàng Bán lẻ

- **Tên dự án:** Nâng cấp Mở tài khoản Thanh toán Trực tuyến & Xác thực eKYC CCCD Gắn chip (Giai đoạn 1)
- **Phiên bản:** `v1.0`
- **Người lập (BA):** Senior Lead ITBA
- **Khung thời gian khảo sát:** `2026-05-04` đến `2026-05-12`

---

## 1. Mục tiêu Khảo sát & Ranh giới Phạm vi
- **Bối cảnh bài toán:** Thay thế quy trình duyệt KYC thủ công hiện tại bằng luồng tự động OCR + Đọc chip NFC CCCD + Xác thực thực thể sống (Liveness Detection) trên Mobile App, kết hợp hàng đợi hậu kiểm ngoại lệ trên Ops Portal.
- **Mục tiêu khảo sát định lượng:**
  - `EOBJ-01`: Xác nhận chỉ số tỷ lệ chuyển đổi, tỷ lệ duyệt thẳng STP (`OBJ-01`, `OBJ-02`) và mốc tuân thủ Thông tư sinh trắc học với Giám đốc Khối Ngân hàng số.
  - `EOBJ-02`: Làm rõ ngưỡng điểm tin cậy NFC/Liveness, quy tắc chặn danh sách đen AML/PEP và cơ chế kiểm soát kép Maker-Checker với Khối Tuân thủ & Vận hành KYC.
  - `EOBJ-03`: Kiểm chứng cơ chế chống trùng API tạo CIF trên Core Banking, độ trễ kết nối xác thực chip và hành vi hệ thống trong khung giờ khóa sổ EOD với Khối CNTT & ATTT.
- **Ngoài phạm vi khảo sát Giai đoạn 1:** Mở tài khoản Khách hàng Doanh nghiệp (SME/Corporate) nhiều chữ ký đồng chủ tài khoản.

---

## 2. Phân tích Tài liệu Trước Phỏng vấn & Nhật ký Khoảng trống (`GAP-xx`)

| Mã GAP | Tài liệu nguồn đã rà soát | Sự thật nền tảng đã rõ (`DOC-xx`) | Mâu thuẫn / Khoảng trống cần làm rõ (`GAP-xx`) | Vai trò cần xác nhận |
| :-: | :--- | :--- | :--- | :--- |
| `GAP-01` | SOP Mở tài khoản từ xa v3.2 (2024) | Khách hàng phải là công dân Việt Nam từ đủ `18 tuổi` trở lên, sử dụng CCCD 12 số còn hiệu lực. | Mục 4.2 trong SOP v3.2 vẫn cho phép CMND 9 số cũ, mâu thuẫn với quy định sinh trắc học mới nhất của NHNN. | Tuân thủ (`OPS-RISK`) |
| `GAP-02` | Báo cáo sự cố Vận hành Q1 (`INC-402..489`) | Sản lượng hàng đợi duyệt KYC trung bình `3.200 hồ sơ/ngày`, cam kết SLA nội bộ `15 phút`. | Thứ Hai đầu tuần chạy chiến dịch tăng vọt lên `11.500 hồ sơ/ngày` (trễ SLA 38%) và phát sinh `142` ca tạo trùng mã CIF khi khách bấm gửi lại. | Vận hành KYC & Core IT (`OPS-RISK`, `IT-CORE`) |
| `GAP-03` | Tài liệu API Core CIF v1.8 | Endpoint `POST /core/v1/cif` tạo mã khách hàng và tài khoản CASA theo cơ chế đồng bộ. | Tài liệu chưa đặc tả trường `Idempotency-Key` và chưa ghi rõ phút bắt đầu/kết thúc khóa sổ EOD (`[CẦN XÁC NHẬN]`). | Core Banking IT (`IT-CORE`) |
| `GAP-04` | Dự thảo Project Charter v0.4 | Mục tiêu tỷ lệ duyệt tự động STP kỳ vọng đạt `>= 85%`. | Chưa rõ hạn mức giao dịch ngày của tài khoản xác thực NFC khác gì tài khoản thiết bị không hỗ trợ NFC (`[CẦN XÁC NHẬN]`). | Sponsor & Quản trị Rủi ro (`EXEC`, `OPS-RISK`) |

---

## 3. Lịch Phiên Khảo sát & Kỹ thuật BABOK Áp dụng

| Mã phiên | Kỹ thuật BABOK | Thành phần tham dự & Chân dung | Thời lượng & Hình thức | Trọng tâm giải quyết & Mã GAP |
| :-: | :--- | :--- | :--- | :--- |
| `SES-01` | Phỏng vấn sâu 1-1 | Giám đốc Khối Ngân hàng Số (`EXEC`) | 45 phút (Trực tiếp) | Chốt KPI mục tiêu, hạn chót pháp lý, chính sách thiết bị không có NFC (`GAP-04`) và ranh giới MVP. |
| `SES-02` | Quan sát thực địa (Shadowing) | 2 Chuyên viên KYC Maker + 1 Checker (`OPS-RISK`) | 60 phút (Tại sàn Ops) | Quan sát thao tác đối chiếu ảnh thực tế, cách chọn mã lý do từ chối và file Excel theo dõi riêng (`GAP-02`). |
| `SES-03` | Phỏng vấn nhóm chuyên gia | Trưởng phòng AML/Tuân thủ + Trưởng bộ phận Ops KYC (`OPS-RISK`) | 60 phút (Hybrid) | Chốt dải điểm (Duyệt thẳng / Hậu kiểm / Từ chối cứng), cờ PEP/AML và điều kiện Maker-Checker (`GAP-01`, `GAP-04`). |
| `SES-04` | Phân tích giao tiếp & Phỏng vấn kỹ thuật | Trưởng nhóm Core Banking + Kiến trúc sư eKYC + ATTT (`IT-CORE`) | 60 phút (Online) | Kiểm tra chống trùng API tạo CIF, xác thực chữ ký số chip NFC, mã hóa dữ liệu PII và xử lý giờ EOD (`GAP-02`, `GAP-03`). |
| `SES-05` | Hội thảo điều phối liên phòng ban | Product Owner, Tuân thủ, Trưởng Ops KYC, Trưởng nhóm Core IT | 90 phút (Phòng họp) | Giải quyết xung đột giữa mục tiêu tăng tỷ lệ STP (`EXEC`) và ngưỡng chặn rủi ro giả mạo (`OPS-RISK`). |

---

## 4. Ngân hàng Câu hỏi Phỏng vấn Phân tầng theo Vai trò (`Q-xx`)

| Mã câu hỏi | Vai trò / Chân dung nhận câu hỏi | Mã GAP | Câu hỏi Chính (Mở / Tình huống Thực tế) | Câu hỏi Đào sâu (Follow-up Probe) |
| :-: | :--- | :-: | :--- | :--- |
| `Q-01` | Sponsor / Lãnh đạo (`EXEC`) | `GAP-04` | Phễu rơi rụng khách hàng từ bước chụp giấy tờ đến giao dịch nạp tiền đầu tiên hiện đang được đo lường như thế nào, và con số mục tiêu nào sau 90 ngày golive được xem là thành công? | Nhóm khách hàng nào đang rời bỏ luồng cao nhất hiện nay (thiết bị thiếu NFC hay thời gian chờ duyệt thủ công)? |
| `Q-02` | Sponsor / Lãnh đạo (`EXEC`) | `GAP-04` | Khi điện thoại khách hàng không có đầu đọc NFC hoặc đọc chip thất bại sau 3 lần thử, định hướng kinh doanh sẽ phân luồng ra quầy hay mở tài khoản hạn mức giới hạn ra sao? | Nếu Khối Tuân thủ khống chế hạn mức chuyển khoản ngày đối với luồng chưa quét NFC, mức trần nào vẫn đảm bảo tính hấp dẫn thương mại? |
| `Q-03` | Sponsor / Lãnh đạo (`EXEC`) | — | Trong trường hợp tiến độ tích hợp buộc phải lùi 20% yêu cầu sang Giai đoạn 2 để kịp mốc Thông tư, những năng lực nào là bất khả xâm phạm trong Ngày Golive đầu tiên? | Ai là người giữ quyền quyết định cuối cùng khi mục tiêu tăng trưởng tỷ lệ chuyển đổi xung đột với ngưỡng chặn của Khối Rủi ro? |
| `Q-04` | Tuân thủ & Rủi ro (`OPS-RISK`) | `GAP-01` | Theo quy định sinh trắc học hiện hành, những loại giấy tờ tùy thân nào được phép mở tài khoản trực tuyến và hệ thống phải xử lý thế nào với thẻ CCCD sắp hết hạn? | Trước ngày hết hạn ghi trên thẻ bao nhiêu ngày thì hệ thống phải chặn mở mới hoặc yêu cầu cập nhật lại định danh? |
| `Q-05` | Trưởng bộ phận Ops KYC (`OPS-RISK`) | `GAP-02` | Nhờ anh/chị mô tả từng bước thẩm định viên thực hiện khi dữ liệu OCR lệch với dữ liệu đọc từ chip NFC hoặc điểm Liveness rơi vào vùng nghi vấn? | Những trường thông tin nào nhân viên Maker được phép hiệu chỉnh tay và trường hợp sai lệch nào bắt buộc phải từ chối cứng ngay lập tức? |
| `Q-06` | Tuân thủ & Rủi ro (`OPS-RISK`) | `GAP-04` | Trong những điều kiện rủi ro cụ thể nào (trùng danh sách PEP/cấm vận mờ, điểm khớp khuôn mặt sát ngưỡng, nghề nghiệp rủi ro cao) hồ sơ bắt buộc phải qua 2 cấp Maker-Checker? | Những bằng chứng kiểm toán nào (log thời gian, mã lý do, ảnh che thông tin nhạy cảm) bắt buộc phải lưu trữ phục vụ thanh tra và thời hạn lưu là bao nhiêu năm? |
| `Q-07` | Trưởng bộ phận Ops KYC (`OPS-RISK`) | `GAP-02` | Vào các ngày đầu tuần sản lượng vọt lên hơn 11.000 hồ sơ, đội vận hành đang phân loại ưu tiên hàng đợi theo tiêu chí nào và thông báo gì được gửi cho khách khi quá SLA 15 phút? | Vì sao thẩm định viên hiện vẫn phải ghi chép thêm trên file Excel ngoài hệ thống và màn hình tra cứu đang thiếu bộ lọc nào? |
| `Q-08` | CNTT Core Banking (`IT-CORE`) | `GAP-02`, `GAP-03` | Nguyên nhân kỹ thuật gốc rễ của 142 ca tạo trùng mã CIF trong Quý 1 là gì, và API `/core/v1/cif` hiện kiểm tra trùng theo số CCCD hay khóa giao dịch như thế nào? | Nếu Core Banking chưa hỗ trợ sẵn `Idempotency-Key`, tầng tích hợp trung gian cần khóa phân tán (distributed lock) theo khóa nào để chặn tuyệt đối request lặp? |
| `Q-09` | CNTT Core Banking (`IT-CORE`) | `GAP-03` | Khung giờ chạy batch khóa sổ EOD của Core Banking kéo dài chính xác từ mấy giờ đến mấy giờ (kể cả ngày cuối tháng/cuối năm), và các hồ sơ eKYC đạt chuẩn trong giờ đó sẽ xử lý thế nào? | Hệ thống có thể ghi nhận hồ sơ thành công tạm thời và đẩy lệnh mở tài khoản CASA bất đồng bộ ngay sau khi EOD kết thúc theo cơ chế nào? |
| `Q-10` | An toàn Thông tin & Kiến trúc eKYC (`IT-CORE`) | — | Video sinh trắc học gốc, chữ ký số SOD của chip NFC và ảnh mặt trước/sau CCCD đang được mã hóa lưu trữ, phân quyền che mờ (masking) trên Ops Portal theo tiêu chuẩn nào? | Những cơ chế giới hạn tần suất (rate limit) và chống phát lại (anti-replay) nào đang bảo vệ API tải ảnh sinh trắc khỏi công cụ giả lập camera? |

---

## 5. Checklist Chuẩn bị Trước Phiên Khảo sát
- [x] Gửi tóm tắt Pre-Read (`GAP-01..04`) và danh sách câu hỏi trọng tâm trước tối thiểu `24 giờ làm việc`.
- [x] Xin phép quản lý sàn Vận hành KYC về quy tắc bảo mật dữ liệu cá nhân (PII) khi quan sát thực địa phiên `SES-02`.
- [x] Chuẩn bị bảng Parking Lot cho phiên `SES-05` để ghi nhận các đề xuất Giai đoạn 2 mà không làm trệch tiến độ chốt Giai đoạn 1.
- [x] Cam kết gửi Biên bản họp MoM trong vòng `24 giờ làm việc` sau mỗi phiên (chuyển giao sang skill `ba-meeting-minutes`).
