# YÊU CẦU THAY ĐỔI (`CR-xx`) & PHÂN TÍCH TÁC ĐỘNG 6 TẦNG

- **Mã & Tiêu đề CR:** `CR-01 — <Tên ngắn gọn của thay đổi>`
- **Người đề xuất & Phòng ban:** `<Họ tên / Vai trò>`
- **Giai đoạn hiện tại của dự án:** `<Đang thiết kế / Đang code / Đang UAT / Đã Go-Live>`
- **Động lực & Mức khẩn cấp:** `<Bắt buộc pháp lý / Tăng trưởng kinh doanh / Tối ưu UX>`
- **Ngày ghi nhận:** `<YYYY-MM-DD>`

---

## 1. Bảng Đối chiếu Trước Thay đổi (`As-Specified`) vs. Đề xuất Sau Thay đổi (`Proposed`)

| Mã bị ảnh hưởng (`BR/FR/SCR/API`) | Trước thay đổi (`Baseline v1.0 đã chốt`) | Sau thay đổi (`Đề xuất mới tại CR-01`) |
| :---: | :--- | :--- |
| `FR-01` / `BR-01` | `<Mô tả chính xác hành vi đang quy định ở bản v1.0>` | `<Mô tả chính xác hành vi mới đề xuất>` |

---

## 2. Ma trận Phân tích Tác động Bắt buộc 6 Tầng

| Tầng đánh giá tác động | Mức độ (`Không/Thấp/TB/Cao`) | Chi tiết Tác động Kỹ thuật & Nghiệp vụ |
| :--- | :---: | :--- |
| **1. Luật Nghiệp vụ & Tuân thủ (`BR-xx`)** | `<Thấp/TB/Cao>` | `<Thay đổi chính sách, AML/KYC, biểu phí/kế toán hoặc quy định pháp lý>` |
| **2. Phạm vi, BRD/SRS & Batch (`FR-xx`, `SYS-xx`)** | `<Thấp/TB/Cao>` | `<Các phân hệ, quy trình BPMN hoặc job CRON-xx thêm/sửa/bỏ>` |
| **3. Giao diện Màn hình & Phân quyền (`SCR-xx`, RBAC)** | `<Thấp/TB/Cao>` | `<Trạng thái UI, bảng validation trường, phân quyền 4 mắt, thông báo>` |
| **4. Cơ sở dữ liệu (`ERD`) & Chuyển đổi Dữ liệu (Migration)** | `<Thấp/TB/Cao>` | `<Thêm/sửa cột bảng, index, kịch bản backfill dữ liệu cũ đã tồn tại>` |
| **5. Hợp đồng API & Đối tác Ngoài (`API-xx`)** | `<Thấp/TB/Cao>` | `<Thay đổi JSON payload, tương thích ngược Mobile App cũ, API đối tác>` |
| **6. Kiểm thử Hồi quy UAT (`TC-xx`), Nỗ lực & Tiến độ** | `<Thấp/TB/Cao>` | `<Số TC-xx mới/chạy lại + man-day BA/FE/BE/QA + độ lùi ngày Go-Live [CẦN XÁC NHẬN]>` |

---

## 3. Danh sách Tài liệu Cần Nâng Phiên bản (Version Bump)
- `BRD`: `v1.0 -> v1.1`
- `SRS`: `v1.0 -> v1.1`
- `ERD / API Spec`: `v1.0 -> v1.1`
- `UAT Test Suite`: `v1.0 -> v1.1`

---

## 4. Rủi ro & Quyết định của Hội đồng Thay đổi (CCB)
- **Rủi ro tiến độ / chất lượng:** `<Nguy cơ trễ Go-Live hoặc phát sinh lỗi hồi quy nếu chèn ngang Sprint>`
- **Các phương án quyết định CCB:** `PHÊ DUYỆT` (Làm ngay đợt này) | `HOÃN` (Lùi sang Giai đoạn 2) | `TỪ CHỐI`
- **Kết luận cuối cùng của CCB:** `<CHỜ DUYỆT / PHÊ DUYỆT / HOÃN / TỪ CHỐI>` — Ký bởi `<Sponsor, PO, Tech Lead>`
