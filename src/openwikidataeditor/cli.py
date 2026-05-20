"""CLI entry point for OpenWikidataEditor."""

from __future__ import annotations

import typer
from rich.console import Console

from openwikidataeditor import __version__

app = typer.Typer(help="Open-source toolkit for querying and editing Wikidata.")
console = Console()


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: bool = typer.Option(False, "--version", "-v", help="Show version and exit."),
) -> None:
    if version:
        console.print(f"OpenWikidataEditor v{__version__}")
        raise typer.Exit()
    if ctx.invoked_subcommand is None:
        console.print(f"[bold]OpenWikidataEditor[/bold] v{__version__}")
        console.print("Run [cyan]owe --help[/cyan] to see available commands.")
