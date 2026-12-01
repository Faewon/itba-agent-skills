# Tài liệu tham chiếu: Stakeholder Register 10 cột & Ma trận Power – Interest

## 1. Cấu trúc 10 cột chuẩn (`Stakeholder Register`)

| # | Tên cột | Quy tắc điền chuẩn |
| :-: | :--- | :--- |
| 1 | **STT** | Số thứ tự tăng dần (`1, 2, 3...`) |
| 2 | **Tên** | Tên cá nhân cụ thể. Nếu chưa rõ tên cá nhân ở giai đoạn đầu → ghi `[CẦN XÁC NHẬN]` hoặc bỏ trống cột này |
| 3 | **Vai trò** | Chức danh / vai trò trong dự án (VD: *Sponsor, Product Owner, Giao dịch viên, Trưởng phòng IT*) |
| 4 | **Phân loại** | `Key` / `Primary` / `Secondary` (hoặc `Nội bộ` / `Bên ngoài`) |
| 5 | **Nhu cầu** | Kỳ vọng, pain-point hoặc mục tiêu chính của họ với hệ thống mới |
| 6 | **Mức độ ảnh hưởng (Power)** | `Cao` / `Trung bình` / `Thấp` |
| 7 | **Mức độ quan tâm (Interest)** | `Cao` / `Trung bình` / `Thấp` |
| 8 | **Chiến lược quản lý** | Cách tiếp cận theo ô Power–Interest; có thể ghi thêm đặc thù giao tiếp (VD: thích báo cáo 1 trang, cần demo trực quan) |
| 9 | **Tần suất trao đổi** | VD: *Hàng tuần*, *2 tuần/lần*, *Khi có thay đổi lớn*, hoặc **"Khi nào có nhu cầu"** (với IT/Hạ tầng) |
| 10 | **Người thực thi chiến lược** | **CHỈ ghi thành viên team dự án** (`PM`, `BA`, `Tech Lead`). Tuyệt đối không ghi phía khách hàng |

## 2. Chiến lược 4 nhóm Power – Interest

| Nhóm | Vai trò điển hình | Chiến lược hành động | Bẫy cần tránh |
| :--- | :--- | :--- | :--- |
| **High Power – High Interest** | PO, Giám đốc khối nghiệp vụ, Trưởng phòng trực tiếp | Mời họp *Elicitation* thường xuyên; cập nhật sát tiến độ; xin **duyệt trước** mọi thay đổi quan trọng | Tự ý sửa scope/luồng mà không xin sign-off |
| **High Power – Low Interest** | Ban Giám đốc, Sponsor | Báo cáo ngắn gọn mức *high-level* định kỳ; chỉ escalate khi có rào cản về ngân sách/chính sách | Kéo họ vào họp chi tiết từng màn hình làm mất thời gian |
| **Low Power – High Interest** | Nhân viên vận hành, GDV quầy, CSKH | Khảo sát chi tiết để nắm *edge-case* thực tế; thống nhất giải pháp trước khi trình lãnh đạo | Bỏ qua họ dẫn đến hệ thống khó dùng, bị phản đối khi Go-live |
| **Low Power – Low Interest** | Bộ phận phụ trợ ít liên quan trực tiếp | Gửi thông báo định kỳ mức tối thiểu khi cần | Bỏ quên hoàn toàn khiến họ thành "ngòi nổ" cản trở lúc triển khai |

## 3. Checklist rà soát Scope (App vs. Ops Portal)
- [ ] Đã tách rõ người dùng bên ngoài (**Customer App / Web**) với người dùng nội bộ (**Ops Portal / Admin**)?
- [ ] Các luồng xử lý ngoại lệ / duyệt tay (*Verify → Approve*) đã được đặt về đúng **Ops Portal** chưa?
- [ ] Đã liệt kê rõ **Out-of-Scope** (những thứ dễ gây hiểu nhầm sẽ làm nhưng thực tế để Phase 2)?
