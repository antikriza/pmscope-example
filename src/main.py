"""pmscope-example entry point — uses build_wrapper_app from pmscope-sdk."""
from pmscope import build_wrapper_app

from src.runner import dummy_handler

app = build_wrapper_app(
    name="pmscope-example",
    version="0.1.0",
    description="Dummy pilot module — returns fixture responses for contract validation",
    entity_types={"username", "email", "domain", "person", "company", "phone", "ip"},
    redis_url=None,
    watchlist_handler=dummy_handler,
)
