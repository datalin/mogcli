import typer

app = typer.Typer(add_completion=False)

# Subcommands
from mog.auth.cli import app as auth_app
from mog.mail.cli import app as mail_app
from mog.excel.cli import app as excel_app

app.add_typer(auth_app, name="auth")
app.add_typer(mail_app, name="mail")
app.add_typer(excel_app, name="excel")

@app.callback()
def main(
    agent: bool = typer.Option(False, "--agent", help="Enable agent mode (JSON-only, non-interactive)"),
    json_out: bool = typer.Option(False, "--json", help="Force JSON output"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Do not perform mutations"),
):
    """Opinionated Microsoft 365 CLI."""
    from mog.util.agent import init_context

    init_context(agent=agent, json_out=json_out, dry_run=dry_run)
