import click
from click.testing import CliRunner
from chatstyle import add_tree_option

from chatsage import __version__
from chatsage.cli import main


def test_help_exposes_runtime_contract_without_scaffold_command():
    result = CliRunner().invoke(main, ["--help"])

    assert result.exit_code == 0
    assert main.name == "chatsage"
    assert "--version" in result.output
    assert "--tree" in result.output
    assert "--tree-brief" in result.output
    assert "hello" not in result.output.lower()


def test_version_option_reports_package_version():
    result = CliRunner().invoke(main, ["--version"])

    assert result.exit_code == 0
    assert result.output == f"chatsage, version {__version__}\n"


def test_tree_reports_registered_root_only_surface():
    result = CliRunner().invoke(main, ["--tree"])

    assert result.exit_code == 0
    assert result.output == (
        "chatsage\n"
        "├── --help  # Show this message and exit.\n"
        "├── --version  # Show the version and exit.\n"
        "├── --tree  # Print the registered CLI tree and exit.\n"
        "└── --tree-brief  # Print the registered CLI tree without parameter signatures and exit.\n"
    )
    assert result.output.splitlines().count("chatsage") == 1
    assert "hello" not in result.output.lower()


def test_tree_brief_reports_the_same_root_only_nodes():
    full = CliRunner().invoke(main, ["--tree"])
    brief = CliRunner().invoke(main, ["--tree-brief"])

    assert brief.exit_code == 0
    assert brief.output == full.output
    assert brief.output.splitlines().count("chatsage") == 1


def test_tree_brief_omits_registered_command_signatures():
    @click.group(name="sample")
    @add_tree_option(renderer_options={"root_name": "sample"})
    def sample() -> None:
        """Sample commands."""

    @sample.command()
    @click.argument("target")
    def inspect(target: str) -> None:
        """Inspect a target; read-only text output."""

    full = CliRunner().invoke(sample, ["--tree"])
    brief = CliRunner().invoke(sample, ["--tree-brief"])

    assert full.exit_code == brief.exit_code == 0
    assert "inspect <TARGET>" in full.output
    assert "inspect  # Inspect a target; read-only text output." in brief.output
    assert "<TARGET>" not in brief.output
