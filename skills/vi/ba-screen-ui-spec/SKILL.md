---
name: ba-screen-ui-spec
description: >-
  Đặc tả Màn hình & Giao diện Người dùng (UI/UX Screen Specification, SCR-xx) sẵn sàng cho
  Frontend/QA gồm bố cục Wireframe ASCII/Markdown, đầy đủ 5 trạng thái UI bắt buộc (Empty/Trống,
  Loading/Đang tải, Populated/Thành công, Error/Lỗi, Disabled/Chỉ đọc), Ma trận Kiểm tra Trường
  Dữ liệu 10 cột (bắt buộc, độ dài min/max, regex/định dạng, che giấu PII, thông báo lỗi inline)
  và Bảng Hành động Nút bấm chống bấm đúp gắn mã UC-xx/API-xx. Kích hoạt khi yêu cầu "đặc tả màn hình",
  "screen spec", "UI spec", "ma trận kiểm tra trường nhập liệu", "wireframe", hoặc "SCR-xx".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# Chuyên gia Đặc tả Màn hình & Giao diện UI/UX (`SCR-xx`)

## Mục đích & Bối cảnh
Triệt tiêu tình trạng lập trình viên Frontend tự suy đoán hành vi giao diện và giảm thiểu lỗi trả lại từ QA bằng cách chuyển hóa Đặc tả Ca sử dụng (`UC-xx`), User Story (`US-xx`) và Đặc tả Hệ thống (`SYS-xx`) thành **Đặc tả Màn hình Chi tiết (`SCR-xx`)**. Mỗi màn hình được định nghĩa đồng bộ qua bố cục Wireframe trực quan, **5 Trạng thái UI bắt buộc**, **Ma trận Kiểm tra Trường Dữ liệu 10 cột** và **Bảng Sự kiện Nút bấm** tích hợp cơ chế chống gửi trùng (debounce/spinner lock) liên kết chặt với `API-xx`.

### Khi nào KHÔNG sử dụng (Điều hướng Phân tách Kỹ năng)
- **Mô tả luồng đối thoại Tác nhân – Hệ thống chưa đi vào ô nhập liệu cụ thể:** Chuyển sang `ba-usecase-spec`.
- **Xác định mục tiêu kinh doanh, phạm vi dự án hoặc danh sách chức năng MoSCoW:** Chuyển sang `ba-brd-writer`.
- **Đặc tả công thức tính lãi/phí ngầm, tiến trình đối soát `CRON-xx` hoặc `RTO/RPO`:** Chuyển sang `ba-srs-writer`.
- **Ma trận phân quyền RBAC/ABAC đa vai trò, kiểm soát chéo Maker–Checker và Audit Log:** Chuyển sang `ba-rbac-audit-spec`.
- **Hợp đồng OpenAPI 3.1 YAML, ánh xạ JSON và sơ đồ tuần tự tích hợp:** Chuyển sang `ba-api-integration-spec`.
- **Mô hình CSDL 3NF, sơ đồ thực thể Crow's Foot `.puml` và từ điển dữ liệu:** Chuyển sang `ba-erd-data-model`.

## Cổng Kiểm tra Đầu vào (Input Discovery Gate)
Trước khi biên soạn `SCR-xx`, kiểm tra các thông tin đầu vào từ tài liệu thượng nguồn:
1. **Kênh giao tiếp & Khung nhìn:** Ứng dụng di động (`iOS/Android`), Web đáp ứng (Responsive Web) hay Cổng Vận hành Nội bộ (`Ops Portal` màn hình rộng nhiều bảng dữ liệu).
2. **Liên kết truy vết:** Mã `UC-xx`, `SYS-xx`, `BR-xx` và danh sách endpoint `API-xx` tương ứng.
3. **Ràng buộc dữ liệu nghiệp vụ:** Giới hạn ký tự, chuẩn định dạng CCCD / số tài khoản / số điện thoại, quy tắc định dạng tiền tệ, che giấu thông tin nhạy cảm (PII) và ngôn ngữ hiển thị.
4. **Quy tắc cho phép sửa theo trạng thái & vai trò:** Trường nào bị khóa sau khi gửi duyệt hoặc chỉ hiển thị cho cấp phê duyệt.

