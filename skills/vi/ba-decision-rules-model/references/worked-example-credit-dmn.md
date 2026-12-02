# Ví dụ thực tế: Bảng Quyết định Phân luồng eKYC (`DMN-01`)

- Hit Policy `First`: Dưới 18 tuổi -> `AUTO_REJECT`; Trùng danh sách đen -> `AUTO_REJECT`; Liveness >= 0.85 -> `AUTO_APPROVE`; 0.70–0.84 -> `MANUAL_REVIEW`; < 0.70 -> `AUTO_REJECT`.
