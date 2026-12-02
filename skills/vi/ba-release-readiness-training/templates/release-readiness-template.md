# Kế hoạch Sẵn sàng Go-Live, SOP, Đào tạo & Hypercare

## 1. Checklist Sẵn sàng Vận hành (`ORR-xx`)
| Mã ORR | Trụ cột | Tiêu chí Xác minh | Phụ trách | Trạng thái |
| :-: | :--- | :--- | :--- | :-: |
| `ORR-01` | Giám sát & Cảnh báo | Dashboard APM, cảnh báo `5xx > 1%` & WORM Audit Log đã chạy trên Prod | SRE Lead | Sẵn sàng |
| `ORR-02` | Bảo mật & RBAC | Phân quyền Maker-Checker trên Prod theo nguyên tắc tối thiểu | SecOps | Sẵn sàng |
| `ORR-03` | Hỗ trợ & SOP | Ban hành runbook L1/L2/L3 và đào tạo `100%` nhân sự Ops | Ops Lead | Sẵn sàng |

## 2. Kế hoạch Triển khai Từng phần (Canary), Feature Flag & Kill-Switch
- **Giai đoạn 1 (Canary `5%`):** Thí điểm nội bộ `24 giờ` qua Feature Flag `release_v1_flag`.
- **Giai đoạn 2 (`25%` -> `100%`):** Mở rộng khi lỗi `< 0.5%` và `p95 < 1.0s`.
- **Ngưỡng Kill-Switch:** Tắt cờ trong `< 2 phút` nếu `5xx > 1%` hoặc lỗi thanh toán `> 2%`.

## 3. Kế hoạch SOP & Đào tạo Người dùng theo Vai trò
| Vai trò | Tài liệu SOP | Hình thức Đào tạo | Tiêu chí Đạt |
| :--- | :--- | :--- | :-: |
| L1 Help Desk | `SOP-L1-Triage.md` | Thực hành sandbox (`2 giờ`) | `100%` đạt bài kiểm tra |
| Nhân viên Vận hành Ops | `SOP-Ops-Approval.md` | Diễn tập UAT (`3 giờ`) | `100%` được cấp chứng nhận |

## 4. Ma trận Trực chiến Hypercare & Leo thang L1/L2/L3 (`14 Ngày`)
| Mức độ | SLA Phản hồi | Mục tiêu Khắc phục | Luồng Leo thang |
| :-: | :-: | :-: | :--- |
| `P1` Nghiêm trọng | `<= 15 phút` | `<= 2 giờ` | L1 -> L2 -> L3 Engineering + Incident Commander |
| `P2` Cao | `<= 30 phút` | `<= 8 giờ` | L1 -> L2 App Support -> L3 |
| `P3` Trung bình | `<= 4 giờ` | `<= 2 ngày làm việc` | L1 -> L2 Queue |

## 5. Phê duyệt Go / No-Go (Sign-Off)
| Vai trò | Người Phê duyệt | Quyết định | Ngày ký |
| :--- | :--- | :-: | :-: |
| Giám đốc Sản phẩm | Head of Digital | GO | 2026-12-01 |
| Lãnh đạo Kỹ thuật & SRE | VP Engineering | GO | 2026-12-01 |
