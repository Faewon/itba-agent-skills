---
name: ba-change-request-impact
description: >-
  Soạn tài liệu Yêu cầu Thay đổi sau chốt baseline (Change Request CR-xx) kèm bảng đối chiếu Trước
  (As-Specified) vs. Sau (Proposed), Ma trận Phân tích Tác động 6 Tầng (Luật nghiệp vụ, Phạm vi
  BRD/SRS, Giao diện & RBAC, CSDL ERD & Chuyển đổi dữ liệu cũ, API & Đối tác, Kiểm thử hồi quy UAT
  & Nguồn lực/Tiến độ), Danh sách nâng phiên bản tài liệu và Quyết định CCB kiểm định bằng
  scripts/validate_cr_impact.py. Dùng khi cần "viết CR", "change request", "phân tích tác động",
  "đánh giá thay đổi yêu cầu", "quản lý scope creep".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: change-governance
  sdlc_phase: phase-7-change-governance
---

# BA Đặc tả Yêu cầu Thay đổi (`CR-xx`) & Phân tích Tác động 6 Tầng

## Mục tiêu & Ngữ cảnh
Bảo vệ tài liệu baseline đã ký duyệt trước tình trạng phình phạm vi ngầm (scope creep) — thay thế việc sửa đè tài liệu gốc âm thầm qua tin nhắn chat bằng hồ sơ **Yêu cầu Thay đổi (`CR-xx`)** chính quy gồm **Bảng Đối chiếu Trước vs. Sau Thay đổi**, **Đánh giá Tác động Lan truyền 6 Tầng**, **Danh mục Nâng Phiên bản Tài liệu (`v1.0 -> v1.1`)**, và **Đề xuất Quyết định Hội đồng Thay đổi (CCB)** kiểm định tự động bởi [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py).

Trong thực tế phần mềm, một yêu cầu tưởng chừng *"chỉ thêm 1 lựa chọn trên dropdown UI mất 5 phút"* giữa Sprint thường kéo theo đổi cấu trúc bảng CSDL, phải chạy script cập nhật hàng trăm nghìn bản ghi cũ, vỡ tương thích ngược với bản Mobile App cũ trên chợ ứng dụng, và phải chạy lại toàn bộ hồi quy UAT.

### Khi KHÔNG dùng (Negative Routing)
- **Viết mới tài liệu BRD lần đầu trước khi ký chốt baseline** → Dùng `ba-brd-writer`.
- **Phân tích khoảng cách hiện trạng – mục tiêu (`GAP`) ở giai đoạn khảo sát dự án** → Dùng `ba-gap-ooa`.
- **Hệ thống chạy sai so với đúng câu chữ đã ký trong `BRD/SRS v1.0`** → Tạo phiếu Lỗi (`Bug`) cho Dev sửa bảo hành, không lập `CR-xx`!

## Cổng Kiểm tra Đầu vào
Trước khi lập `CR-xx`, xác minh rõ 3 đầu vào:
1. **Tài liệu Baseline Bị Ảnh hưởng** (phiên bản BRD/SRS đang hiệu lực, mã `FR-xx`/`BR-xx` gốc, phân biệt rõ đây là Thay đổi yêu cầu mới hay là Bug code sai đặc tả).
2. **Lý do Nghiệp vụ / Pháp lý & Mức độ Khẩn cấp** (thông tư bắt buộc của NHNN, cơ hội doanh thu, hay tối ưu trải nghiệm).
3. **Giai đoạn Hiện tại của Dự án** (Đang thiết kế, Đang code giữa Sprint, Đang chạy UAT, hay Đã lên Production — quyết định chi phí backfill dữ liệu và tương thích ngược API!).

Nếu chưa có ước lượng man-day chi tiết từ Tech Lead, vẫn xuất đầy đủ hồ sơ từ [templates/change-request-template.md](./templates/change-request-template.md) và đánh dấu con số chờ chốt là `[CẦN XÁC NHẬN]` — **tuyệt đối không tự ý sửa đè vào bản `v1.0` đã ký mà không lưu vết `CR-xx`**.

## Quy trình thực hiện

1. **Phân loại Bug vs. CR & Lập Bảng Đối chiếu Trước – Sau:**
   - Kiểm tra cổng phân loại tại [references/cr-6-layer-impact-rules.md](./references/cr-6-layer-impact-rules.md).
   - Đặt song song cột **`Trước thay đổi (Baseline hiện tại)`** và **`Sau thay đổi (Đề xuất mới)`** gắn chính xác mã `BR-xx`, `FR-xx`, `SCR-xx`, `API-xx` theo mẫu [templates/change-request-template.md](./templates/change-request-template.md).

