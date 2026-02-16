import typer
from mog.util.output import emit, emit_error, MogError
from mog.auth.service import auth_status, _dev_login
from pathlib import Path

app = typer.Typer()

@app.command("status")
def status():
    """Show authentication status."""
    emit(auth_status())


@app.command("_dev-login")
def dev_login(profile: str = "default", account: str = "dev@example.com"):
    """(Dev only) Mark auth as logged in."""
    try:
        _dev_login(profile=profile, account=account)
        emit(auth_status())
    except Exception as e:
        emit_error(MogError(code="DEV_LOGIN_FAILED", message=str(e)))
        raise typer.Exit(code=1)


@app.command("_dev-logout")
def dev_logout():
    """(Dev only) Clear auth state."""
    try:
        p = Path.home() / ".mog" / "auth_state.json"
        if p.exists():
            p.unlink()
        emit(auth_status())
    except Exception as e:
        emit_error(MogError(code="DEV_LOGOUT_FAILED", message=str(e)))
        raise typer.Exit(code=1)
