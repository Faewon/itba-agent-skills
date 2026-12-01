import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from audit_spec_traceability import audit_traceability, collect_md_files  # noqa: E402
from validate_drawio_xml import validate_drawio_xml_text  # noqa: E402
from validate_state_puml import audit_state_puml_text  # noqa: E402


class TestStatePumlAuditor(unittest.TestCase):
    def test_valid_ekyc_state_machine_passes(self) -> None:
        puml = """
        @startuml
        [*] --> Draft : start
        Draft --> PendingOTP : submit_phone
        PendingOTP --> Expired : timeout
        PendingOTP --> PendingOpsReview : otp_ok
        PendingOpsReview --> Active : approve
        PendingOpsReview --> Rejected : reject
        Active --> [*]
        Rejected --> [*]
        Expired --> [*]
        @enduml
        """
        self.assertEqual(audit_state_puml_text(puml), [])

    def test_catches_dead_end_and_unreachable_states(self) -> None:
        puml = """
        @startuml
        [*] --> Draft
        Draft --> DeadEndState
        Draft --> Done
        OrphanState --> Done
        Done --> [*]
        @enduml
        """
        errs = audit_state_puml_text(puml)
        joined = "\n".join(errs)
        self.assertIn("Unreachable", joined)
        self.assertIn("OrphanState", joined)
        self.assertIn("Dead-end", joined)
        self.assertIn("DeadEndState", joined)


class TestDrawioXmlValidator(unittest.TestCase):
    def test_valid_drawio_passes(self) -> None:
        xml = """
        <mxfile host="app.diagrams.net">
          <diagram id="d1" name="Main">
            <mxGraphModel>
              <root>
                <mxCell id="0" />
                <mxCell id="1" parent="0" />
                <mxCell id="n1" value="Start" vertex="1" parent="1">
                  <mxGeometry x="40" y="40" width="60" height="40" as="geometry" />
                </mxCell>
                <mxCell id="n2" value="End" vertex="1" parent="1">
                  <mxGeometry x="160" y="40" width="60" height="40" as="geometry" />
                </mxCell>
                <mxCell id="e1" edge="1" parent="1" source="n1" target="n2">
                  <mxGeometry relative="1" as="geometry" />
                </mxCell>
              </root>
            </mxGraphModel>
          </diagram>
        </mxfile>
        """
        self.assertEqual(validate_drawio_xml_text(xml), [])

    def test_catches_dangling_edge_and_missing_geometry(self) -> None:
        xml = """
        <mxfile host="app.diagrams.net">
          <diagram id="d1" name="Broken">
            <mxGraphModel>
              <root>
                <mxCell id="0" />
                <mxCell id="1" parent="0" />
                <mxCell id="n1" value="NoGeom" vertex="1" parent="1" />
                <mxCell id="e1" edge="1" parent="1" source="n1" target="missing_node" />
              </root>
            </mxGraphModel>
          </diagram>
        </mxfile>
        """
        errs = validate_drawio_xml_text(xml)
        joined = "\n".join(errs)
        self.assertIn("missing '<mxGeometry>'", joined)
        self.assertIn("non-existent target='missing_node'", joined)


class TestEndToEndShowcaseAndTraceability(unittest.TestCase):
    def test_ekyc_showcase_passes_all_three_auditors(self) -> None:
        showcase = ROOT / "examples" / "ekyc-onboarding"
        puml_errs = audit_state_puml_text((showcase / "lifecycle.puml").read_text(encoding="utf-8"))
        self.assertEqual(puml_errs, [])

        xml_errs = validate_drawio_xml_text((showcase / "process.drawio").read_text(encoding="utf-8"))
        self.assertEqual(xml_errs, [])

        md_files = collect_md_files([str(showcase)])
        summary, trace_errs = audit_traceability(md_files, allow_tbc=False)
        self.assertEqual(trace_errs, [])
        self.assertEqual(summary["orphan_fr"], [])
        self.assertEqual(summary["tbc_count"], 0)


if __name__ == "__main__":
    unittest.main()
