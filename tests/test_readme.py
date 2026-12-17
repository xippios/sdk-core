"""The README's install commands and its examples, which the package index shows.

The install commands name one core minor, the requirement that a source takes (conventions
§12), and they went stale at 0.5.0 without a failing check
(https://github.com/xippios/sdk-core/issues/712). The examples are what a source's author copies
first, so a field's spelling upstream stands in them as conventions §3 ask.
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


def test_no_example_declares_a_field_by_the_alias_that_the_conventions_rule_out() -> None:
    """Conventions §3: `Field(validation_alias=...)`, never `Field(alias=...)`, in the README and
    in every docstring of `src/` (https://github.com/xippios/sdk-core/issues/717,
    https://github.com/xippios/sdk-core/issues/720)."""
    texts = {"README.md": README}
    for path in sorted((ROOT / "src").rglob("*.py")):
        texts[path.relative_to(ROOT).as_posix()] = path.read_text(encoding="utf-8")
    spellings = {
        name: set(re.findall(r"Field\([^)]*?\b(\w*alias)=", text)) for name, text in texts.items()
    }
    assert spellings["README.md"] == {"validation_alias"}, "the pattern finds the examples"
    others = {name: spelled - {"validation_alias"} for name, spelled in spellings.items()}
    assert {name: other for name, other in others.items() if other} == {}
