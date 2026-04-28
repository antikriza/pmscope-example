"""Env-driven settings (placeholder for Phase 6+ when modules need config)."""
import os

INTERNAL_SERVICE_TOKEN = os.getenv("INTERNAL_SERVICE_TOKEN", "")
REDIS_URL = os.getenv("REDIS_URL", "")  # not used by dummy
