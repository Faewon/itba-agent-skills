# Reference: BPMN 2.0 Notation & Draw.io `mxGraphModel` Rules

## 1. BPMN 2.0 Core Rules

| Element | Correct Usage | Common Error |
| :--- | :--- | :--- |
| **White-box Pool** | Internal organization/system with visible Lanes and Tasks | Showing external vendor's private steps inside our pool |
| **Black-box Pool** | External system/partner collapsed to a single labeled box | Leaving it unconnected without Message Flows |
| **Sequence Flow (Solid)** | Connects tasks/gateways strictly **within the same Pool** | Crossing Pool boundaries with a solid arrow |
| **Message Flow (Dashed)** | Connects elements **across different Pools** (e.g., API call/callback) | Using dashed arrows between two Lanes of the same Pool |
| **Transaction Subprocess** | All-or-Nothing unit (e.g., *Reserve Funds + Issue Account*) with rollback on failure | Modeling financial steps without rollback/compensation |
| **Gateways (`XOR`, `AND`)** | Pair split and merge gateways cleanly; label every outgoing `XOR` branch | Leaving `AND` branches unmerged (token deadlock) |

## 2. Required Draw.io (`mxGraphModel`) XML Skeleton

```xml
<mxfile host="app.diagrams.net" version="24.0.0">
  <diagram id="bpmn-main" name="BPMN Process">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" page="1" pageWidth="1400" pageHeight="900">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="start_1" value="Start" style="ellipse;whiteSpace=wrap;html=1;fillColor=#ECFDF5;strokeColor=#059669;" vertex="1" parent="1">
          <mxGeometry x="80" y="160" width="50" height="50" as="geometry" />
        </mxCell>
        <mxCell id="task_1" value="Submit eKYC" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#0F172A;" vertex="1" parent="1">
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

## 3. Validation Command
```bash
python3 ./scripts/validate_drawio_xml.py path/to/process.drawio
```
