---
name: ba-elicitation-plan
description: >-
  Lập Kế hoạch Khảo sát Yêu cầu (Elicitation Plan), phân tích tài liệu trước phiên họp (Pre-Interview
  Document Analysis), chọn kỹ thuật BABOK v3 và xây dựng Bộ câu hỏi phỏng vấn mở theo vai trò Stakeholder
  (Sponsor, Vận hành/Rủi ro/Tuân thủ, IT/Core). Dùng khi người dùng cần "chuẩn bị câu hỏi phỏng vấn",
  "lập kế hoạch khảo sát", "elicitation plan", "chuẩn bị workshop BA", hoặc "khảo sát yêu cầu".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# Kế hoạch Khảo sát Yêu cầu & Bộ Câu hỏi Phỏng vấn theo Vai trò (ITBA Standard)

## Mục tiêu & Ngữ cảnh
Chuẩn bị bài bản hoạt động khảo sát nghiệp vụ **trước khi** bước vào phòng họp với Stakeholder: lựa chọn đúng **Kỹ thuật Khảo sát theo BABOK v3**, bóc tách thông tin đã biết so với khoảng trống từ tài liệu sẵn có, và thiết kế bộ câu hỏi mở/đào sâu (`Q-xx`) phân tầng theo đúng chân dung Stakeholder nhằm phát hiện sớm luật nghiệp vụ ngầm, ngoại lệ vận hành và ràng buộc hệ thống lõi.

BA thiếu chuẩn bị thường bước vào buổi họp với câu hỏi chung chung kiểu *"Anh/chị muốn làm tính năng gì?"* hoặc câu hỏi đóng Có/Không, dẫn đến ghi chép thụ động như "người nhận order", bỏ sót chốt chặn tuân thủ và phải đập đi sửa lại giữa chừng.

### Khi KHÔNG dùng skill này (When NOT to Use — Negative Routing)
- **Tóm tắt biên bản ghi chép hoặc băng ghi âm SAU KHI buổi họp đã diễn ra** -> Chuyển sang `ba-meeting-minutes` để xuất Biên bản họp (MoM), chốt quyết định `DEC-xx` và email xác nhận.
- **Lập ma trận phân quyền Stakeholder RACI hoặc Tuyên bố phạm vi dự án tổng thể** -> Chuyển sang `ba-stakeholder-scope`.
- **Viết đặc tả yêu cầu chính thức (`BR-xx`, `FR-xx`, `NFR-xx`) sau khi đã khảo sát xong** -> Chuyển sang `ba-brd-writer`.

## Cổng Kiểm tra Đầu vào
Trước khi sinh Kế hoạch khảo sát, kiểm tra 3 nhóm thông tin đầu vào:
1. **Bài toán Kinh doanh / Lý do khởi tạo dự án** (mục tiêu chiến lược, mốc tuân thủ pháp lý, nỗi đau hiện trạng).
2. **Tài liệu Pre-Read sẵn có** (quy trình SOP nội bộ, thông tư NHNN/pháp lý, tài liệu HDSD hệ thống cũ, log sự cố vận hành).
3. **Danh sách Stakeholder dự kiến** (Sponsor, Khối Vận hành/Rủi ro/Tuân thủ, Khối CNTT/Core/An toàn thông tin).

Nếu thiếu bất kỳ dữ kiện nào, vẫn khởi tạo đầy đủ khung kế hoạch theo [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md) nhưng gắn nhãn `[CẦN XÁC NHẬN]` tại các chỉ số KPI, SLA, ngưỡng rủi ro hoặc đầu mối chưa rõ — **tuyệt đối không tự bịa số liệu, quy định pháp lý hay kiến trúc hệ thống**.

## Quy trình thực hiện

1. **Phân tích Tài liệu Trước Phỏng vấn (`DOC-xx` vs. `GAP-xx`):**
   - Không lãng phí thời gian của Lãnh đạo hay SME để hỏi lại những quy định đã ghi rõ trong SOP hoặc Thông tư hiện hành.
   - Trích xuất **Sự thật nền tảng đã xác thực (`DOC-xx`)** và lập bảng **Khoảng trống / Mâu thuẫn tài liệu (`GAP-xx`)** theo mẫu [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md).
   - *Lý do:* Đặt câu hỏi dựa trên bằng chứng thực tế (VD: *"SOP v3.2 quy định duyệt hồ sơ trong 15 phút, nhưng log Q1 ghi nhận 38% hồ sơ quá hạn vào thứ Hai — nguyên nhân nghẽn nằm ở khâu nào?"*) giúp BA tạo uy tín ngay lập tức.

2. **Lựa chọn Kỹ thuật Khảo sát BABOK v3 & Thứ tự Phiên họp:**
   - Áp dụng ma trận chọn kỹ thuật trong [references/babok-elicitation-techniques.md](./references/babok-elicitation-techniques.md) (`Document Analysis`, `1-on-1 Interview`, `Facilitated Workshop`, `Process Observation / Job Shadowing`, `Interface Analysis`, `Survey`).
   - Sắp xếp trình tự hội tụ: **Đọc tài liệu -> Phỏng vấn Sponsor chốt ranh giới -> Quan sát thực địa & Phỏng vấn Vận hành/Tuân thủ -> Rà soát ràng buộc IT/Core -> Workshop liên phòng ban chốt xung đột**.
   - *Lý do:* Nếu gộp nhân viên vận hành trực tiếp ngồi chung với Giám đốc Khối ngay buổi đầu, nhân viên sẽ ngại tiết lộ các thao tác "lách tay" trên Excel hoặc lỗi quy trình thực tế.

