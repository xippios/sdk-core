"""The README's install commands, which the package index shows on the package's page.

They name one core minor, the requirement that a source takes (conventions §12), and they went
stale at 0.5.0 without a failing check (https://github.com/xippios/sdk-core/issues/712).
"""

import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
INSTALL = README.split("\n## Install\n", 1)[1].split("\n## ", 1)[0]


def minor() -> str:
    """The requirement on the package's own minor, ``~=0.5.0`` for any 0.5 version."""
    with (ROOT / "pyproject.toml").open("rb") as manifest:
        version = tomllib.load(manifest)["project"]["version"]
    major, number, _ = version.split(".", 2)
    return f"~={major}.{number}.0"


@pytest.mark.parametrize("extra", ["", "[mcp]", "[http]", "[testing]"])
def test_each_install_command_names_the_minor_of_the_package(extra: str) -> None:
    assert f'uv add "xippios-core{extra}{minor()}"' in INSTALL


def test_the_install_section_names_no_other_requirement() -> None:
    assert re.findall(r"~=[\d.]*\d", INSTALL) == [minor()] * 5
