# Tài liệu tham chiếu: Quan hệ Use Case & Mẫu Đặc tả Use Case

## 1. Các cặp khái niệm cốt lõi (Tuyệt đối không nhầm)

| Cặp khái niệm | Bản chất phân biệt | Ví dụ thực tế |
| :--- | :--- | :--- |
| **`Trigger` vs. `Pre-Condition`** | **Trigger** = hành động/sự kiện kích hoạt trực tiếp (gồm cả *cron/batch job*). **Pre-Condition** = trạng thái cần thỏa trước khi chạy. | *Trigger:* Bấm "Chuyển tiền". *Pre-Condition:* Đã đăng nhập, tài khoản `Active`, đủ số dư. |
| **`Alternative Flow` vs. `Exception Flow`** | **Alternative** = nhánh khác nhưng **vẫn thành công**. **Exception** = lỗi/ngoại lệ không đạt kết quả mong muốn. | *Alternative:* Quét mã QR thay vì nhập số tài khoản. *Exception:* Sai OTP, không đủ số dư. |
| **`<<include>>` vs. `<<extend>>` vs. Generalization** | **`<<include>>`** = bắt buộc chạy kèm (`Base ..> Sub`). **`<<extend>>`** = tùy chọn/điều kiện (`Ext ..> Base`). **Generalization** = chọn 1 trong N (`Con --|> Cha`). | *Include:* Thanh toán → Tính thuế. *Extend:* Áp mã giảm giá → Thanh toán. *Generalization:* Thanh toán QR / Thẻ → Thanh toán. |

## 2. Mẫu Bảng Đặc tả Use Case chuẩn

```markdown
### UC-01: <Tên Use Case>
- **Liên kết yêu cầu:** `FR-01`, `BR-01`
- **Primary Actor:** <Tác nhân chính>
- **Secondary Actor(s):** <Hệ thống ngoài / Không có>
- **Trigger:** <Sự kiện / hành động kích hoạt>
- **Pre-Condition:** <Điều kiện tiên quyết trước khi bắt đầu>
- **Post-Condition (Thành công):** <Trạng thái hệ thống sau khi hoàn tất>

#### Main Flow (Luồng chính)
1. Tác nhân ...
2. Hệ thống kiểm tra ...
3. Hệ thống lưu dữ liệu ... và hiển thị thông báo thành công.

#### Alternative Flow (Luồng thay thế — vẫn thành công)
- **2a. <Điều kiện>:** Tác nhân chọn ... → Hệ thống xử lý ... → Quay lại bước 3 Main Flow.

#### Exception Flow (Luồng ngoại lệ — lỗi)
- **2b. <Điều kiện lỗi>:** Hệ thống hiển thị thông báo `"..."` và giữ nguyên màn hình (hoặc kết thúc UC).
```

## 3. Khung PlantUML Use Case chuẩn

```plantuml
@startuml
left to right direction
actor "Khách hàng" as Cust
actor "Hệ thống eKYC" as EKYC <<Secondary>>

rectangle "Mở tài khoản trực tuyến (eKYC)" {
  usecase "UC-01: Nộp hồ sơ\nmở tài khoản" as UC01
  usecase "Xác thực OTP" as UC_OTP
  usecase "Nhập mã giới thiệu" as UC_REF
}

Cust --> UC01
UC01 ..> UC_OTP : <<include>>
UC_REF ..> UC01 : <<extend>>
UC01 --> EKYC
@enduml
```
