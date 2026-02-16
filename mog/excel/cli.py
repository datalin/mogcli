import typer
from mog.util.output import emit, emit_error, MogError
from mog.auth.guard import require_auth
from mog.excel.service import get_range, set_range

app = typer.Typer()

@app.command("get")
def get(file: str, rng: str):
    try:
        require_auth()
        emit(get_range(file, rng))
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)


@app.command("set")
def set_(file: str, rng: str):
    try:
        require_auth()
        payload = None
        import sys, json

        if not sys.stdin.isatty():
            raw = sys.stdin.read().strip()
            if raw:
                payload = json.loads(raw)

        emit(set_range(file, rng, payload))
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)