2. **Thực hiện Đánh giá Tác động Đủ 6 Tầng Kỹ thuật & Nghiệp vụ:**
   - Bắt buộc rà soát đủ cả 6 tầng (nếu tầng nào không ảnh hưởng phải ghi rõ `Không ảnh hưởng — Đã kiểm tra`, cấm bỏ trống):
     1. **Tầng 1 — Luật Nghiệp vụ & Tuân thủ (`BR-xx`):** Rủi ro pháp lý, AML/KYC, quy tắc kế toán/thuế/phí.
     2. **Tầng 2 — Phạm vi, BRD/SRS & Quy trình (`FR-xx`, `SYS-xx`, BPMN):** Các chức năng thêm/sửa/bỏ và tiến trình chạy ngầm (`CRON-xx`).
     3. **Tầng 3 — Giao diện Màn hình & Phân quyền (`SCR-xx`, RBAC):** Luật kiểm tra trường nhập liệu, 5 trạng thái UI, nguyên tắc 4 mắt Maker–Checker, thông báo (`EVT-xx`).
     4. **Tầng 4 — Cơ sở dữ liệu (`ERD`) & Xử lý Dữ liệu Cũ (Backfill):** Cột mới/nullable, mở rộng enum, `ALTER TABLE` không downtime, quy tắc cập nhật dữ liệu đã tồn tại.
     5. **Tầng 5 — Hợp đồng API & Đối tác Ngoài (`API-xx`):** Thay đổi gói tin JSON, tương thích ngược với Mobile App phiên bản cũ, hợp đồng/SLA bên thứ ba.
     6. **Tầng 6 — Kiểm thử Hồi quy UAT (`TC-xx`), Nguồn lực & Tiến độ:** Số lượng `TC-xx` viết mới/chạy lại, ước lượng `man-day` (`BA + FE + BE + Mobile + QA`), và độ lùi ngày Go-Live.
   - Xem ví dụ thực chiến mở rộng eKYC cho Hộ chiếu người nước ngoài tại [references/worked-example-ekyc-cr.md](./references/worked-example-ekyc-cr.md).

3. **Kê khai Danh sách Nâng Phiên bản Tài liệu & Đề xuất Quyết định CCB:**
   - Liệt kê rõ các tài liệu phải nâng version (`v1.0 -> v1.1`) sau khi CCB phê duyệt.
   - Đưa ra khuyến nghị khách quan cho Hội đồng CCB: **`PHÊ DUYỆT (Đưa vào đợt phát hành hiện tại)`**, **`HOÃN / LÙI SANG GIAI ĐOẠN 2 (Defer)`**, hoặc **`TỪ CHỐI (Reject)`**.

4. **Vòng lặp Tự kiểm định Hồ sơ CR:**
   - Chạy [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py):
     ```bash
     python3 scripts/validate_cr_impact.py <duong-dan-cr.md>
     ```
   - Bổ sung ngay nếu thiếu đối chiếu Trước/Sau, bỏ sót bất kỳ tầng nào trong 6 tầng tác động, thiếu danh sách nâng phiên bản hoặc thiếu quyết định CCB.

- **Cấu hình / Schema tĩnh (`assets/`):** [cr-impact-layers-config.json](./assets/cr-impact-layers-config.json) — Cấu hình ma trận tác động 6 tầng & quy tắc phê duyệt CCB.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG BAO GIỜ âm thầm sửa đè tài liệu `BRD/SRS v1.0` đã ký duyệt** — mọi thay đổi phải gắn mã `CR-xx` trong bảng Lịch sử Phiên bản.
- **KHÔNG BAO GIỜ đội lốt tính năng mới thành phiếu "Bug"** để né quy trình đánh giá nỗ lực & tiến độ của CCB.
- **KHÔNG BAO GIỜ chỉ ước lượng thời gian sửa giao diện mà quên chi phí chuyển đổi dữ liệu cũ trong DB và tương thích ngược cho người dùng chưa cập nhật App.**
- **KHÔNG BAO GIỜ xóa bỏ bừa bãi một tầng trong ma trận 6 tầng** — nếu không tác động phải ghi tường minh `Không ảnh hưởng (Đã kiểm tra)`.

## Đầu ra chuẩn
1. **Tài liệu Yêu cầu Thay đổi & Phân tích Tác động 6 Tầng (`CR-xx`)** theo mẫu [templates/change-request-template.md](./templates/change-request-template.md).
2. **Kết quả kiểm định `PASS` (`0` lỗi)** từ [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py).
3. **Bàn giao bước tiếp theo:** Khi CCB ký `PHÊ DUYỆT`, cập nhật đồng bộ các tài liệu liên quan (`ba-brd-writer`, `ba-srs-writer`, `ba-erd-data-model`, `ba-api-integration-spec`, `ba-uat-test-suite`) lên phiên bản kế tiếp.
