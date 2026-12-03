---
name: ba-user-story
description: >-
  Viết User Story chuẩn Agile (US-xx: Là <vai trò>, tôi muốn <mục tiêu>, để <lợi ích>) kèm tiêu chí
  chấp nhận BDD Giả sử/Khi/Thì (hoặc Given/When/Then) liên kết FR-xx / BR-xx, áp dụng INVEST tách
  lát cắt dọc và tự động kiểm chứng cấu trúc Backlog. Kích hoạt khi người dùng nói "viết user story",
  "user story", "acceptance criteria", "AC", "tiêu chí chấp nhận", "Given When Then", "INVEST", hoặc
  "backlog refinement".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: agile-backlog
  sdlc_phase: phase-3-functional-spec
---

# BA User Story & Tiêu chí Chấp nhận BDD (Acceptance Criteria)

## Mục tiêu & Ngữ cảnh
Chuyển hóa yêu cầu chức năng (`FR-xx`) và quy tắc nghiệp vụ (`BR-xx`) thành **User Story (`US-xx`)** sẵn sàng đưa vào Sprint kèm **Tiêu chí chấp nhận BDD (`Giả sử / Khi / Thì` hoặc `Given / When / Then`)** đo lường được ngay cho Dev ước lượng và QC viết kịch bản kiểm thử — đi kèm công cụ kiểm chứng tự động ([scripts/validate_user_stories.py](./scripts/validate_user_stories.py)).

## Tài nguyên Đi kèm (Chuẩn 5 Thành phần Độc lập)
- **Cẩm nang INVEST & BDD:** [references/invest-gwt-guide.md](./references/invest-gwt-guide.md) — Bảng cổng chất lượng INVEST, 5 kỹ thuật tách lát cắt dọc (*Vertical Slicing*) và ví dụ thực chiến eKYC.
- **Mẫu Backlog User Story:** [templates/user-story-backlog-template.md](./templates/user-story-backlog-template.md) — Khung Backlog nhiều story minh họa tách kênh Mobile App vs. Ops Portal, bảng kiểm INVEST và kịch bản `Giả sử/Khi/Thì`.
- **Script kiểm chứng Backlog:** [scripts/validate_user_stories.py](./scripts/validate_user_stories.py) — Kiểm tra mã `US-\d+`, cấu trúc câu Story chuẩn và tối thiểu `>= 2` khối AC `Giả sử/Khi/Thì` (`Given/When/Then`) cho mỗi Story.

## Khi nào KHÔNG dùng (Negative Routing)
- **Viết bảng Đặc tả Use Case 13 trường (`UC-xx`: `Trigger`, `Pre-Condition`, `Main/Alternative/Exception Flow`) hoặc vẽ Use Case Diagram** → dùng `ba-usecase-spec`.
- **Xây dựng tài liệu BRD / SRS tổng thể (`BR-xx`, `FR-xx`, `NFR-xx` lượng hóa)** → dùng `ba-brd-writer` / `ba-srs-writer`.
- **Sinh bộ kịch bản kiểm thử nghiệm thu UAT chi tiết (`TC-xx`), dữ liệu test và biên bản nghiệm thu** → dùng `ba-uat-test-suite`.
- **Mô hình hóa vòng đời đối tượng (`State Diagram`) hoặc luồng phân làn (`Activity Diagram`)** → dùng `ba-uml-state-activity`.
- **Rà soát lỗi đặc tả (BRD/SRS/UC/US) và kiểm chứng ma trận truy vết trước bàn giao** → dùng `ba-spec-reviewer`.

## Quy trình thực hiện

1. **Gắn Mã Truy vết & Định danh Đúng Vai trò:**
   - Cấp mã duy nhất (`US-01`, `US-02`...) liên kết tường minh tới `FR-xx`, `BR-xx` và `NFR-xx`.
   - Ghi đích danh vai trò nghiệp vụ — tuyệt đối không viết chung chung *"Là người dùng"* khi thực tế là *Khách hàng Cá nhân*, *Chuyên viên Hậu kiểm* hay *Cấp Phê duyệt*.

