# Kỹ thuật Khảo sát BABOK v3, Trình tự Phiên họp & Quy tắc Thiết kế Câu hỏi

## 1. Ma trận Lựa chọn Kỹ thuật Khảo sát (Chuẩn BABOK v3)

Chọn sai kỹ thuật khảo sát làm tiêu hao thời gian của các cấp lãnh đạo và khiến đặc tả hời hợt, thiếu chiều sâu ngoại lệ. Hãy đối chiếu theo **nguồn thông tin**, **cấp bậc Stakeholder** và **mức độ xung đột liên phòng ban**:

| Kỹ thuật BABOK | Khi nào nên áp dụng | Khi nào KHÔNG phù hợp / Rủi ro | Chuẩn bị bắt buộc của BA |
| :--- | :--- | :--- | :--- |
| **Document Analysis (Phân tích tài liệu)** | Đã có SOP vận hành, thông tư pháp lý, tài liệu hệ thống cũ, bảng DB hoặc log ticket lỗi sản xuất. | Tài liệu quá cũ >5 năm không cập nhật (chỉ dùng làm giả thuyết đối chiếu, không tin tuyệt đối). | Lập danh sách `DOC-xx` (đã rõ) và `GAP-xx` (mâu thuẫn/chưa rõ) *trước khi* đặt lịch họp. |
| **Structured 1-on-1 Interview (Phỏng vấn sâu 1-1)** | Khai thác KPI nhạy cảm với Sponsor, đào sâu luật phòng chống gian lận/tuân thủ hoặc điểm nghẽn nhạy cảm. | Giải quyết tranh chấp bàn giao giữa nhiều phòng ban (dễ rơi vào vòng lặp đổ lỗi qua lại). | Gửi trước 24h bộ 8–12 câu hỏi mở `Q-xx` thiết kế riêng cho đúng vai trò (45–60 phút). |
| **Facilitated Workshop (Hội thảo điều phối)** | Chốt phương án thống nhất giữa Sản phẩm, Vận hành, Rủi ro, Tuân thủ và CNTT thành quyết định `DEC-xx`. | Họp khám phá lan man >12 người, không có sơ đồ luồng nháp (strawman) trên màn hình. | Chuẩn bị sơ đồ nháp, phân bổ timebox từng mục, bảng Parking Lot và xác định người chốt cuối. |
| **Process Observation (Quan sát thực địa)** | Nhân viên vận hành/giao dịch viên xử lý số lượng lớn hồ sơ với nhiều thao tác quen tay hoặc file Excel phụ. | Nghiệp vụ định kỳ hàng năm/hiếm gặp không diễn ra trong tuần khảo sát. | Phiếu quan sát ghi nhận số lần chuyển màn hình, thao tác copy-paste và cách xử lý lỗi thủ công. |
| **Interface Analysis (Phân tích giao tiếp)** | Tích hợp Core Banking, Cổng thanh toán, CSDL Dân cư/NFC, CRM hoặc Data Warehouse. | Giai đoạn mới lên ý tưởng kinh doanh chưa xác định ranh giới nghiệp vụ. | Lập danh mục hệ thống đầu-cuối, cơ chế đồng bộ/bất đồng bộ, giờ cut-off và mã lỗi trả về. |
| **Survey / Questionnaire (Khảo sát bảng hỏi)** | Đo lường tần suất gặp lỗi trên diện rộng (>50 giao dịch viên chi nhánh hoặc nhân viên CSKH). | Khai thác điều kiện rẽ nhánh phức tạp của luật nghiệp vụ (`BR-xx`). | Câu hỏi thang đo định lượng kết hợp 1–2 câu tự luận ngắn xin ví dụ tình huống lỗi thực tế. |

---

## 2. Trình tự Các Vòng Khảo sát Hội tụ (4+1 Waves)

Luôn sắp xếp các phiên khảo sát theo trình tự hội tụ thay vì đặt lịch ngẫu nhiên:

1. **Vòng 0 — Đọc tài liệu độc lập (`Document Analysis` + `Interface Inventory`):** Tự bóc tách `DOC-xx` và `GAP-xx` mà chưa cần họp với ai.
2. **Vòng 1 — Khóa khung chiến lược (`Phỏng vấn 1-1 Sponsor / EXEC`):** Chốt mục tiêu định lượng (`OBJ-xx`), hạn chót pháp lý, ngân sách và danh mục ngoài phạm vi (Out-of-Scope).
3. **Vòng 2 — Đào sâu thực tế & kiểm soát rủi ro (`Quan sát thực địa` + `Phỏng vấn OPS-RISK`):** Thu thập luồng ngoại lệ thật, nguyên tắc Maker-Checker, kịch bản gian lận, SLA và sản lượng giờ cao điểm.
4. **Vòng 3 — Thẩm định khả thi kỹ thuật (`Phỏng vấn IT-CORE`):** Kiểm chứng API hệ thống lõi, khung giờ chạy batch EOD, nợ kỹ thuật dữ liệu cũ và yêu cầu bảo mật.
5. **Vòng 4 — Hội thảo chốt xung đột (`Facilitated Workshop`):** Đưa các bên ngồi chung *chỉ để* giải quyết các mâu thuẫn `GAP-xx` đã định danh rõ ràng.

---

## 3. Kiến trúc Câu hỏi Phân tầng theo Chân dung Stakeholder

