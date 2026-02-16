import typer
from mog.util.output import emit, emit_error, MogError
from mog.auth.service import auth_status, login, logout

app = typer.Typer()

@app.command("status")
def status():
    """Show authentication status."""
    emit(auth_status())


@app.command("login")
def login_cmd(profile: str = "default"):
    """Authenticate using device code flow."""
    try:
        state = login(profile=profile)
        emit(state)
    except Exception as e:
        emit_error(MogError(code="AUTH_LOGIN_FAILED", message=str(e), retryable=True))
        raise typer.Exit(code=1)


@app.command("logout")
def logout_cmd():
    """Clear authentication state."""
    emit(logout())
