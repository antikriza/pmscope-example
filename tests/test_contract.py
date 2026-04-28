"""Contract tests using pmscope.testing helpers (Phase 5 P3 SDK)."""
import pytest
import yaml

from pmscope.testing import (
    assert_health_response_shape,
    assert_module_manifest_valid,
    assert_watchlist_response_shape,
)


@pytest.mark.asyncio
async def test_health_shape(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert_health_response_shape(resp.json())


@pytest.mark.asyncio
async def test_watchlist_scan_shape(client):
    resp = await client.post(
        "/api/v1/watchlist/scan",
        json={"entity_type": "username", "entity_value": "testuser"},
    )
    assert resp.status_code == 200
    assert_watchlist_response_shape(resp.json())


@pytest.mark.asyncio
async def test_watchlist_scan_echoes_input(client):
    resp = await client.post(
        "/api/v1/watchlist/scan",
        json={"entity_type": "email", "entity_value": "x@y.z"},
    )
    body = resp.json()
    assert body["entities"][0]["value"] == "x@y.z"
    assert body["entities"][0]["type"] == "email"
    assert body["metadata"]["source_tool"] == "pmscope-example"


def test_local_manifest_valid():
    with open("pmscope-module.yaml") as f:
        manifest = assert_module_manifest_valid(yaml.safe_load(f))
    assert manifest.name == "pmscope-example"
    assert manifest.build_context == "./"  # local dev variant
