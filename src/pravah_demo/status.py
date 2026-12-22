from pravah_demo.identity import PRODUCT_NAME

STATUS_SCHEMA = 1


def health_body() -> bytes:
    return b"ok"


def status_payload(service_commit: str) -> dict[str, object]:
    return {
        "product": PRODUCT_NAME,
        "schema": STATUS_SCHEMA,
        "ok": True,
        "service_commit": service_commit,
    }


def verify_summary(health_ok: bool, status: dict[str, object] | None) -> str:
    if not health_ok:
        return "API health check failed"
    if status is None:
        return "API status endpoint failed"
    if not status.get("ok"):
        return "API reported not ok"
    product = status.get("product")
    if product != PRODUCT_NAME:
        return f"Unexpected product name {product!r}"
    return f"Deployment verified for {PRODUCT_NAME}"