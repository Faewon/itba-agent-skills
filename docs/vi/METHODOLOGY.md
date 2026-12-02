# Phương pháp luận ITBA, Chuẩn 5 Thành phần & Quality Gates

Tài liệu quy chuẩn nội bộ áp dụng đồng nhất cho toàn bộ **31 bộ skill chuẩn BABOK® v3 + Doanh nghiệp Hiện đại đa ngữ (EN / VI / ZH / JA — 124 gói tự thân)** trong `itba-agent-skills`, đảm bảo đầu ra xuyên suốt toàn bộ vòng đời SDLC & hậu Go-Live có thể **truy vết 2 chiều (Bi-directional RTM)** và kiểm chứng tự động.

---

## 1. Chuẩn Cấu trúc 5 Thành phần cho Mọi Skill (5-Component Self-Contained Standard)

Mỗi thư mục skill trong `skills/vi/`, `skills/en/`, `skills/zh/` và `skills/ja/` đóng gói đầy đủ 5 thành phần để chạy độc lập ngay cả khi cài rời sang `~/.claude/skills/`, `~/.cursor/skills/` hoặc `~/.gemini/config/skills/`:

1. **`SKILL.md` (`<= 500` dòng):** Frontmatter chuẩn `agentskills.io` (`name`, `description`, `license`, `compatibility`, `metadata`) + Ranh giới chống kích hoạt nhầm + Cổng kiểm tra đầu vào + Quy trình từng bước + `Anti-Patterns`.
2. **`scripts/`:** Script kiểm định cố định viết bằng Python 3 chuẩn (0 thư viện ngoài), hỗ trợ `--help` và trả mã thoát `0`/`1`.
3. **`references/` (1 cấp thư mục):** Quy chuẩn chuyên sâu, checklist chấm điểm và ví dụ thực tế (chỉ nạp khi cần).
4. **`assets/`:** File tĩnh, JSON schema, bảng cấu hình regex/style & thông số nghiệp vụ.
5. **`templates/`:** Boilerplate & file mẫu đầu ra sạch (`.md`, `.drawio`, `.puml`, `.yaml`, `.sql`) để AI điền trực tiếp.

---

## 2. Quy ước Đặt mã Định danh Toàn trình (Standard ID Conventions)

| Tiền tố | Ý nghĩa | Ví dụ | Sinh ra ở Skill |
| :---: | :--- | :---: | :--- |
| `Q-xx` | Câu hỏi phỏng vấn khảo sát theo vai trò | `Q-01` | `ba-elicitation-plan` |
| `DEC-xx` | Quyết định đã chốt trong buổi họp | `DEC-01` | `ba-meeting-minutes` |
| `OQ-xx` | Câu hỏi mở / Điểm chờ xác nhận | `OQ-01` | Mọi skill |
| `GAP-xx` | Khoảng cách hiện trạng – mục tiêu | `GAP-01` | `ba-gap-ooa` |
| `OBJ-xx` | Mục tiêu kinh doanh (Business Objective) | `OBJ-01` | `ba-brd-writer` |
| `BR-xx` | Luật nghiệp vụ / Tuân thủ (Business Rule) | `BR-01` | `ba-brd-writer` |
| `FR-xx` | Yêu cầu chức năng (Functional Requirement) | `FR-01` | `ba-brd-writer` |
| `NFR-xx` | Yêu cầu phi chức năng lượng hóa | `NFR-01` | `ba-brd-writer` |
| `SYS-xx` | Đặc tả phân hệ hệ thống (SRS Module) | `SYS-01` | `ba-srs-writer` |
| `CRON-xx` | Tiến trình chạy ngầm theo lịch (Batch/Cron) | `CRON-01` | `ba-srs-writer` |
| `UC-xx` | Ca sử dụng (Use Case Specification) | `UC-01` | `ba-usecase-spec` |
| `US-xx` | User Story (Agile Backlog) | `US-01` | `ba-user-story` |
| `SCR-xx` | Đặc tả màn hình giao diện (Screen Spec) | `SCR-01` | `ba-screen-ui-spec` |
| `EVT-xx` | Sự kiện thông báo đa kênh | `EVT-01` | `ba-rbac-audit-spec` |
| `API-xx` | Hợp đồng tích hợp API | `API-01` | `ba-api-integration-spec` |
| `RPT-xx` / `KPI-xx` | Đặc tả báo cáo BI & Công thức KPI | `RPT-01` | `ba-sql-analytics-report` |
| `TC-xx` | Kịch bản kiểm thử nghiệm thu (UAT Test Case) | `TC-01` | `ba-uat-test-suite` |
| `CR-xx` | Yêu cầu thay đổi sau chốt baseline | `CR-01` | `ba-change-request-impact` |
| `REV-xx` | Tiêu chí rà soát đặc tả | `REV-01` | `ba-spec-reviewer` |