### A. Sponsor / Ban Giám đốc Khối (`EXEC`)
- **Trọng tâm:** Giá trị kinh doanh, chi phí chậm tiến độ, rủi ro chế tài pháp lý, chỉ số KPI mục tiêu, ranh giới MVP Ngày 1.
- **Tránh hỏi:** Biểu thức chính quy kiểm tra trường dữ liệu, mã lỗi HTTP hay tên bảng CSDL.
- **Mẫu câu hỏi chuẩn:**
  - *"Chỉ số định lượng nào (`OBJ-xx`) sẽ chứng minh dự án thành công sau 90 ngày golive, và hiện tại chỉ số gốc đang được đo như thế nào?"*
  - *"Nếu ràng buộc tích hợp Core Banking buộc phải cắt giảm phạm vi để kịp mốc Thông tư, nhóm tính năng nào bắt buộc phải lên Ngày 1 và nhóm nào có thể lùi sang Giai đoạn 2?"*

### B. Vận hành / Quản trị Rủi ro / Tuân thủ (`OPS-RISK`)
- **Trọng tâm:** Kiểm soát kép Maker-Checker, nhật ký kiểm toán (audit trail), hàng đợi hậu kiểm, thẩm quyền ghi đè (override), vi phạm SLA, hành vi gian lận.
- **Tránh hỏi:** Giả định rằng 100% hồ sơ đều đi theo luồng chuẩn (Happy Path).
- **Mẫu câu hỏi chuẩn:**
  - *"Nhờ anh/chị mô tả chi tiết ca ngoại lệ phức tạp nhất tuần qua đội mình phải xử lý: dấu hiệu nào kích hoạt và quy trình xác minh trước khi duyệt diễn ra ra sao?"*
  - *"Ở ngưỡng điểm rủi ro hoặc điều kiện cụ thể nào thì hồ sơ bắt buộc phải qua 2 cấp Maker-Checker thay vì duyệt tự động (STP)?"*
  - *"Hiện tại ở bước nào nhân viên đang phải xuất dữ liệu ra Excel hoặc nhắn tin qua nhóm chat riêng vì hệ thống chưa hỗ trợ?"*

### C. CNTT / Core Banking / An toàn Thông tin (`IT-CORE`)
- **Trọng tâm:** Hệ thống nguồn (System of Record), API đồng bộ vs. hàng đợi bất đồng bộ, chống trùng (`Idempotency`), giờ khóa sổ EOD, chất lượng dữ liệu lịch sử, mã hóa PII.
- **Tránh hỏi:** Yêu cầu đội IT tự quyết định hạn mức nghiệp vụ hay quy định tuân thủ thay cho khối Rủi ro.
- **Mẫu câu hỏi chuẩn:**
  - *"Trong khung giờ Core Banking chạy khóa sổ cuối ngày (EOD), các yêu cầu mở tài khoản từ kênh App sẽ được xếp hàng đợi hay trả mã lỗi bảo trì như thế nào?"*
  - *"Những cột nào trong bảng khách hàng lịch sử đang cho phép NULL, trùng lặp CCCD hoặc sai chuẩn định dạng có thể gây lỗi đối khớp?"*
  - *"Cơ chế chống tạo trùng CIF hiện đang xử lý ra sao khi mạng 4G chập chờn khiến ứng dụng di động gửi lặp request?"*

---

## 4. Quy tắc Chuyển đổi Câu hỏi Anti-Pattern sang Câu hỏi Mở Đào sâu

| Loại Anti-Pattern | Câu hỏi yếu / Áp đặt (TUYỆT ĐỐI TRÁNH) | Câu hỏi Mở + Đào sâu chuẩn ITBA |
| :--- | :--- | :--- |
| **Câu hỏi đóng Có/Không** | *"Anh/chị có muốn gửi email khi hồ sơ eKYC bị từ chối không?"* | *"Khi hồ sơ eKYC không đạt xác thực, ai cần nhận thông tin để xử lý tiếp, trong SLA bao lâu và kênh liên lạc nào mang lại tỷ lệ phản hồi thực tế cao nhất?"* |
| **Áp đặt giải pháp UI sớm** | *"Chúng ta thêm nút 'Ép duyệt' trên màn hình Ops nhé?"* | *"Trong trường hợp thẻ CCCD gắn chip của khách hàng bị lỗi ăng-ten NFC không đọc được sau 3 lần thử, quy định tuân thủ cho phép luồng thay thế nào và cấp nào chịu trách nhiệm phê duyệt?"* |
| **Hỏi NFR cảm tính** | *"Hệ thống có cần chạy nhanh và chịu tải cao không?"* | *"Đợt chiến dịch cao điểm nhất năm ngoái ghi nhận bao nhiêu hồ sơ nộp đồng thời mỗi phút, và độ trễ phản hồi vượt quá bao nhiêu giây thì khách hàng bắt đầu thoát ứng dụng?"* |
| **Câu hỏi gộp đa ý** | *"Khách có sửa được SĐT không, OTP chạy thế nào và Core có đồng bộ ngay không?"* | Tách thành 3 câu `Q-xx` độc lập: (1) điều kiện cho phép sửa SĐT, (2) chính sách xác thực OTP/sinh trắc, (3) thời điểm đồng bộ CIF vào Core. |
