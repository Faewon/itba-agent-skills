# Khung Phân loại Yêu cầu Thay đổi (`CR-xx`) & Đánh giá Tác động Lan truyền 6 Tầng

## 1. Cổng Phân loại Đầu vào: Lỗi Phần mềm (`Bug`) hay Yêu cầu Thay đổi (`CR-xx`)?

| Dấu hiệu nhận diện | Phân loại đúng | Luồng xử lý chuẩn |
| :--- | :---: | :--- |
| Phần mềm chạy **sai khác** so với quy tắc đã viết tường minh trong `BRD/SRS v1.0` đã ký | **Lỗi (`Bug`)** | Đội dự án sửa miễn phí trong phạm vi cam kết chất lượng. |
| Tài liệu đã ký chưa đề cập trường hợp mới, hoặc nghiệp vụ muốn **đổi công thức / thêm luồng** khác với bản đã chốt | **Yêu cầu Thay đổi (`CR-xx`)** | Phân tích tác động 6 tầng → trình Hội đồng CCB (`Phê duyệt / Hoãn / Từ chối`). |
| Cơ quan quản lý (NHNN, Bộ Tài chính) ban hành quy định mới bắt buộc áp dụng trước ngày hiệu lực | **`CR-xx` Pháp lý (`Must`)** | Trình CCB khẩn để bổ sung nguồn lực hoặc cắt giảm/lùi các tính năng `Could/Should` khác. |

---

## 2. Các Hệ số Nhân Chi phí Ẩn Theo Thời điểm Phát sinh Thay đổi

Cùng một thay đổi tốn chi phí **1x ở giai đoạn Khảo sát**, **3–5x khi đang Code**, và **10–15x khi đang UAT / đã Go-Live**:

1. **Hệ số Backfill Dữ liệu Cũ (Tầng 4):** Thêm cột `NOT NULL` khi bảng đã có `500.000` bản ghi buộc phải viết kịch bản gán giá trị mặc định hoặc cho phép `NULL` kèm nhánh xử lý kép trong code.
2. **Hệ số Tương thích Ngược Mobile App (Tầng 5):** Người dùng iOS/Android không cập nhật App ngay lập tức — nếu sửa trường JSON thành bắt buộc mà không tách `/api/v2/`, toàn bộ bản App cũ sẽ văng lỗi `400`!
3. **Hệ số Bản ghi Đang Treo Giữa Chừng (Tầng 2 & 4):** Đổi tên hoặc xóa một trạng thái trong State Machine sẽ làm kẹt cứng các hồ sơ đang nằm ở đúng trạng thái đó lúc triển khai.
4. **Hệ số Hồi quy UAT (Tầng 6):** Đổi công thức phí hoặc ma trận phân quyền RBAC làm mất hiệu lực các kịch bản `TC-xx` đã ký đạt trước đó, bắt buộc cộng thêm thời gian kiểm thử hồi quy.
