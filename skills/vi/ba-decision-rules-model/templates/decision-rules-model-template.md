# Đặc tả Luật Nghiệp vụ, Bảng Quyết định DMN & Luồng Dữ liệu (DFD)

- **Tên dự án:** `<Tên dự án>`
- **Phiên bản:** `v1.0`

---

## 1. Danh mục Luật Nghiệp vụ (BABOK 10.9 — Định nghĩa vs. Hành vi)

| Mã luật | Loại luật | Nội dung luật nghiệp vụ | Điểm kiểm soát |
| :-: | :---: | :--- | :--- |
| `BR-01` | Định nghĩa | **Tuổi người đăng ký** là số năm tròn tính từ ngày sinh đến ngày nộp hồ sơ theo giờ UTC. | Bộ tính toán lõi |
| `BR-02` | Hành vi | Hồ sơ có **Tuổi < 18** hoặc **Khớp danh sách đen = True** phải bị tự động từ chối (`ERR_ELIGIBILITY`). | `API-01` / `SYS-01` |

---

## 2. Bảng Quyết định DMN — `DMN-01`: Phân luồng Hồ sơ eKYC (BABOK 10.17)

- **Chính sách khớp (Hit Policy):** `First`

| Luật # | Đầu vào: Tuổi | Đầu vào: Danh sách đen | Đầu vào: Điểm Liveness | Đầu ra: Quyết định | Đầu ra: Mã lý do |
| :-: | :---: | :---: | :---: | :---: | :---: |
| `1` | `< 18` | `-` | `-` | `AUTO_REJECT` | `ERR_UNDERAGE_BR01` |
| `2` | `>= 18` | `True` | `-` | `AUTO_REJECT` | `ERR_SANCTIONS_HIT` |
| `3` | `>= 18` | `False` | `>= 0.85` | `AUTO_APPROVE` | `OK_STP` |
| `4` | `>= 18` | `False` | `[0.70 .. 0.84]` | `MANUAL_REVIEW` | `REV_GRAY_ZONE` |
| `5` | `>= 18` | `False` | `< 0.70` | `AUTO_REJECT` | `ERR_LIVENESS_LOW` |

---

## 3. Sơ đồ Luồng Dữ liệu (DFD Mức 0) & Mô hình Khái niệm (BABOK 10.11 & 10.13)
- **Tác nhân ngoài (External):** Khách hàng, Đối tác OCR/Liveness, Hệ thống Danh sách đen.
- **Tiến trình (Process):** `P1.0 Tiếp nhận & Xác thực`, `P2.0 Phân luồng DMN`, `P3.0 Phê duyệt 4 mắt`.
- **Kho dữ liệu (Data Store):** `D1 Hồ sơ Khách hàng`, `D2 Đơn đăng ký`, `D3 Nhật ký Kiểm toán`.
- **Luồng dữ liệu (Data Flow):** Khách hàng -> `P1.0` -> Đối tác OCR -> `P2.0` -> `D2` -> `P3.0` -> `D3`.
