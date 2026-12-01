# Tài liệu tham chiếu: Tiêu chí INVEST, Kỹ thuật Tách Story & Mẫu Giả sử/Khi/Thì

## 1. Bảng Kiểm tra Chất lượng INVEST

| Chữ cái | Tiêu chí | Dấu hiệu cần sửa / tách nhỏ |
| :---: | :--- | :--- |
| **I** | Independent (Độc lập) | Không thể nghiệm thu độc lập nếu chờ story khác chưa xong → cắt lại theo lát cắt dọc |
| **N** | Negotiable (Thương lượng được) | Ép cứng tên bảng/cột DB thay vì mô tả hành vi nghiệp vụ → viết lại tập trung vào giá trị đầu ra |
| **V** | Valuable (Có giá trị) | Không nêu rõ lợi ích `để <giá trị đo được>` cho Khách hàng hoặc Vận hành → gộp phần kỹ thuật ngầm vào lát cắt mang lại giá trị |
| **E** | Estimable (Ước lượng được) | Còn điểm mập mờ hoặc nhãn `[CẦN XÁC NHẬN]` chưa đóng → chốt rõ với PO/Nghiệp vụ trước Sprint Planning |
| **S** | Small (Nhỏ gọn) | Ôm đồng thời cả Mobile App lẫn Ops Portal hoặc vượt quá 5 AC → tách theo 5 kỹ thuật cắt lát dọc bên dưới |
| **T** | Testable (Kiểm thử được) | Dùng từ cảm tính (*nhanh, mượt, thân thiện*) → chuyển sang `Giả sử/Khi/Thì` (hoặc `Given/When/Then`) đo lường được |

## 2. 5 Kỹ thuật Tách nhỏ Story theo Lát cắt Dọc (Tuyệt đối KHÔNG tách ngang FE / BE!)

1. **Tách theo Kênh / Vai trò:** Tách *Khách hàng xác thực OTP trên Mobile App* (`US-01`) khỏi *Chuyên viên hậu kiểm duyệt hồ sơ trên Ops Portal* (`US-02`).
2. **Tách theo Bước Quy trình:** Tách *Chuyển tiền tức thời một lần* khỏi *Đặt lịch chuyển tiền định kỳ tự động*.
3. **Tách theo Biến thể Luật Nghiệp vụ:** Tách *Duyệt tự động hồ sơ điểm OCR cao (`>= 0.90`)* khỏi *Luồng phê duyệt 2 cấp Maker–Checker cho hạn mức VIP*.
4. **Tách theo Phương thức Nhập liệu:** Giao trước *Nhập tay số tài khoản* ở Sprint đầu, sau đó mở rộng *Quét mã VietQR* ở story kế tiếp.
5. **Tách theo Vòng đời Nghiệp vụ:** Tách *Phát hành & Kích hoạt thẻ ảo* khỏi *Khóa thẻ tạm thời / Đổi hạn mức chi tiêu*.

## 3. Ví dụ Mẫu Chuẩn BDD (`US-01`)

```markdown
## US-01: Xác thực số điện thoại bằng OTP khi mở tài khoản eKYC
- **Liên kết yêu cầu:** `FR-01`, `BR-01`, `NFR-07`
- **Story:** Là **Khách hàng cá nhân**, tôi muốn xác thực số điện thoại bằng mã OTP 6 chữ số, để bắt đầu nộp hồ sơ mở tài khoản trực tuyến an toàn.

**Tiêu chí chấp nhận (Acceptance Criteria):**
1. **AC-1 (Happy Path):**
   - **Giả sử** khách hàng nhập số điện thoại hợp lệ chưa đăng ký tài khoản
   - **Khi** khách hàng bấm "Gửi OTP" và nhập đúng mã 6 số trong vòng 120 giây
   - **Thì** hồ sơ chuyển từ trạng thái `Draft` sang `PendingEKYC` và mở màn hình chụp CCCD.
2. **AC-2 (Nhập sai quá số lượt):**
   - **Giả sử** phiên OTP đang có hiệu lực
   - **Khi** khách hàng nhập sai mã OTP 3 lần liên tiếp
   - **Thì** hệ thống khóa thao tác gửi/nhập OTP trong 15 phút và hiển thị `"Bạn đã nhập sai quá số lần quy định. Vui lòng thử lại sau 15 phút."`
3. **AC-3 (OTP hết hạn):**
   - **Giả sử** mã OTP đã quá 120 giây kể từ lúc phát hành
   - **Khi** khách hàng bấm xác nhận
   - **Thì** hệ thống từ chối mã và yêu cầu khách hàng bấm gửi lại OTP mới.
```

## 4. Lệnh Kiểm chứng Backlog Tự động

```bash
python3 ./scripts/validate_user_stories.py ./templates/user-story-backlog-template.md
```
