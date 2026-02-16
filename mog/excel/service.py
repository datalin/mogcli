from typing import Dict
from mog.util.output import MogError
from mog.util.agent import ctx

# Stubbed Excel service


def get_range(file: str, rng: str) -> Dict:
    if not file.endswith('.xlsx'):
        raise MogError(code="NOT_FOUND", message="File not found")
    return {
        "file": file,
        "range": rng,
        "values": [
            ["Month", "Revenue", "Cost"],
            ["Jan", 100, 60],
        ],
    }


def set_range(file: str, rng: str) -> Dict:
    if not file.endswith('.xlsx'):
        raise MogError(code="NOT_FOUND", message="File not found")
    context = ctx()
    if context.dry_run:
        return {
            "would_update": rng,
            "file": file,
        }
    return {
        "updated_range": rng,
        "file": file,
    }
