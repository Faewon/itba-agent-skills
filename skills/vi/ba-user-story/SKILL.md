---
name: ba-user-story
description: >-
  Viết User Story chuẩn Agile (Là <vai trò>, tôi muốn <mục tiêu>, để <lợi ích>) kèm 2-4
  Acceptance Criteria dạng Given/When/Then liên kết FR-xx / BR-xx, và kiểm tra tiêu chí INVEST
  để tách nhỏ story quá lớn. Dùng khi người dùng nói "viết user story", "AC", "tiêu chí chấp nhận",
  "Given When Then", "INVEST", "backlog".
---

# BA User Story & Acceptance Criteria Author

## Mục tiêu & Ngữ cảnh
Chuyển đổi yêu cầu chức năng (`FR-xx`) và luật nghiệp vụ (`BR-xx`) thành **User Story (`US-xx`)** sẵn sàng đưa vào Sprint với **Acceptance Criteria (`Given/When/Then`)** kiểm thử được ngay cho Dev và QC.

Tham khảo bảng tiêu chí INVEST, dấu hiệu tách story và ví dụ mẫu eKYC tại [references/invest-gwt-guide.md](./references/invest-gwt-guide.md).

## Quy trình thực hiện

1. **Gắn mã truy vết & Xác định đúng vai trò:**
   - Gán mã duy nhất (`US-01`, `US-02`...) liên kết rõ với `FR-xx` và `BR-xx`.
   - Ghi rõ vai trò cụ thể (không viết chung chung *"Là người dùng"* khi thực tế là *Khách hàng mở tài khoản*, *Chuyên viên hậu kiểm Ops*, hoặc *Cấp phê duyệt*).

2. **Viết câu User Story chuẩn:**
   - Theo cấu trúc: `Là <vai trò cụ thể>, tôi muốn <hành động/tính năng>, để <giá trị/lợi ích rõ ràng>.`

3. **Viết 2–4 Acceptance Criteria (`Given / When / Then`) kiểm thử được:**
   - Bao phủ tối thiểu: (a) Happy Path, (b) Điều kiện biên / Business Rule, và (c) Lỗi / Ngoại lệ (hết hạn OTP, trùng yêu cầu, sai quyền).
   - Mỗi mệnh đề `Then` phải nêu kết quả quan sát được (đổi trạng thái, thông báo lỗi cụ thể, ghi Audit Log).

4. **Kiểm tra cổng chất lượng INVEST:**
   - Rà đủ 6 chữ: **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable.
   - Nếu 1 story ôm cả App lẫn Ops Portal hoặc vượt quá 5 AC → **tự động tách thành các story nhỏ hơn** theo từng lát cắt dọc (*vertical slice*).

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG viết task kỹ thuật đội lốt User Story** (VD: *"Là Dev, tôi muốn tạo bảng SQL"*).
- **KHÔNG viết AC mơ hồ không test được** kiểu *"Màn hình mượt, dễ dùng"* — phải gắn tiêu chí quan sát được hoặc liên kết `NFR-xx`.
- **KHÔNG tự bịa hạn mức, thời gian hết hạn hay chính sách phí:** Thiếu thông tin → ghi `[CẦN XÁC NHẬN]` và gom vào câu hỏi mở.
- **KHÔNG bỏ sót nhánh lỗi / ngoại lệ** trong Acceptance Criteria.

## Đầu ra chuẩn
1. **Danh sách User Story (`US-xx`)** kèm mã truy vết `FR-xx` / `BR-xx` và AC `Given/When/Then`.
2. **Ghi chú rà soát INVEST** (các story đã tách nhỏ nếu có).
3. **Danh sách `[CẦN XÁC NHẬN]`** cho các quy tắc biên chưa chốt.
