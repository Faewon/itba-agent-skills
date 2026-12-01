---
name: ba-bpmn-architect
description: >-
  Thiết kế sơ đồ quy trình nghiệp vụ chuẩn BPMN 2.0 (White-box vs. Black-box Pool, Swimlane,
  Sequence Flow vs. Message Flow, Transaction All-or-Nothing, cân bằng Gateway) và xuất file
  Draw.io (.drawio mxGraphModel XML) chỉnh sửa được, kiểm chứng bằng scripts/validate_drawio_xml.py.
  Dùng khi người dùng nói "vẽ BPMN", "BPMN 2.0", "quy trình nghiệp vụ", "swimlane", "drawio".
---

# BA BPMN 2.0 Architect (Xuất file Draw.io chỉnh sửa được)

## Mục tiêu & Ngữ cảnh
Chuyển mô tả quy trình nghiệp vụ hoặc BRD thành sơ đồ **BPMN 2.0** chuẩn mực, tách bạch Pool/Lane rõ ràng và xuất file **`.drawio` (`mxGraphModel` XML)** mở sửa trực tiếp trên Draw.io hoặc VS Code mà không bị lỗi XML hay mũi tên đứt gãy.

Tham khảo quy tắc BPMN 2.0 (White-box/Black-box Pool, Transaction) và khung XML chuẩn tại [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md).

## Quy trình thực hiện

1. **Phân tách Pool & Swimlane (White-box vs. Black-box):**
   - Dùng **White-box Pool** chia rõ Lane cho hệ thống/tổ chức mình kiểm soát (VD: `Khách hàng`, `Mobile App`, `Ops Portal — Verify`, `Ops Portal — Approve`).
   - Dùng **Black-box Pool** (hình chữ nhật đóng, không vẽ bước nội bộ) cho đối tác/hệ thống bên ngoài (VD: `Đối tác OCR/eKYC`, `Core Banking`, `SMS Gateway`).

2. **Mô hình hóa luồng BPMN 2.0 & Transaction:**
   - Bắt đầu bằng Start Event rõ ràng, mọi nhánh phải kết thúc tại End Event.
   - Dùng **Sequence Flow (nét liền)** chỉ *bên trong cùng một Pool*; dùng **Message Flow (nét đứt)** *giữa hai Pool khác nhau*.
   - Bọc các bước tài chính nguyên tử (*All-or-Nothing* như *Trừ tiền + Cấp số TK*) trong **Transaction Subprocess** kèm nhánh hủy/hoàn tác (*Compensation*).
   - Cân bằng cặp Gateway mở/đóng (`XOR`, `AND`) để không gây kẹt luồng (*deadlock*).

3. **Sinh file `.drawio` (`mxGraphModel`) XML hợp lệ:**
   - Bắt buộc có 2 cell gốc `<mxCell id="0"/>` và `<mxCell id="1" parent="0"/>`.
   - Mọi `id` phải duy nhất toàn file; mọi vertex có đủ `<mxGeometry x="..." y="..." width="..." height="..." as="geometry"/>`; mọi edge có `source` và `target` trỏ tới `id` tồn tại.

4. **Vòng lặp tự kiểm chứng (Self-Healing Validation):**
   - Chạy `python3 scripts/validate_drawio_xml.py <file.drawio>`.
   - Nếu script báo lỗi XML, trùng ID, thiếu geometry hoặc cạnh trỏ sai ID → tự sửa và chạy lại đến khi exit code `0`.

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG vẽ mũi tên nét liền (Sequence Flow) xuyên qua ranh giới 2 Pool:** Giao tiếp liên Pool bắt buộc dùng **Message Flow nét đứt**.
- **KHÔNG để Gateway song song (`AND`) mở ra mà không có điểm gộp** hoặc để task cụt không nối tới End Event.
- **KHÔNG vẽ chi tiết bước nội bộ trong Black-box Pool** của đối tác bên ngoài.
- **KHÔNG bàn giao file `.drawio` chưa chạy qua `scripts/validate_drawio_xml.py`.**

## Đầu ra chuẩn
1. **Tóm tắt cấu trúc BPMN 2.0** (Pool, Lane, Gateway, Transaction và mục `[CẦN XÁC NHẬN]`).
2. **File `.drawio` XML chỉnh sửa được** đã pass `scripts/validate_drawio_xml.py`.
