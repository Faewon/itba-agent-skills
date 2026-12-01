# Tài liệu tham chiếu: Quan hệ Use Case & Quy tắc Đặc tả 13 Trường

## 1. Các cặp khái niệm cốt lõi (Tuyệt đối không nhầm lẫn)

| Cặp khái niệm | Bản chất phân biệt | Ví dụ thực tế |
| :--- | :--- | :--- |
| **`Trigger` vs. `Pre-Condition`** | **Trigger (Kích hoạt)** = hành động/sự kiện trực tiếp khởi phát Use Case (bao gồm cả lịch chạy *Cron/Batch Job*). **Pre-Condition (Tiền điều kiện)** = trạng thái hệ thống/tác nhân phải thỏa mãn trước đó. | *Trigger:* Khách hàng bấm nút "Chuyển tiền" (hoặc *Cron đối soát 00:00*). *Pre-Condition:* Đã đăng nhập, tài khoản `Active`, đã kích hoạt SmartOTP. |
| **`Alternative Flow` (`4a`) vs. `Exception Flow` (`E1`)** | **Alternative Flow (Luồng thay thế)** = đi nhánh khác mặc định nhưng **vẫn đạt kết quả thành công**. **Exception Flow (Luồng ngoại lệ)** = nhánh lỗi, vi phạm quy tắc hoặc timeout không đạt Happy Path. | *Alternative (`1a`):* Quét mã VietQR thay vì nhập tay số tài khoản. *Exception (`E2`):* Không đủ số dư, OTP hết hạn, cổng NAPAS timeout. |
| **`<<include>>` vs. `<<extend>>` vs. Generalization (`--|>`)** | **`<<include>>`** = hành vi con bắt buộc luôn thực thi (`Base ..> Sub`). **`<<extend>>`** = hành vi tùy chọn/có điều kiện (`Ext ..> Base` — mũi tên hướng **từ Extension về Base**!). **Generalization** = chọn 1 trong N biến thể con (`Con --|> Cha`). | *Include:* Chuyển tiền → Xác thực OTP. *Extend:* Lưu danh bạ thụ hưởng → Chuyển tiền. *Generalization:* Chuyển qua QR / Chuyển qua STK → Chuyển tiền. |

## 2. Danh mục 13 Trường Bắt buộc của Đặc tả Use Case (`UC-xx`)

Mọi bảng đặc tả `UC-xx` chuẩn dự án (xem mẫu đầy đủ tại `templates/usecase-spec-template.md`) phải bao phủ đủ 13 mục:
1. **Mã Use Case (`UC-01`, `UC-02`...)**
2. **Tên Use Case** (Động từ mạnh + Tân ngữ nghiệp vụ, VD: *Chuyển tiền Nhanh Liên ngân hàng 24/7*)
3. **Độ ưu tiên & Tần suất** (MoSCoW + sản lượng ước tính)
4. **Liên kết Yêu cầu** (`FR-xx`, `BR-xx`, `NFR-xx`)
5. **Mô tả Tóm tắt** (1–2 câu nêu mục đích nghiệp vụ)
6. **Tác nhân Chính (Primary Actor)** (Người khởi phát nhận giá trị — đặt bên trái sơ đồ)
7. **Tác nhân Phụ (Secondary Actors)** (Hệ thống/dịch vụ ngoài tham gia phản hồi — đặt bên phải kèm `<<Secondary>>`)
8. **Sự kiện Kích hoạt (Trigger)** (Thao tác UI, sự kiện webhook hoặc bộ lập lịch thời gian)
9. **Tiền điều kiện (Pre-Condition)** (Trạng thái đăng nhập, quyền hạn và trạng thái dữ liệu tiên quyết)
10. **Hậu điều kiện (Post-Condition)** (**Cam kết khi thành công** + **Cam kết tối thiểu khi thất bại/rollback**)
11. **Luồng chính (Main Flow)** (Các bước `1..N` đối đáp rõ ràng giữa Tác nhân và Hệ thống)
12. **Luồng thay thế (Alternative Flow: `1a`, `4a`...)** (Bám theo bước rẽ ở Luồng chính và chỉ rõ bước quay lại)
13. **Luồng ngoại lệ (Exception Flow: `E1`, `E2`...)** (Gắn bước phát sinh lỗi, thông báo hiển thị, quy tắc khóa/rollback và trạng thái dừng)

## 3. Khung PlantUML Use Case chuẩn (Mở tài khoản eKYC)

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Khách hàng" as Cust
actor "Dịch vụ OCR & Liveness" as EKYC <<Secondary>>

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

## 4. Lệnh Kiểm chứng Tự động

Kiểm tra đồng thời file Markdown Đặc tả Use Case và sơ đồ PlantUML:

```bash
python3 ./scripts/validate_usecase_spec.py ./templates/usecase-spec-template.md ./templates/usecase-diagram-template.puml
```
