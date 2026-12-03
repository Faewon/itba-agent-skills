---
name: ba-wireframe-prototype
description: >-
  Sinh file Wireframe HTML đen-trắng tương tác offline độc lập từ Đặc tả Màn hình (SCR-xx), tích
  hợp thanh chuyển nhanh 5 trạng thái UI (Có dữ liệu/Thành công, Trống Empty, Đang tải Loading,
  Báo lỗi Error, Chỉ xem Read-Only) cùng bảng chú thích truy vết FR-xx/BR-xx được kiểm định bằng
  scripts/validate_wireframe_html.py. Dùng khi cần "tạo wireframe HTML", "prototype tương tác",
  "mockup bấm được", "demo luồng màn hình", "low-fi wireframe".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA Tạo Wireframe HTML Tương tác 5 Trạng thái (Low-Fi Prototype)

## Mục tiêu & Ngữ cảnh
Chuyển hóa tài liệu Đặc tả Màn hình (`SCR-xx`) thành **1 file HTML Wireframe đen-trắng tương tác hoàn toàn offline (`wireframe.html`)** để BA mở trực tiếp trên trình duyệt demo chốt luồng với khách hàng ngay trong cuộc họp.

Khác với mockup màu sắc cầu kỳ dễ làm cuộc họp sa đà vào tranh cãi màu nút bấm, wireframe đơn sắc kèm **Thanh chuyển nhanh 5 Trạng thái UI** (`Có dữ liệu / Trống / Đang tải / Báo lỗi / Chỉ xem`) giúp các bên tập trung soát đủ trường dữ liệu, câu báo lỗi `BR-xx` và nút khóa quyền trước khi UI/UX vẽ Figma.

### Khi KHÔNG dùng (Negative Routing)
- **Cần lập bảng Ma trận Kiểm tra Trường dữ liệu chi tiết (Regex, MaxLength, Kiểu dữ liệu, Debounce)** → Dùng `ba-screen-ui-spec` trước rồi đưa `SCR-xx` sang đây.
- **Thiết kế bộ nhận diện thương hiệu, màu sắc UI hoặc code giao diện React/Tailwind hoàn chỉnh** → Chuyển wireframe đã chốt sang UI/UX Designer hoặc Frontend.

## Cổng Kiểm tra Đầu vào
Trước khi xuất `wireframe.html`, kiểm tra rõ:
1. **Mã Màn hình & Khung Thiết bị (`SCR-xx`):** Mobile App (`390px`) hay Ops Web Portal (`1200px`).
2. **Danh sách Trường, Bắt buộc (`*`) & Câu báo lỗi Inline (`BR-xx`).**
3. **Quy tắc Khóa/Chỉ xem theo Vai trò** (nút nào bị làm mờ với quyền `Viewer` hoặc khi đã duyệt xong).

Nếu chưa chốt câu chữ báo lỗi hoặc thứ tự trường, khởi tạo từ [templates/wireframe-template.html](./templates/wireframe-template.html) và gắn nhãn `[CẦN XÁC NHẬN]` ngay tại khung Ghi chú BA.

## Quy trình thực hiện

1. **Giữ Kỷ luật Đơn sắc & Hoàn toàn Offline:**
   - Tuân thủ bảng mã màu đơn sắc tại [assets/wireframe-tokens-config.json](./assets/wireframe-tokens-config.json) và nguyên tắc tại [references/wireframe-lofi-rules.md](./references/wireframe-lofi-rules.md): nền xám sáng, viền `1–2px` rõ nét, không chèn CDN ngoài (`100%` chạy offline trong mạng nội bộ ngân hàng).

2. **Dựng Đủ 5 Khối Trạng thái UI Tương tác (`data-state`):**
   - Dựa trên [templates/wireframe-template.html](./templates/wireframe-template.html), điền dữ liệu thực tế cho đủ 5 trạng thái chuyển qua thanh công cụ phía trên:
     - `data-state="success"` — Màn hình có đủ dữ liệu mẫu sát thực tế (cấm dùng Lorem Ipsum!).
     - `data-state="empty"` — Trạng thái chưa có dữ liệu kèm nút CTA khởi tạo.
     - `data-state="loading"` — Khung xương skeleton + nút gửi bị khóa (`Đang xử lý...`).
     - `data-state="error"` — Báo lỗi chi tiết từng ô (`BR-xx`) + thanh cảnh báo lỗi hệ thống/timeout.
     - `data-state="readonly"` — Chế độ chỉ xem / đã phê duyệt khóa chỉnh sửa.
   - Xem ví dụ kịch bản demo màn hình hậu kiểm eKYC tại [references/worked-example-ekyc-wireframe.md](./references/worked-example-ekyc-wireframe.md).

3. **Đính kèm Khung Chú thích Truy vết BA:**
   - Ghi rõ `SCR-xx`, `FR-xx`, `BR-xx`, `API-xx` và cơ chế chống bấm đúp ngay bên cạnh màn hình wireframe.

4. **Tự kiểm định File Wireframe HTML:**
   - Chạy [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py):
     ```bash
     python3 scripts/validate_wireframe_html.py <duong-dan-wireframe.html>
     ```
   - Sửa mọi lỗi thiếu trạng thái `data-state`, thiếu mã `SCR-xx` hoặc chèn link CDN ngoài cho đến khi mã thoát = `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [wireframe-tokens-config.json](./assets/wireframe-tokens-config.json) — Bộ token màu đơn sắc, 5 khóa `data-state` bắt buộc & chính sách chạy offline.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG BAO GIỜ nhúng link CDN ngoài** (`unpkg`, `jsdelivr`, `googleapis`) — wireframe phải mở được khi không có Internet trên máy nội bộ.
- **KHÔNG BAO GIỜ điền chữ giả `Lorem Ipsum`** — luôn dùng dữ liệu nghiệp vụ thực tế để khách hàng phát hiện sớm trường sai/thiếu.
- **KHÔNG BAO GIỜ bỏ qua 4 trạng thái `empty`, `loading`, `error`, `readonly`** — chỉ vẽ mỗi màn hình đẹp sẽ bỏ lọt 60% lỗi giao diện khi lập trình.
- **KHÔNG BAO GIỜ trang trí màu sắc rực rỡ hay ảnh marketing** làm phân tán thảo luận nghiệp vụ.

## Đầu ra chuẩn
1. **File Wireframe HTML Tương tác Offline (`wireframe.html`)** dựng từ [templates/wireframe-template.html](./templates/wireframe-template.html).
2. **Kết quả kiểm định `PASS` (`0` lỗi)** từ [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py).
3. **Bàn giao bước tiếp theo:** Chốt luồng với PO/Vận hành rồi bàn giao `SCR-xx` + `wireframe.html` sang đội UI/UX Figma và `ba-uat-test-suite`.
