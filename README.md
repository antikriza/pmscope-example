# pmscope-example

PM-SCOPE Phase 5 pilot module — a **dummy fixture responder** that proves the full Phase 5 SDK contract end-to-end (fork repo → ship Docker image → manifest PR → user runs `/example` → dummy fixture response → audit row in PM-SCOPE core).

This module returns canned, valid-shaped responses for any `/api/v1/watchlist/scan` request. Real OSINT modules follow this same pattern in Phase 6+.

See PM-SCOPE main repo's `docs/MODULE-DEVELOPMENT.md` for the full fork-to-pilot workflow.

## Purpose

- Pilot module for the Phase 5 P3 module SDK (`pmscope-sdk`)
- Returns fixture responses — not a real OSINT integration
- Validates: SDK install, manifest schema, build_wrapper_app factory, contract test helpers, GHCR Docker image distribution, registry merge via `modules.d/*.yaml`

## Quickstart

```bash
make dev       # Build + run locally on port 8000
make test      # Install [testing] extras + run pytest
make build     # Build Docker image only
```

## Build & Push to GHCR

```bash
make image VERSION=0.1.0
# Captures the digest from `docker inspect ... RepoDigests[0]` for manifest pinning.
```

## Tag-triggered CI

```bash
git tag v0.1.0
git push origin v0.1.0
# .github/workflows/release.yml builds + pushes ghcr.io/antikriza/pmscope-example:0.1.0 + :latest
# The published image digest is uploaded as the `digest-0.1.0` workflow artifact.
```

## GHCR Visibility (one-time UI step per D-21)

After the first image push, visit:

```
https://github.com/users/antikriza/packages/container/pmscope-example/settings
```

Under **Danger Zone**, click **Change visibility → Public → confirm**. This lets the PM-SCOPE VPS pull without `docker login`.

## Files

- `src/main.py` — entry point (calls `build_wrapper_app`)
- `src/runner.py` — `dummy_handler()` returns the fixture response
- `pmscope-module.yaml` — local-dev manifest (`build_context: ./`)
- `tests/test_contract.py` — uses `pmscope.testing.assert_*` helpers
- `Dockerfile` — `python:3.11-alpine` + uvicorn on port 8000
- `Makefile` — `dev`, `test`, `build`, `image`, `lint`
- `.github/workflows/ci.yml` — push/PR tests + lint
- `.github/workflows/release.yml` — tag-triggered GHCR build & push

## Org Migration TODO (D-22)

If a `pm-scope` GitHub org is created later, search-and-replace `antikriza` → `pm-scope` across this repo, the `Makefile`, the GHCR workflow, the PM-SCOPE main repo's `services/api/src/registry/modules.d/example.yaml`, and the compose files.
