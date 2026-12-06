# Ví dụ Thực tế: Hệ thống Đặt lịch Khám Trực tuyến Phòng khám Medi (VI)

Thư mục này minh hoạ luồng đầy đủ **Đề bài đầu vào (Input) → Agent Skills → Bộ tài liệu đặc tả kiểm chứng được (Output)** cho hệ thống đặt lịch khám và hồ sơ bệnh án điện tử (Y tế).

## 1. Đề bài Stakeholder đầu vào (Input Prompt)

> "Phòng khám Medi cần xây dựng hệ thống đặt lịch khám trực tuyến cho bệnh nhân (App/Web) và cổng vận hành cho lễ tân/bác sĩ (Ops Portal). Bệnh nhân chọn chuyên khoa, bác sĩ, khung giờ còn trống, đặt cọc giữ chỗ và nhận nhắc lịch; bác sĩ cập nhật hồ sơ khám và đơn thuốc. Cần đảm bảo chống đặt trùng lịch (double-booking), bảo mật thông tin bệnh án nhạy cảm, và xuất đủ bộ BRD, Business Case, Solution Evaluation, ERD, State Machine, UAT."

## 2. Lệnh chạy lại & Kiểm định

```bash
# 1. Sinh blueprint định hướng theo miền Y tế
python3 scripts/itba.py blueprint "dat lich kham phong kham benh an" -p "Medi Clinic Booking"

# 2. Chấm điểm chất lượng & kiểm tra truy vết chéo (RTM)
python3 scripts/itba.py score examples/dat-lich-phong-kham/
python3 scripts/itba.py audit examples/dat-lich-phong-kham/

# 3. Xuất cổng tài liệu HTML offline
python3 scripts/itba.py portal examples/dat-lich-phong-kham/ -o /tmp/medi-portal.html
```

## 3. Bộ tài liệu đầu ra (Generated Outputs)

| Tệp đầu ra | Skill tạo ra | Nội dung chính |
|---|---|---|
| [strategy-analysis.md](./strategy-analysis.md) | `ba-strategy-analysis` | Phân tích hiện trạng/tương lai, BACCM & mục tiêu chuyển đổi |
| [business-case.md](./business-case.md) | `ba-business-case-value` | Phân tích ROI, TCO, phương án Build vs. Buy |
| [brd.md](./brd.md) | `ba-brd-writer` | Mục tiêu, luật nghiệp vụ, danh sách chức năng MoSCoW & NFR lượng hoá |
| [erd.puml](./erd.puml) | `ba-erd-data-model` | Mô hình dữ liệu 3NF Crow's Foot |
| [lifecycle.puml](./lifecycle.puml) | `ba-uml-state-activity` | Vòng đời trạng thái lịch hẹn khám |
| [solution-evaluation.md](./solution-evaluation.md) | `ba-solution-evaluation` | Đánh giá hiệu quả giải pháp sau triển khai |
| [uat-cases.md](./uat-cases.md) | `ba-uat-test-suite` | Bộ kịch bản nghiệm thu UAT |
| [wireframe.html](./wireframe.html) | `ba-screen-ui-spec` | Wireframe HTML tương tác 5 trạng thái |
