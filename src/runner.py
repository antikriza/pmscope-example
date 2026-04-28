"""Dummy handler — returns canned, valid-shaped responses for any input."""
from datetime import datetime, timezone
from uuid import uuid4


async def dummy_handler(entity_type: str, entity_value: str) -> dict:
    """Return a fixture response that satisfies assert_watchlist_response_shape."""
    return {
        "entities": [
            {"type": entity_type, "value": entity_value, "source": "pmscope-example"},
        ],
        "attributes": {"confidence": 0.0, "fixture": True},
        "mentions": [],
        "metadata": {
            "source_tool": "pmscope-example",
            "scan_id": f"dummy-{uuid4().hex[:8]}",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    }
