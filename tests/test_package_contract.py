from pathlib import Path

from chatstyle import render_click_tree

from chatsage.cli import main


ROOT = Path(__file__).resolve().parents[1]


def _text_blocks(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return [chunk.split("```", 1)[0].rstrip() for chunk in text.split("```text\n")[1:]]


def test_runtime_and_docs_dependency_contract():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")

    assert '"click>=8.0,<9.0"' in pyproject
    assert '"chatstyle>=0.2.0,<0.3.0"' in pyproject
    assert '"chatenv' not in pyproject
    assert '"mkdocs-material>=9.5,<9.7"' in pyproject


def test_ci_checks_installed_cli_and_built_distributions():
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

    assert 'python-version: ["3.10", "3.11", "3.12"]' in workflow
    assert "chatsage --version" in workflow
    assert "chatsage --tree" in workflow
    assert "chatsage --tree-brief" in workflow
    assert "python -m build" in workflow
    assert "python -m twine check dist/*" in workflow
    assert '"$RUNNER_TEMP/chatsage-wheel/bin/python" -m pip install dist/*.whl' in workflow
    assert "mkdocs build --strict" in workflow


def test_publish_workflow_is_tag_only_oidc_and_default_branch_guarded():
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")

    assert "tags:" in workflow
    assert "workflow_dispatch" not in workflow
    assert "id-token: write" in workflow
    assert "pypa/gh-action-pypi-publish@release/v1" in workflow
    assert "git fetch --no-tags origin main:refs/remotes/origin/main" in workflow
    assert 'git merge-base --is-ancestor "${GITHUB_SHA}" refs/remotes/origin/main' in workflow
    secret_markers = ["PYPI" + "_API_TOKEN", "TWINE" + "_PASSWORD", "secrets" + ".PYPI"]
    assert all(marker not in workflow for marker in secret_markers)


def test_docs_use_current_site_and_expose_tree_commands():
    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    assert "site_url: https://arch.gh.wzhecnu.cn/ChatSage/" in config
    assert "cli-tree.md" in config

    for path in (
        ROOT / "README.md",
        ROOT / "README.en.md",
        ROOT / "docs" / "index.md",
        ROOT / "docs" / "index.en.md",
        ROOT / "docs" / "cli-tree.md",
        ROOT / "docs" / "cli-tree.en.md",
    ):
        text = path.read_text(encoding="utf-8")
        assert "chatsage --tree" in text, path
        assert "chatsage --tree-brief" in text, path


def test_bilingual_tree_docs_match_registered_runtime():
    expected = [
        render_click_tree(main, root_name="chatsage"),
        render_click_tree(main, root_name="chatsage", brief=True),
    ]

    for path in (ROOT / "docs" / "cli-tree.md", ROOT / "docs" / "cli-tree.en.md"):
        text = path.read_text(encoding="utf-8")
        assert "chatstyle.add_tree_option()" in text
        assert _text_blocks(path)[:2] == expected
