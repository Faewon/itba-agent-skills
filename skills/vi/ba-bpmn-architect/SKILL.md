---
name: ba-bpmn-architect
description: >-
  Kích hoạt khi cần "vẽ BPMN", "BPMN 2. Thiết kế sơ đồ quy trình nghiệp vụ chuẩn BPMN 2.0
  (White-box vs. Black-box Pool, Swimlane, Sequence Flow nét liền vs. Message Flow nét đứt,
  Transaction All-or-Nothing, cân bằng Gateway) và xuất file Draw.io (.drawio mxGraphModel XML)
  chỉnh sửa được, kiểm chứng bằng ./scripts/validate_drawio_xml.py. 0", "quy trình nghiệp vụ",
  "swimlane", "drawio XML".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: process-modeling
  sdlc_phase: phase-2-analysis
---

# BA BPMN 2.0 Architect (Xuất file Draw.io chỉnh sửa được)

## Mục tiêu & Ngữ cảnh
Chuyển mô tả quy trình nghiệp vụ hoặc BRD thành sơ đồ **BPMN 2.0** chuẩn mực, tách bạch White-box vs. Black-box Pool/Lane rõ ràng và xuất file **`.drawio` (`mxGraphModel` XML)** mở chỉnh sửa trực tiếp trên Draw.io hoặc VS Code (`hediet.vscode-drawio`) không lỗi hình học hay mũi tên đứt gãy.

### Bộ tài nguyên đi kèm (4-Pillar Kit)
- **File mẫu Draw.io chỉnh sửa được:** [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio)
- **Quy chuẩn BPMN 2.0 & `mxGraphModel`:** [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md)
- **Script kiểm chứng XML tự động:** [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py)

## Khi nào KHÔNG sử dụng (Negative Routing)
- **KHÔNG dùng** để viết bảng đặc tả yêu cầu nghiệp vụ dạng chữ (`BR-xx`, `FR-xx`, `NFR-xx`) → dùng `ba-brd-writer`.
- **KHÔNG dùng** để lập bảng GAP 5 khía cạnh As-Is/To-Be hoặc phân tích đối tượng OOA → dùng `ba-gap-ooa`.
- **KHÔNG dùng** để viết kịch bản luồng Use Case chi tiết, vẽ UML Sequence hay đặc tả màn hình → dùng `ba-usecase-spec` hoặc `ba-srs-writer`.

## Quy trình thực hiện

1. **Phân tách Pool & Swimlane (White-Box vs. Black-Box):**
   - Dùng **White-Box Pool** chia rõ các Swimlane cho tổ chức/hệ thống mình kiểm soát (VD: `Khách hàng / Mobile App`, `Ops Portal — Verify`, `Ops Portal — Approve`).
   - Dùng **Black-Box Pool** (hình chữ nhật đóng, không vẽ bước nội bộ) cho đối tác/hệ thống bên ngoài (VD: `Đối tác OCR / eKYC`, `Core Banking`, `SMS Gateway`).
   - Ghi chú `[CẦN XÁC NHẬN]` trong phần tóm tắt đi kèm cho mọi điểm chuyển giao hoặc nhánh ngoại lệ chưa rõ.

2. **Mô hình hóa luồng BPMN 2.0 & Transaction:**
   - Bắt đầu bằng Start Event rõ ràng và mọi nhánh phải kết thúc tại End Event có nhãn trạng thái.
   - Dùng **Sequence Flow (nét liền)** chỉ *bên trong cùng một Pool*; dùng **Message Flow (nét đứt, `dashed=1`)** *giữa hai Pool khác nhau*.
   - Bọc các bước tài chính nguyên tử (*All-or-Nothing* như *Trừ tiền + Cấp số TK*) trong **Transaction Subprocess** kèm nhánh hủy/hoàn tác (*Compensation*).
   - Cân bằng cặp Gateway mở/đóng (`XOR`, `AND`) và gắn nhãn điều kiện rõ ràng trên mọi nhánh rẽ `XOR` để không gây kẹt luồng (*deadlock*).

3. **Sinh file `.drawio` (`mxGraphModel`) XML từ [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio):**
   - Bắt buộc có 2 cell gốc `<mxCell id="0"/>` và `<mxCell id="1" parent="0"/>` theo [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md).
   - Mọi `id` phải duy nhất toàn sơ đồ; mọi vertex có đủ `<mxGeometry x="..." y="..." width="..." height="..." as="geometry"/>`; mọi edge có `source` và `target` trỏ tới `id` tồn tại.

4. **Vòng lặp tự kiểm chứng (Self-Healing Validation):**
   - Chạy script kiểm chứng cục bộ ngay trên file `.drawio` vừa sinh:
     ```bash
     python3 ./scripts/validate_drawio_xml.py <output.drawio>
     ```
   - Nếu phát hiện lỗi cú pháp XML, trùng ID, thiếu `<mxGeometry>` hoặc cạnh trỏ sai ID → tự sửa XML và chạy lại `./scripts/validate_drawio_xml.py` cho đến khi exit code bằng `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [drawio-bpmn-styles.json](./assets/drawio-bpmn-styles.json) — Bộ cấu hình style chuẩn Draw.io mxCell cho BPMN 2.0.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG vẽ mũi tên nét liền (Sequence Flow) xuyên qua ranh giới 2 Pool:** Giao tiếp liên Pool bắt buộc dùng **Message Flow nét đứt**.
- **KHÔNG để Gateway song song (`AND`) mở ra mà không có điểm gộp** hoặc để task cụt không nối tới End Event.
- **KHÔNG vẽ chi tiết bước nội bộ trong Black-Box Pool** của đối tác bên ngoài khi không thuộc phạm vi kiểm soát.
- **KHÔNG bàn giao file `.drawio` chưa pass `./scripts/validate_drawio_xml.py`.**
- **KHÔNG tự bịa cơ chế hoàn tác (compensation) hay SLA tích hợp:** Đánh dấu `[CẦN XÁC NHẬN]` cho mọi quy tắc xử lý lỗi chưa chốt.

## Đầu ra chuẩn
1. **Tóm tắt cấu trúc BPMN 2.0** (Pool, Lane, Gateway, Transaction và danh sách `[CẦN XÁC NHẬN]`).
2. **File `.drawio` XML chỉnh sửa được** đã pass [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py).