2. **Viết Câu User Story Đúng Cấu trúc Chuẩn:**
   - Bám sát mẫu [templates/user-story-backlog-template.md](./templates/user-story-backlog-template.md):
     `Là <vai trò cụ thể>, tôi muốn <hành động/tính năng>, để <giá trị/lợi ích nghiệp vụ đo được>.`

3. **Viết 2–5 Tiêu chí Chấp nhận BDD (`Giả sử / Khi / Thì` hoặc `Given / When / Then`):**
   - Bao phủ tối thiểu: (a) **Happy Path**, (b) **Điều kiện biên / Luật nghiệp vụ (`BR-xx`)**, và (c) **Ngoại lệ / Bảo mật / Xung đột đồng thời** (hết hạn OTP, khóa tạm thời, trùng yêu cầu, lỗi quyền hạn `403/409`).
   - Mọi mệnh đề `Thì` (`Then`) phải chỉ rõ kết quả quan sát được (trạng thái bản ghi, nội dung thông báo lỗi, bản ghi Audit Log).

4. **Kiểm tra Cổng INVEST & Chạy Script Kiểm chứng:**
   - Rà đủ 6 tiêu chí **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable theo [references/invest-gwt-guide.md](./references/invest-gwt-guide.md). Nếu Story ôm cả App lẫn Ops Portal hoặc vượt quá 5 AC → **tách thành các lát cắt dọc** (tuyệt đối không tách ngang kiểu Story chỉ làm Frontend / Story chỉ làm Backend).
   - Chạy kiểm chứng file Markdown Backlog trước khi bàn giao:
     ```bash
     python3 ./scripts/validate_user_stories.py <backlog.md>
     ```
   - Sửa mọi lỗi thiếu mã `US-xx`, sai cấu trúc câu Story hoặc thiếu khối `Giả sử/Khi/Thì` đến khi đạt exit code `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [invest-splitting-config.json](./assets/invest-splitting-config.json) — Cấu hình tiêu chí INVEST & 5 mẫu tách nhỏ User Story theo chiều dọc.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG viết task kỹ thuật đội lốt User Story** (VD: *"Là Dev, tôi muốn tạo bảng SQL"* hoặc cắt ngang *"Làm giao diện trước, nối API sau"*).
- **KHÔNG viết vai trò vô thưởng vô phạt *"Là người dùng"*** khi hệ thống phân quyền rạch ròi theo từng nhóm tác nhân.
- **KHÔNG viết AC cảm tính không kiểm thử được** (*"Màn hình chạy nhanh, mượt, dễ hiểu"*) — phải gắn kết quả định lượng hoặc tham chiếu `NFR-xx`.
- **KHÔNG tự bịa hạn mức, thời gian khóa hay biểu phí chưa xác nhận:** Mọi thông số chính sách chưa rõ phải gắn nhãn `[CẦN XÁC NHẬN]` và gom vào mục Câu hỏi mở.
- **KHÔNG bỏ sót kịch bản lỗi và điều kiện biên** trong Acceptance Criteria.

## Đầu ra chuẩn
1. **Danh sách User Story (`US-xx`) sẵn sàng vào Sprint** kèm liên kết `FR-xx` / `BR-xx` và `>= 2` khối AC `Giả sử/Khi/Thì` (`Given/When/Then`) mỗi Story, đã pass [scripts/validate_user_stories.py](./scripts/validate_user_stories.py).
2. **Ghi chú rà soát INVEST & Tách lát cắt dọc** (giải thích lý do tách các Story lớn).
3. **Danh sách câu hỏi mở (`[CẦN XÁC NHẬN]`)** cho các ngưỡng quy tắc biên chưa chốt.
