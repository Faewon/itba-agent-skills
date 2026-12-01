# Tài liệu tham chiếu: PlantUML State Diagram & Activity Diagram

## 1. Chuẩn Bảng Chuyển đổi Trạng thái (State Transition Table)

Luôn đính kèm **Bảng Chuyển đổi Trạng thái** đi cùng State Diagram để đội Backend ánh xạ chính xác ràng buộc cột `status` trong DB, điều kiện chốt chặn (*guard*) và tác vụ phụ (*side effect*):

| Trạng thái nguồn | Sự kiện / Trigger | Điều kiện (`[Guard]`) | Hành động hệ thống (Action) | Trạng thái đích |
| :--- | :--- | :--- | :--- | :--- |
| `[*]` | `nop_yeu_cau` | `[du_lieu_hop_le]` | Khởi tạo bản ghi, ghi Audit Log | `Pending` |
| `Pending` | `kiem_tra_tu_dong_dat` | `[diem_rui_ro <= nguong]` | Đẩy vào hàng đợi thẩm định | `UnderReview` |
| `Pending` | `khach_hang_huy` | `[nguoi_thao_tac == chu_ho_so]` | Ghi nhận lịch sử hủy | `Cancelled` |
| `Pending` | `qua_han_bo_sung` | `[qua_24h]` | Gửi thông báo hết hạn hồ sơ | `Expired` |
| `UnderReview` | `yeu_cau_bo_sung_ho_so` | `[so_lan < 3]` | Gửi thông báo yêu cầu bổ sung | `Pending` |
| `UnderReview` | `phe_duyet` | `[maker_checker_hop_le]` | Kích hoạt dịch vụ / tài khoản | `Approved` |
| `UnderReview` | `tu_choi` | `[co_ma_ly_do]` | Gửi thông báo nêu rõ lý do từ chối | `Rejected` |
| `Approved / Rejected / Expired / Cancelled` | `dong_ho_so` | — | Kết thúc vòng đời bản ghi | `[*]` |

## 2. Mẫu State Diagram chuẩn (Vòng đời Mở tài khoản eKYC)

```plantuml
@startuml
hide empty description
[*] --> Draft : khoi_tao_ho_so
Draft --> PendingOTP : gui_sdt [sdt_hop_le]
Draft --> Cancelled : khach_hang_thoat_huy
PendingOTP --> Draft : otp_het_han [so_lan < 3]
PendingOTP --> Expired : qua_so_lan_hoac_qua_han_otp
PendingOTP --> PendingEKYC : xac_thuc_otp_ok
PendingEKYC --> AutoApproved : ocr_va_liveness_dat [diem >= 0.90]
PendingEKYC --> PendingOpsReview : can_hau_kiem [0.70 <= diem < 0.90]
PendingEKYC --> Rejected : trung_danh_sach_den_gian_lan
PendingOpsReview --> Approved : ops_phe_duyet [maker_checker_dat]
PendingOpsReview --> Rejected : ops_tu_choi [co_ly_do]
PendingOpsReview --> Expired : qua_sla_hau_kiem [qua_48h]
AutoApproved --> Active : kich_hoat_tk
Approved --> Active : kich_hoat_tk
Active --> Closed : dong_tai_khoan [so_du == 0]
Closed --> [*]
Rejected --> [*]
Expired --> [*]
Cancelled --> [*]
@enduml
```

### Quy tắc Thiết kế Trạng thái
- **Quy tắc 1 Đối tượng duy nhất:** Xác định đích danh thực thể được mô hình hóa (VD: `HoSoMoTaiKhoan`, `HopDongVay`, `LenhChuyenTien`). Tuyệt đối không trộn trạng thái `DonHang` (`DaThanhToan`, `HoanTien`) với trạng thái `VanDon` (`DangGiao`, `GiaoThatBai`) chung một State Diagram.
- **Đặt tên trạng thái đúng bản chất:** Trạng thái là tính từ/cụm danh từ phản ánh trạng thái lưu trữ bền vững (`Pending`, `UnderReview`, `Approved`, `Expired`), KHÔNG đặt tên theo động từ xử lý tức thời (`Đang gọi API`, `Đang gửi Email`). Các thao tác tức thời đặt sau dấu `/` trên cạnh chuyển tiếp (`Pending --> Approved : phe_duyet / gui_email`).
- **Kiểm tra đủ 3 lối thoát ngoại lệ:** Với mọi trạng thái chờ (`Pending*`, `UnderReview`, `ChoThanhToan`), luôn rà soát đủ 3 nhánh thoát: **Từ chối/Lỗi (`Rejected`)**, **Hết hạn (`Expired`)**, và **Hủy chủ động (`Cancelled`)**.

## 3. Mẫu Activity Diagram chuẩn (Swimlane & 10 ký hiệu cốt lõi)

10 ký hiệu chuẩn UML cần thể hiện rõ trên PlantUML:
1. **Initial Node** (`start`)
2. **Activity Final** (`stop`)
3. **Action** (`:Động từ + Đối tượng;`)
4. **Control Flow** (mũi tên điều khiển tuần tự)
5. **Decision** (`if (Điều kiện?) then (Có) ... else (Không) ... endif`)
6. **Merge** (điểm gộp luồng / `endif`)
7. **Fork** (`fork` — tách xử lý song song)
8. **Join** (`end fork` — đồng bộ chờ các luồng song song hoàn tất)
9. **Swimlane** (`|Tác nhân hoặc Phân hệ|`)
10. **Loop** (`repeat ... repeat while (Điều kiện?) is (Lặp lại)`)

```plantuml
@startuml
|Khách hàng|
start
:Nhập SĐT & yêu cầu OTP;
|Hệ thống|
:Sinh & gửi mã OTP 6 chữ số;
|Khách hàng|
repeat
  :Nhập mã OTP;
|Hệ thống|
repeat while (OTP hợp lệ?) is (Không [lượt < 3 & TTL <= 120s])
if (Xác thực thành công?) then (Có)
  fork
    :Chuyển sang bước chụp CCCD;
  fork again
    :Ghi nhận nhật ký bảo mật (Audit Log);
  end fork
else (Không - quá lượt hoặc hết hạn)
  :Khóa tạm thời 15 phút & thông báo người dùng;
  stop
endif
stop
@enduml
```

## 4. Lệnh Kiểm chứng Đồ thị Trạng thái Tự động

Chạy script kiểm chứng độc lập ngay trong thư mục skill cho mọi file State Diagram `.puml`:

```bash
python3 ./scripts/validate_state_puml.py ./templates/state-template.puml
```