---

## 3. Hệ thống 6 Cổng Chất lượng (Quality Gates)

1. **Gate 1 (Khảo sát):** Bảng Stakeholder đủ 10 cột (`Người thực thi` chỉ gồm thành viên đội dự án); tách rõ `OQ-xx` khỏi `DEC-xx`.
2. **Gate 2 (Phân tích & BPMN):** `FR-xx` tách rõ `App` vs. `Ops Portal`, tỷ lệ `Must <= 70%`; `NFR-xx` có con số đo lường; OOA tách bạch `Actor` vs. `Object`; BPMN `.drawio` vượt qua `validate_drawio_xml.py`.
3. **Gate 3 (Đặc tả Chức năng & Hành vi):** SRS ánh xạ `FR-xx -> SYS-xx` và quy định khóa chống chồng lịch cho `CRON-xx`; State Diagram vượt qua `validate_state_puml.py` (0 trạng thái cụt/unreachable); `UC-xx` tách rõ `Trigger` vs. `Pre-Condition` và `Alternative` vs. `Exception`.
4. **Gate 4 (Thiết kế Kỹ thuật):** Màn hình (`SCR-xx`) đủ 5 trạng thái UI + Ma trận Validation; RBAC tuân thủ nguyên tắc 4 mắt (`Maker != Checker`); ERD vượt qua `validate_erd_puml.py` (tách bảng trung gian `N-N`, dùng `DECIMAL(19,4)` cho tiền tệ); API Sequence vượt qua `validate_sequence_puml.py` kèm `Idempotency-Key`.
5. **Gate 5 (Dữ liệu SQL, Báo cáo & Migration):** SQL tránh `SELECT *` không giới hạn, KPI nêu rõ `Cut-off T+0/T+1`; kế hoạch Migration bắt buộc đối soát lệch số dư = `0.00` và có kịch bản Rollback định giờ.
6. **Gate 6 (Kiểm toán, UAT & Thay đổi):** `audit_spec_traceability.py --require-tc` xác nhận `100% FR-xx -> UC/US -> TC-xx` với `0` điểm `[CẦN XÁC NHẬN]` còn treo; mọi thay đổi sau chốt baseline phải lập `CR-xx` đánh giá đủ 6 tầng tác động.

---

## 4. Quy tắc Chống AI Tự bịa Thông tin
- Khi thiếu dữ liệu thực tế (tên người, hạn hoàn thành, hạn mức, SLA, biểu phí), **bắt buộc đánh dấu `[CẦN XÁC NHẬN]`** thay vì tự bịa con số hoặc quy định.

---

## 5. Chuẩn hóa 100% BABOK® Guide v3
- **BACCM™ (6 Khái niệm Cốt lõi):** Change, Need, Solution, Stakeholder, Value, Context.
- **Lược đồ Phân loại Yêu cầu 4 tầng:** Business (`OBJ-xx`), Stakeholder (`STK-xx`), Solution (`FR-xx` / `NFR-xx`), và Transition (`TRN-xx`).
- **7.2 Verification vs. 7.3 Validation:** Verification kiểm tra 9 đặc tính chất lượng yêu cầu; Validation xác nhận giá trị kinh doanh.
- **Ma trận phủ 30 Tác vụ / 29 Năng lực / 50 Kỹ thuật / 5 Góc nhìn:** Xem [BABOK-V3-COVERAGE-MATRIX.md](../en/BABOK-V3-COVERAGE-MATRIX.md).
