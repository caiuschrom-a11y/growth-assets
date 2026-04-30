"""growth-assets CLI."""

from __future__ import annotations

from pathlib import Path

import click

from .generators import REGISTRY
from .render import render_page


@click.group()
def cli() -> None:
    """SEO calculator/generator factory."""


@cli.command(name="list")
def list_assets() -> None:
    """Show built-in calculator templates."""
    for slug, a in REGISTRY.items():
        click.echo(f"  {slug:30s}  {a.title}")


@cli.command()
@click.option("--out", type=click.Path(path_type=Path), default=Path("dist"), show_default=True)
def build(out: Path) -> None:
    """Render every registered asset to static HTML."""
    for asset in REGISTRY.values():
        p = render_page(asset, out)
        click.echo(f"  wrote {p}")


if __name__ == "__main__":
    cli()
