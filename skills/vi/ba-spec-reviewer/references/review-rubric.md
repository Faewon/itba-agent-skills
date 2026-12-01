# Tài liệu tham chiếu: Tiêu chuẩn Review Đặc tả & Mẫu Báo cáo Lỗi

## 1. Phân loại mức độ lỗi & Quy tắc kết luận

| Mức độ | Ý nghĩa | Ví dụ điển hình |
| :---: | :--- | :--- |
| **Critical** | Chặn tiến độ Dev hoặc gây rủi ro bảo mật, tuân thủ, treo hệ thống | Thiếu `Idempotency Key` cho API thanh toán; State Diagram có trạng thái cụt; `FR-xx` Must-Have mồ côi; bản chốt còn `[CẦN XÁC NHẬN]` |
| **Major** | Gây hiểu nhầm nghiệp vụ, phải làm lại hoặc không viết được test case | NFR viết chung chung (*"nhanh, bảo mật"*); nhầm `Trigger` với `Pre-Condition`; Sequence Flow nét liền xuyên Pool; ghi khách hàng làm `Strategy Owner` |
| **Minor** | Lỗi trình bày, đánh số hoặc định dạng | Đánh số nhánh không nhất quán (`4a`/`5b`); thiếu phiên bản/ngày lập tài liệu |

**Quy tắc kết luận:**
- **ĐẠT (PASS):** `0 Critical` VÀ `<= 2 Major`.
- **CHƯA ĐẠT (FAIL):** `>= 1 Critical` HOẶC `>= 3 Major`.

## 2. Mẫu Bảng Báo cáo Review

```markdown
# BÁO CÁO REVIEW TÀI LIỆU ĐẶC TẢ
- **Tài liệu đã kiểm tra:** <danh sách file>
- **Kết luận:** **ĐẠT / CHƯA ĐẠT** (`Critical: X | Major: Y | Minor: Z`)

## Tóm tắt Truy vết (Traceability)
- Tổng số `FR-xx` khai báo: ...
- Đã ánh xạ sang `UC-xx` / `US-xx`: ...
- `FR-xx` mồ côi (chưa có UC/US): ...
- Số mục `[CẦN XÁC NHẬN]` còn tồn đọng: ...

## Danh sách lỗi chi tiết
| Mã | Tiêu chí | Mức độ | Vị trí | Mô tả lỗi | Đề xuất sửa |
| :-: | :-: | :---: | :--- | :--- | :--- |
| D-01 | `REV-02` | Critical | `brd.md §5` | Thiếu Idempotency Key cho API nộp hồ sơ | Bổ sung `NFR-04` Idempotency Key (TTL 24h) |
```

## 3. Lệnh kiểm chứng truy vết tự động
```bash
python3 scripts/audit_spec_traceability.py path/to/spec-folder/
```
