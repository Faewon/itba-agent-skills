# Tài liệu tham chiếu: Tiêu chí INVEST & Mẫu Given/When/Then

## 1. Bảng kiểm tra chất lượng INVEST

| Chữ cái | Tiêu chí | Dấu hiệu cần sửa / tách nhỏ |
| :---: | :--- | :--- |
| **I** | Independent (Độc lập) | Không thể test riêng nếu story khác chưa xong → tách phụ thuộc rõ ràng |
| **N** | Negotiable (Thương lượng được) | Ép cứng cấu trúc cột DB thay vì mô tả kết quả nghiệp vụ → viết lại theo hành vi |
| **V** | Valuable (Có giá trị) | Không rõ lợi ích `để...` cho Khách hàng hoặc Ops → gộp vào lát cắt có giá trị thật |
| **E** | Estimable (Ước lượng được) | Còn điểm mơ hồ hoặc `[CẦN XÁC NHẬN]` chưa rõ → làm rõ trước khi vào Sprint |
| **S** | Small (Nhỏ gọn) | Ôm cả App và Ops Portal hoặc >5 AC → tách theo bước quy trình hoặc theo kênh |
| **T** | Testable (Kiểm thử được) | Dùng từ cảm tính (*nhanh, đẹp, tiện*) → đổi sang `Given/When/Then` đo được |

## 2. Ví dụ mẫu (`US-01`)

```markdown
### US-01: Xác thực số điện thoại bằng OTP khi mở tài khoản eKYC
- **Liên kết yêu cầu:** `FR-01`, `BR-01`, `NFR-07`
- **Story:** Là **Khách hàng cá nhân**, tôi muốn xác thực số điện thoại bằng mã OTP 6 chữ số, để bắt đầu nộp hồ sơ mở tài khoản trực tuyến an toàn.

**Acceptance Criteria:**
1. **AC-1 (Happy Path):**
   - **Given** khách hàng nhập số điện thoại hợp lệ chưa đăng ký tài khoản
   - **When** khách hàng bấm "Gửi OTP" và nhập đúng mã 6 số trong vòng 120 giây
   - **Then** hồ sơ chuyển từ trạng thái `Draft` sang `PendingEKYC` và mở màn hình chụp CCCD.
2. **AC-2 (Nhập sai quá số lượt):**
   - **Given** phiên OTP đang có hiệu lực
   - **When** khách hàng nhập sai mã OTP 3 lần liên tiếp
   - **Then** hệ thống khóa thao tác gửi/nhập OTP trong 15 phút và hiển thị `"Bạn đã nhập sai quá số lần quy định. Vui lòng thử lại sau 15 phút."`
3. **AC-3 (OTP hết hạn):**
   - **Given** mã OTP đã quá 120 giây kể từ lúc phát hành
   - **When** khách hàng bấm xác nhận
   - **Then** hệ thống từ chối mã và yêu cầu khách hàng bấm gửi lại OTP mới.
```
