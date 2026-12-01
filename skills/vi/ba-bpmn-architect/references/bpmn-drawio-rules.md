# Tài liệu tham chiếu: Quy chuẩn BPMN 2.0 & XML Draw.io (`mxGraphModel`)

## 1. Các quy tắc cốt lõi của BPMN 2.0

| Thành phần | Cách dùng chuẩn | Lỗi hay gặp |
| :--- | :--- | :--- |
| **White-box Pool** | Hệ thống/đơn vị nội bộ, hiển thị đầy đủ Lane & Task | Vẽ bước nội bộ của đối tác ngoài vào Pool của mình |
| **Black-box Pool** | Đối tác/hệ thống ngoài (thu gọn thành 1 hộp có tên) | Để trơ trọi không nối Message Flow |
| **Sequence Flow (Nét liền)** | Nối các bước **trong cùng 1 Pool** | Kéo nét liền vượt ranh giới sang Pool khác |
| **Message Flow (Nét đứt)** | Trao đổi thông điệp/API **giữa 2 Pool khác nhau** | Dùng nét đứt giữa 2 Lane trong cùng 1 Pool |
| **Transaction Subprocess** | Cụm giao dịch *All-or-Nothing* có cơ chế hoàn tác (rollback) | Mô tả giao dịch tài chính nhưng thiếu nhánh hoàn tác khi lỗi |
| **Gateway (`XOR`, `AND`)** | Mở/đóng cân đối; ghi rõ nhãn điều kiện trên mọi nhánh `XOR` | Mở nhánh `AND` nhưng không gộp gây kẹt luồng |

## 2. Khung XML Draw.io chuẩn (`mxGraphModel`)

```xml
<mxfile host="app.diagrams.net" version="24.0.0">
  <diagram id="bpmn-main" name="Quy trinh BPMN">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" page="1" pageWidth="1400" pageHeight="900">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="start_1" value="Bắt đầu" style="ellipse;whiteSpace=wrap;html=1;fillColor=#ECFDF5;strokeColor=#059669;" vertex="1" parent="1">
          <mxGeometry x="80" y="160" width="50" height="50" as="geometry" />
        </mxCell>
        <mxCell id="task_1" value="Nộp hồ sơ eKYC" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#0F172A;" vertex="1" parent="1">
          <mxGeometry x="190" y="155" width="140" height="60" as="geometry" />
        </mxCell>
        <mxCell id="flow_1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;" edge="1" parent="1" source="start_1" target="task_1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

## 3. Lệnh kiểm chứng XML
```bash
python3 ./scripts/validate_drawio_xml.py path/to/process.drawio
```
