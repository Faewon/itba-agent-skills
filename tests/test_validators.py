import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from audit_spec_traceability import audit_traceability, collect_md_files  # noqa: E402
from export_office import export_markdown_to_docx, export_tables_to_xlsx  # noqa: E402
from validate_drawio_xml import validate_drawio_xml_text  # noqa: E402
from validate_erd_puml import validate_erd_text  # noqa: E402
from validate_sequence_puml import validate_sequence_text  # noqa: E402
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


class TestErdPumlValidator(unittest.TestCase):
    def test_valid_crows_foot_erd_passes(self) -> None:
        puml = """
        @startuml
        entity "customer" as customer {
          * customer_id : UUID <<PK>>
          --
          * full_name : VARCHAR(120)
        }
        entity "wallet_account" as wallet_account {
          * account_id : UUID <<PK>>
          --
          * customer_id : UUID <<FK>>
          * available_balance : DECIMAL(19,4)
        }
        customer ||--o{ wallet_account : owns
        @enduml
        """
        summary, errs = validate_erd_text(puml)
        self.assertEqual(errs, [])
        self.assertEqual(summary["entity_count"], 2)
        self.assertEqual(summary["relationship_count"], 1)

    def test_catches_missing_pk_many_to_many_and_float_money(self) -> None:
        puml = """
        @startuml
        entity "order_item" as order_item {
          --
          total_amount : FLOAT
        }
        entity "voucher" as voucher {
          * voucher_id : UUID <<PK>>
        }
        order_item }o--o{ voucher : applies
        @enduml
        """
        _, errs = validate_erd_text(puml)
        joined = "\n".join(errs)
        self.assertIn("missing a Primary Key", joined)
        self.assertIn("Many-to-Many", joined)
        self.assertIn("FLOAT/DOUBLE", joined)


class TestSequencePumlValidator(unittest.TestCase):
    def test_valid_sequence_diagram_passes(self) -> None:
        puml = """
        @startuml
        actor User
        control API
        database DB
        User -> API : POST /orders (Idempotency-Key)
        activate API
        alt Valid payload
          API -> DB : Insert order
          DB --> API : 201 Created
        else Invalid payload
          API --> User : 422 Unprocessable
        end
        deactivate API
        @enduml
        """
        summary, errs = validate_sequence_text(puml)
        self.assertEqual(errs, [])
        self.assertGreaterEqual(summary["participant_count"], 3)

    def test_catches_unclosed_alt_and_unmatched_deactivate(self) -> None:
        puml = """
        @startuml
        actor User
        control API
        User -> API : GET /status
        API --> User : 200 OK
        alt MissingEndBlock
          User -> API : Retry
        deactivate API
        @enduml
        """
        _, errs = validate_sequence_text(puml)
        joined = "\n".join(errs)
        self.assertIn("Unclosed 'alt'", joined)
        self.assertIn("deactivate API", joined)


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
    def test_ekyc_showcase_passes_all_five_auditors(self) -> None:
        showcase = ROOT / "examples" / "ekyc-onboarding"

        puml_errs = audit_state_puml_text((showcase / "lifecycle.puml").read_text(encoding="utf-8"))
        self.assertEqual(puml_errs, [])

        _, erd_errs = validate_erd_text((showcase / "erd.puml").read_text(encoding="utf-8"))
        self.assertEqual(erd_errs, [])

        _, seq_errs = validate_sequence_text((showcase / "api-sequence.puml").read_text(encoding="utf-8"))
        self.assertEqual(seq_errs, [])

        xml_errs = validate_drawio_xml_text((showcase / "process.drawio").read_text(encoding="utf-8"))
        self.assertEqual(xml_errs, [])

        md_files = collect_md_files([str(showcase)])
        summary, trace_errs = audit_traceability(md_files, allow_tbc=False, require_tc=True)
        self.assertEqual(trace_errs, [])
        self.assertEqual(summary["orphan_fr"], [])
        self.assertEqual(summary["untested_fr"], [])
        self.assertGreaterEqual(len(summary["found_tc"]), 6)
        self.assertEqual(summary["tbc_count"], 0)

    def test_vietnamese_clinic_showcase_passes_all_auditors(self) -> None:
        clinic = ROOT / "examples" / "dat-lich-phong-kham"
        self.assertEqual(audit_state_puml_text((clinic / "lifecycle.puml").read_text(encoding="utf-8")), [])
        _, erd_errs = validate_erd_text((clinic / "erd.puml").read_text(encoding="utf-8"))
        self.assertEqual(erd_errs, [])
        md_files = collect_md_files([str(clinic)])
        summary, trace_errs = audit_traceability(md_files, allow_tbc=False, require_tc=True)
        self.assertEqual(trace_errs, [])
        self.assertEqual(summary["orphan_fr"], [])
        self.assertEqual(summary["untested_fr"], [])

    def test_office_exporter_generates_valid_ooxml_docx_and_xlsx(self) -> None:
        md_files = collect_md_files([str(ROOT / "examples" / "ekyc-onboarding")])
        with tempfile.TemporaryDirectory() as tmp:
            docx_out = Path(tmp) / "spec.docx"
            xlsx_out = Path(tmp) / "tables.xlsx"
            blocks = export_markdown_to_docx(md_files, docx_out)
            sheets = export_tables_to_xlsx(md_files, xlsx_out)
            self.assertGreater(blocks, 20)
            self.assertGreaterEqual(sheets, 5)
            for archive in (docx_out, xlsx_out):
                with zipfile.ZipFile(archive) as zf:
                    for name in zf.namelist():
                        if name.endswith((".xml", ".rels")):
                            ET.fromstring(zf.read(name))


if __name__ == "__main__":
    unittest.main()
