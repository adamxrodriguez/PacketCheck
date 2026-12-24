"""Compare explicitly supplied service dates in a fictional document packet."""
import json
import sys
from datetime import date
from pathlib import Path


def check_packet(packet):
    documents = packet.get("documents")
    if not isinstance(documents, list):
        raise ValueError("documents must be a list")
    evidence = []
    seen_ids = set()
    for document in documents:
        if not isinstance(document, dict) or not isinstance(document.get("id"), str) or not document["id"].strip():
            raise ValueError("each document needs a nonempty string id")
        if document["id"] in seen_ids:
            raise ValueError("document IDs must be unique")
        seen_ids.add(document["id"])
        value = document.get("service_date")
        if value is None:
            continue
        if not isinstance(value, str):
            raise ValueError("service_date must be an ISO date or null")
        try:
            parsed = date.fromisoformat(value)
        except ValueError as exc:
            raise ValueError("service_date must be an ISO date or null") from exc
        if parsed.isoformat() != value:
            raise ValueError("service_date must use YYYY-MM-DD")
        evidence.append({"document_id": document["id"], "service_date": value})
    if len({item["service_date"] for item in evidence}) > 1:
        return [{"type": "service_date_conflict", "evidence": evidence}]
    return []


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 packetcheck.py PACKET.json", file=sys.stderr)
        return 2
    try:
        packet = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        if not isinstance(packet, dict):
            raise ValueError("packet must be an object")
        print(json.dumps({"findings": check_packet(packet)}, indent=2))
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
