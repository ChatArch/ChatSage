"""CLI entrypoint for chatsage."""

from __future__ import annotations

import click
from chatstyle import add_tree_option

from chatsage import __version__


@click.group(name="chatsage", invoke_without_command=True)
@click.version_option(__version__, prog_name="chatsage")
@add_tree_option(renderer_options={"root_name": "chatsage"})
@click.pass_context
def main(ctx: click.Context) -> None:
    """ChatSage package command line interface."""
    if ctx.invoked_subcommand is None:
        click.echo(ctx.get_help())


if __name__ == "__main__":
    main()