3. **Xây dựng Bộ Câu hỏi Mở & Đào sâu Phân tầng theo Vai trò (`Q-xx`):**
   - Mỗi câu hỏi trong [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md) phải có mã `Q-01`, `Q-02`..., gắn với `GAP-xx`, đúng vai trò nhận câu hỏi và có câu hỏi đào sâu (probing follow-up):
     - **Sponsor / Lãnh đạo (`EXEC`):** Chỉ số thành công (`OBJ-xx`), ROI kỳ vọng, chế tài/mốc pháp lý cứng, ngân sách và ranh giới đánh đổi phạm vi MVP Ngày 1.
     - **Vận hành / Rủi ro / Tuân thủ (`OPS-RISK`):** Luồng xử lý ngoại lệ, kiểm soát kép Maker-Checker, kịch bản gian lận/AML, sản lượng trung bình vs. đỉnh điểm, giờ khóa sổ (cut-off), SLA và file Excel theo dõi ngoài luồng.
     - **CNTT / Core Banking / Bảo mật (`IT-CORE`):** Khả năng đáp ứng API đồng bộ hay batch, khung giờ chạy EOD Core, chất lượng dữ liệu lịch sử, cơ chế chống trùng giao dịch (`Idempotency`), mã hóa PII và giới hạn tải.
   - Tham khảo mẫu thực chiến Ngân hàng số tại [references/worked-example-ekyc-elicitation.md](./references/worked-example-ekyc-elicitation.md).

4. **Khử Câu hỏi Đóng Có/Không và Câu hỏi Áp đặt Giải pháp Sớm:**
   - Chuyển câu hỏi đóng (*"Anh/chị có muốn thêm nút Từ chối nhanh không?"*) thành câu hỏi tình huống mở (*"Khi điểm khớp khuôn mặt rơi vào vùng xám 70%–85%, thẩm định viên hiện đang kiểm tra chéo các trường nào và cấp nào có thẩm quyền phê duyệt ngoại lệ?"*).
   - *Lý do:* Nghiệp vụ hiểu rõ rủi ro và ngoại lệ thực tế, còn thiết kế nút bấm hay giải pháp kỹ thuật là trách nhiệm phân tích sau khi hiểu gốc rễ bài toán.

5. **Kiểm định Tự động Kế hoạch Khảo sát bằng Script:**
   - Chạy công cụ kiểm tra tại [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py):
     ```bash
     python3 scripts/validate_elicitation_plan.py <duong-dan-file-elicitation-plan.md>
     ```
   - Xử lý triệt để mọi lỗi thiếu mục cấu trúc, câu hỏi `Q-xx` chưa gán vai trò, hoặc tỷ lệ câu hỏi đóng Có/Không vượt ngưỡng `> 40%` trước khi gửi lịch họp.

- **Cấu hình / Schema tĩnh (`assets/`):** [babok-technique-matrix.json](./assets/babok-technique-matrix.json) — Cấu hình ma trận kỹ thuật khảo sát BABOK theo vai trò.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG đặt quá 40% câu hỏi đóng Có/Không (`Anh/chị có muốn... không?`, `Hệ thống có cần... không?` mà không có vế hỏi mở đào sâu):** Câu hỏi đóng chỉ xác nhận định kiến chủ quan của BA và làm lọt lưới ngoại lệ.
- **KHÔNG hỏi chi tiết bảng DB/API cho Giám đốc Khối kinh doanh, và KHÔNG bắt lập trình viên tự quyết định chính sách rủi ro/pháp lý.**
- **KHÔNG gài sẵn giải pháp UI/kiến trúc vào câu hỏi khảo sát sớm** (VD: *"Mình dùng Kafka hay gọi cron job 5 phút/lần?"*). Hãy hỏi nhu cầu độ trễ nghiệp vụ (`T+0` tức thời hay `T+1` cuối ngày) trước.
- **KHÔNG tổ chức đại hội thảo 15–20 người khi chưa gửi tài liệu Pre-Read, chưa có luồng nháp (strawman) và chưa rõ ai có quyền chốt cuối cùng.**
- **KHÔNG tự điền bừa thông số SLA, hạn mức giao dịch hay quy định pháp lý:** Mọi thông tin chưa kiểm chứng phải giữ nguyên nhãn `[CẦN XÁC NHẬN]`.

## Đầu ra chuẩn
1. **Tài liệu Kế hoạch Khảo sát & Bộ câu hỏi phỏng vấn** chuẩn cấu trúc [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md) (`Mục tiêu khảo sát`, `Phân tích tài liệu & Khoảng trống GAP-xx`, `Lịch phiên khảo sát`, `Ngân hàng câu hỏi Q-xx theo vai trò`, `Checklist chuẩn bị`).
2. **Kết quả kiểm định PASS (`0` lỗi)** từ [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py).
3. **Bàn giao Bước tiếp theo (Handoff):** Sau khi thực hiện phỏng vấn/workshop, chuyển ghi chép thô sang `ba-meeting-minutes` để chốt MoM (`DEC-xx`), chuẩn hóa phạm vi với `ba-stakeholder-scope` và đặc tả BRD tại `ba-brd-writer`.