**Nguyên tắc Không Bịa Đặt:** Không tự ý đặt quy tắc regex pháp lý (mã số thuế, số tài khoản chuyên biệt) hoặc câu chữ cam kết pháp lý khi chưa có căn cứ. Sử dụng khung [templates/screen-spec-template.md](./templates/screen-spec-template.md) và đánh dấu `[CẦN XÁC NHẬN]` tại mọi quy tắc hoặc nội dung thông báo cần PO/Pháp chế chốt.

## Quy trình Thực hiện (Workflow)

1. **Định danh `SCR-xx` & Vẽ Bố cục Wireframe ASCII Cấu trúc:**
   - Khởi tạo từ [templates/screen-spec-template.md](./templates/screen-spec-template.md) kết hợp bộ quy chuẩn kỹ thuật tại [references/ui-validation-states-rules.md](./references/ui-validation-states-rules.md).
   - Phác thảo **Wireframe hộp ASCII / Markdown** đánh dấu rõ từng vùng hiển thị (`Header`, `Thanh tiến trình`, `Vùng biểu mẫu`, `Thanh nút bấm cố định`, `Popup/Drawer`) kèm nhãn neo `[FLD-xx]` và `[BTN-xx]`.
   - Lý do kỹ thuật: Thiết kế Figma thường chỉ vẽ trạng thái đẹp nhất (Happy Path); sơ đồ neo mã `[FLD-xx]` dạng văn bản giúp đối chiếu 1:1 với bảng kiểm tra dữ liệu và dễ dàng kiểm soát thay đổi qua Git.

2. **Đặc tả Đầy đủ 5 Trạng thái UI Bắt buộc:**
   - Mọi màn hình `SCR-xx` phải mô tả tường minh cả 5 trạng thái:
     1. **`Empty` (Trống / Khởi tạo):** Giá trị mặc định khi mở biểu mẫu mới hoặc minh họa danh sách rỗng kèm nút kêu gọi hành động (CTA).
     2. **`Loading` (Đang tải / Đang gửi):** Hiển thị khung xương (Skeleton Shimmer) khi tải dữ liệu; khóa ô nhập và quay spinner trên nút khi đang gửi lệnh (`> 200 ms`).
     3. **`Populated / Success` (Có dữ liệu / Thành công):** Quy tắc phân tách hàng nghìn, múi giờ hiển thị, phân trang và thông báo thành công.
     4. **`Error` (Lỗi trường nhập, Lỗi nghiệp vụ & Mất mạng):** Báo lỗi chữ đỏ ngay dưới trường `[FLD-xx]` sai, **giữ nguyên dữ liệu người dùng vừa nhập**, và hiện thanh thử lại (Retry) khi lỗi mạng/`HTTP 503`.
     5. **`Disabled / Read-Only` (Vô hiệu hóa / Chỉ đọc):** Làm mờ ô nhập, ẩn/khóa nút thao tác kèm chú giải lý do (ví dụ: *"Hồ sơ đang chờ Checker phê duyệt"*) và che giấu PII.

3. **Xây dựng Ma trận Kiểm tra Trường Dữ liệu 10 Cột (`FLD-xx`):**
   - Liệt kê toàn bộ trường dữ liệu theo đúng 10 cột chuẩn:
     `Mã Trường | Nhãn Hiển thị | Điều khiển | Kiểu | Bắt buộc | Độ dài Min/Max | Regex / Định dạng | Mặc định / Che giấu | Quy tắc Chỉnh sửa | Thông báo lỗi Inline`
   - Lý do kỹ thuật: Chỉ rõ thời điểm kích hoạt kiểm tra (`onBlur`, `onChange`, `onSubmit`), cắt khoảng trắng đầu/cuối (`trim()`), chuẩn hóa bảng mã Unicode `NFC` tiếng Việt và nội dung câu báo lỗi cụ thể giúp đồng bộ tuyệt đối giữa Frontend và Backend.

