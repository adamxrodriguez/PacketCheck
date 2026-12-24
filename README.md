# PacketCheck

PacketCheck is a learning project for reviewing fictional healthcare-style document packets. Its first capability compares service dates and reports a conflict with the document IDs and values that support it.

**Status:** early local prototype. It accepts structured JSON; it does not yet read PDFs, use AI, or make clinical decisions. All example data is fictional.

```mermaid
flowchart LR
    A[Synthetic JSON packet] --> B[Validate input]
    B --> C[Compare service dates]
    C --> D[Conflict and source evidence]
```

## Try it

Requires Python 3.10 or newer and no third-party packages.

```sh
python3 packetcheck.py examples/conflicting-packet.json
python3 -m unittest discover -s tests -v
```

The example reports two distinct dates, with their source document IDs. Matching dates or fewer than two available dates produce no conflict. Missing dates are ignored, not inferred.

## Why start with a rule?

A deterministic baseline gives us a known behavior to test before introducing model-generated extraction. Later, an extraction system could supply the same structured input, allowing us to evaluate extraction separately from comparison. A date mismatch is a review flag, not proof that either document is wrong.

## Learning roadmap

1. Compare explicit values and retain evidence (current milestone).
2. Add more synthetic cases and missing-information reporting.
3. Explore document extraction and measure its errors against labeled examples.
4. Evaluate evidence-grounded AI assistance and appropriate abstention.

Future capabilities are ideas, not implemented features. Never use real patient information with this prototype.
