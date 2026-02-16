from typing import Dict
from mog.util.output import MogError
from mog.util.agent import ctx

from mog.graph.client import GraphClient
from mog.graph.auth import MsalTokenProvider


def _client() -> GraphClient:
    return GraphClient(MsalTokenProvider())

# Excel service via Microsoft Graph (read-only get)

def get_range(file: str, rng: str) -> Dict:
    client = _client()
    # Resolve file by path in OneDrive
    item = client.get(f"/me/drive/root:/{file}")
    item_id = item.get("id")
    if not item_id:
        raise MogError(code="NOT_FOUND", message="File not found")
    data = client.get(f"/me/drive/items/{item_id}/workbook/range(address='{rng}')")
    return {
        "file": file,
        "range": rng,
        "values": data.get("values", []),
    }


def set_range(file: str, rng: str, payload: Dict | None) -> Dict:
    context = ctx()
    if context.dry_run:
        return {"would_update": rng, "file": file}
    if not payload or "values" not in payload:
        raise MogError(code="INVALID_INPUT", message="Values payload required")
    client = _client()
    # Resolve file by path
    item = client.get(f"/me/drive/root:/{file}")
    item_id = item.get("id")
    if not item_id:
        raise MogError(code="NOT_FOUND", message="File not found")
    # Write values to the specified range
    client.patch(
        f"/me/drive/items/{item_id}/workbook/range(address='{rng}')",
        json={"values": payload.get("values")},
    )
    return {
        "updated_range": rng,
        "file": file,
    }