4. **Đặc tả Bảng Sự kiện & Nút bấm (`BTN-xx`):**
   - Với từng nút bấm hoặc thao tác tương tác, quy định rõ:
     - **Kiểm tra phía Client trước khi gọi:** Kiểm tra biểu mẫu hợp lệ, hộp thoại xác nhận với thao tác hủy/xóa/từ chối.
     - **Chống bấm đúp (Debounce & Spinner Lock):** Bắt buộc debounce `300–500 ms` và khóa nút ngay lập tức cho tới khi `API-xx` trả kết quả nhằm ngăn chặn tạo giao dịch kép trên mạng di động chập chờn.
     - **Liên kết Đích:** Mã `UC-xx` / `API-xx` được gọi và màn hình `SCR-xx` điều hướng tiếp theo.
   - Xem ví dụ thực tế đầy đủ cho màn hình xác nhận eKYC tại [references/worked-example-ekyc-screen.md](./references/worked-example-ekyc-screen.md).

5. **Chạy Kiểm định Đặc tả Màn hình Tự động:**
   - Thực thi [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py) trên tệp đặc tả để kiểm tra mã `SCR-xx`, độ phủ 5 trạng thái UI, cấu trúc bảng kiểm tra trường và cơ chế chống bấm đúp.

- **Cấu hình / Schema tĩnh (`assets/`):** [field-validation-presets.json](./assets/field-validation-presets.json) — Bộ cấu hình sẵn Regex, mặt nạ che PII & 5 trạng thái UI chuẩn.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **TUYỆT ĐỐI KHÔNG chỉ mô tả trạng thái thành công (Happy Path):** Bỏ sót trạng thái `Empty`, `Loading`, `Error` hoặc `Read-Only` là nguyên nhân hàng đầu gây lỗi giao diện trên Production.
- **TUYỆT ĐỐI KHÔNG viết thông báo lỗi chung chung kiểu `"Dữ liệu không hợp lệ"`:** Câu báo lỗi phải chỉ rõ cách sửa (ví dụ: *"Vui lòng nhập số CCCD gồm đúng 12 chữ số"*).
- **TUYỆT ĐỐI KHÔNG xóa trắng biểu mẫu khi API trả lỗi `4xx/5xx`:** Phải bảo toàn dữ liệu người dùng đã gõ để họ chỉnh sửa hoặc bấm Thử lại.
- **TUYỆT ĐỐI KHÔNG để các nút Thanh toán / Xác nhận OTP thiếu khóa chống bấm đúp:** Phải kết hợp khóa nút giao diện với `Idempotency-Key` ở tầng API.
- **TUYỆT ĐỐI KHÔNG hiển thị lộ thiên toàn bộ dữ liệu PII trên màn hình vận hành:** Phải che số CCCD (`********1234`), số thẻ, số điện thoại mặc định và ghi Audit Log nếu nhân viên bấm xem chi tiết.

## Sản phẩm Đầu ra Kỳ vọng (Expected Deliverables)
1. **Tài liệu Đặc tả Màn hình (`SCR-xx`)** tuân thủ mẫu [templates/screen-spec-template.md](./templates/screen-spec-template.md) và vượt qua kiểm định [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py).
2. **Danh sách Nội dung Giao diện / Quy tắc Chờ Xác nhận (`[CẦN XÁC NHẬN]`)**.
3. **Bàn giao Hạ nguồn:**
   - Đồng bộ hợp đồng dữ liệu & mã lỗi HTTP → `ba-api-integration-spec`
   - Phân quyền ẩn/hiện nút bấm, che PII & luồng Maker–Checker → `ba-rbac-audit-spec`
   - Đối chiếu độ dài cột & kiểu dữ liệu lưu trữ → `ba-erd-data-model`
