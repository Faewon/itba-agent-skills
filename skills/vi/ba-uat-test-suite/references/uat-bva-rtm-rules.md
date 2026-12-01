# Quy chuẩn Thiết kế UAT: Độ phủ 6 Nhóm Rủi ro, Phân tích Giá trị Biên (BVA), RTM & SLA Xử lý Lỗi

## 1. Ma trận Độ phủ 6 Nhóm Kịch bản UAT

| Nhóm kiểm thử | Mục đích Chứng minh | Nguyên tắc Thiết kế Bắt buộc |
| :--- | :--- | :--- |
| **1. Luồng chính (Happy Path)** | Dòng chảy giá trị cốt lõi hoạt động trơn tru đầu-cuối | Kiểm tra đủ cả thông báo UI, trạng thái CSDL và bút toán Core/Audit. |
| **2. Luồng thay thế (Alternative)** | Các nhánh rẽ hợp lệ vẫn về đích thành công | Ví dụ: hồ sơ điểm khớp vùng xám chuyển sang Ops Portal thẩm định 4 mắt. |
| **3. Tiêu cực / Ngoại lệ (Negative)** | Dữ liệu sai hoặc lỗi đối tác được chặn an toàn | Nhập sai OTP, token hết hạn, đối tác OCR timeout `504` chuyển hàng đợi an toàn (`0` bản ghi dở dang). |
| **4. Giá trị biên (Boundary — BVA)** | Bắt lỗi sai dấu so sánh (`<` thay vì `<=`) | Luôn kiểm tra cặp sát biên `(min - 1, min)` và `(max, max + 1)` cho tuổi, hạn mức tiền, số lần thử. |
| **5. Phân quyền RBAC & 4 mắt (SoD)** | Đúng ranh giới quyền hạn & chống gian lận nội bộ | Role chỉ xem không sửa được (`403`); Maker không thể tự bấm `Approve` hồ sơ do chính mình `Verify` (`403`). |
| **6. Đồng thời / Chống trùng (Concurrency)** | Chống trừ tiền đúp hoặc mở trùng tài khoản khi bấm đúp | Bấm liên tiếp 2 lần hoặc gửi song song 2 request mang cùng `Idempotency-Key`. |

---

## 2. Công thức Bắt Điểm Biên (BVA) Điển hình trong Tài chính – Ngân hàng

- **Luật Độ tuổi (`>= 18` tuổi tính tại ngày nộp `2026-06-01`):**
  - Ngày sinh `2008-06-02` (`17 tuổi 364 ngày` → **Từ chối `422`**)
  - Ngày sinh `2008-06-01` (`Đúng tròn 18 tuổi 0 ngày` → **Chấp nhận**)
- **Hạn mức Chuyển tiền (`10.000 VND .. 50.000.000 VND / ngày`):**
  - `9.999 VND` (**Từ chối**) · `10.000 VND` (**Chấp nhận**) · `50.000.000 VND` (**Chấp nhận**) · `50.000.001 VND` (**Từ chối** — đồng thời kiểm tra tổng cộng dồn nhiều lệnh trong ngày vượt `50.000.000`!).
- **Khóa nhập sai OTP (`Tối đa 3 lần sai liên tiếp`):**
  - Sai lần 1 & 2 (**Vẫn cho nhập lại**) · Sai lần 3 (**Khóa ngay 15 phút**) · Thử lại ở phút thứ `14:50` (**Vẫn chặn**) · Thử lại ở phút `15:01` (**Mở khóa**).

---

## 3. Phân loại Mức độ Nghiêm trọng Lỗi UAT & Điều kiện Đóng UAT

| Mức độ | Định nghĩa | SLA Sửa lỗi | Điều kiện Ký Nghiệm thu Go-Live |
| :---: | :--- | :---: | :--- |
| **`Critical (Sev-1)`** | Lệch tiền/trừ đúp, lộ lọt PII, lọt chốt chặn 4 mắt SoD, treo luồng chính | `< 4 giờ` | **Bắt buộc = `0` lỗi mở** |
| **`Major (Sev-2)`** | Hỏng chức năng `Must-Have` `FR-xx` hoặc sai luật `BR-xx` không có cách lách tạm | `< 24 giờ` | **Bắt buộc = `0` lỗi mở** |
| **`Minor (Sev-3)`** | Lệch giao diện nhỏ, câu chữ chưa mượt nhưng không sai nghiệp vụ | Bản vá kế tiếp | Cho phép (`<= 5` lỗi có ghi nhận Known Issues) |
