import unittest

from packetcheck import check_packet


class PacketCheckTests(unittest.TestCase):
    def test_conflict_includes_source_evidence(self):
        packet = {"documents": [{"id": "a", "service_date": "2026-04-10"}, {"id": "b", "service_date": "2026-04-12"}]}
        self.assertEqual(check_packet(packet), [{"type": "service_date_conflict", "evidence": [{"document_id": "a", "service_date": "2026-04-10"}, {"document_id": "b", "service_date": "2026-04-12"}]}])

    def test_matching_and_missing_dates_do_not_create_conflict(self):
        self.assertEqual(check_packet({"documents": [{"id": "a", "service_date": "2026-04-10"}, {"id": "b", "service_date": "2026-04-10"}, {"id": "c"}]}), [])

    def test_invalid_date_and_duplicate_ids_are_rejected(self):
        for documents in ([{"id": "a", "service_date": "2026-02-30"}], [{"id": "a"}, {"id": "a"}]):
            with self.subTest(documents=documents), self.assertRaises(ValueError):
                check_packet({"documents": documents})


if __name__ == "__main__":
    unittest.main()
