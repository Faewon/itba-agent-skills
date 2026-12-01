# Tài liệu tham chiếu: PlantUML State Diagram & Activity Diagram

## 1. Mẫu State Diagram chuẩn (Vòng đời Mở tài khoản eKYC)

```plantuml
@startuml
[*] --> Draft : khoi_tao_ho_so
Draft --> PendingOTP : gui_sdt
PendingOTP --> Draft : otp_het_han [so_lan < 3]
PendingOTP --> Expired : qua_han_otp
PendingOTP --> PendingEKYC : xac_thuc_otp_ok
PendingEKYC --> AutoApproved : ocr_va_liveness_dat
PendingEKYC --> PendingOpsReview : can_hau_kiem
PendingOpsReview --> Approved : ops_phe_duyet
PendingOpsReview --> Rejected : ops_tu_choi [co_ly_do]
AutoApproved --> Active : kich_hoat_tk
Approved --> Active : kich_hoat_tk
Active --> [*]
Rejected --> [*]
Expired --> [*]
@enduml
```

## 2. Mẫu Activity Diagram chuẩn (Swimlane & 10 ký hiệu cốt lõi)
10 ký hiệu chuẩn cần thể hiện rõ: (1) Initial `start`, (2) Final `stop`, (3) Action `:Hành động;`, (4) Control Flow, (5) Decision `if/else/endif`, (6) Merge, (7) Fork `fork`, (8) Join `end fork`, (9) Swimlane `|Actor|`, (10) Vòng lặp `repeat / repeat while`.

```plantuml
@startuml
|Khách hàng|
start
:Nhập SĐT & yêu cầu OTP;
|Hệ thống|
:Sinh & gửi mã OTP;
|Khách hàng|
repeat
  :Nhập mã OTP;
|Hệ thống|
repeat while (OTP hợp lệ?) is (Không [lượt < 3])
if (Xác thực thành công?) then (Có)
  :Chuyển sang bước chụp CCCD;
else (Không - quá lượt)
  :Khóa tạm thời & thông báo;
  stop
endif
stop
@enduml
```

## 3. Lệnh kiểm chứng đồ thị trạng thái
```bash
python3 scripts/validate_state_puml.py path/to/lifecycle.puml
```
