"""The examples harness of the capstone: provided as it is, must pass.

It reads two folders next to the plugin and checks them against the language the
plugin registers:

* ``examples/valid/*.<ext>`` -- every file loads through ``capstone_lang.metamodel()``
  (grammar *and* rules), so it is one of the example programs of DESIGN.md;
* ``examples/invalid/*.<ext>`` -- every file fails to load with a ``TextXError``
  whose message contains the first line of the sidecar ``<name>.expected`` and
  whose position lies inside the file. One file per constraint, each breaking
  exactly one rule.

The same files are what AGENTS.md walks through, so this test and the AI guide
check each other. It also insists on the minimum counts of the assignment: at
least three valid programs, at least five invalid ones.
"""

from pathlib import Path

import capstone_lang
import pytest
from textx import language_descriptions
from textx.exceptions import TextXError

TOPIC = Path(__file__).resolve().parents[1]
VALID = sorted((TOPIC / "examples" / "valid").glob(f"*.{capstone_lang.EXTENSION}"))
INVALID = sorted((TOPIC / "examples" / "invalid").glob(f"*.{capstone_lang.EXTENSION}"))


def test_the_language_is_registered():
    assert capstone_lang.NAME in language_descriptions(), (
        f"{capstone_lang.NAME!r} is not a registered textX language; run `uv sync`"
    )


def test_enough_examples():
    assert len(VALID) >= 3, f"examples/valid/ holds {len(VALID)} programs, at least 3 required"
    assert len(INVALID) >= 5, (
        f"examples/invalid/ holds {len(INVALID)} programs, at least 5 required"
    )


@pytest.mark.parametrize("path", VALID, ids=[p.name for p in VALID])
def test_valid_example_loads(path):
    model = capstone_lang.metamodel().model_from_file(path)
    assert model is not None


@pytest.mark.parametrize("path", INVALID, ids=[p.name for p in INVALID])
def test_invalid_example_is_rejected_where_expected(path):
    expected = path.with_suffix(".expected")
    assert expected.exists(), f"{path.name} has no {expected.name} sidecar"
    fragment = expected.read_text().splitlines()[0].strip()
    assert fragment, f"{expected.name} is empty: its first line is the expected message fragment"

    with pytest.raises(TextXError) as info:
        capstone_lang.metamodel().model_from_file(path)
    error = info.value
    assert fragment in str(error), f"expected {fragment!r} in the message, got: {error}"

    lines = path.read_text().splitlines()
    assert error.line is not None and 1 <= error.line <= len(lines) + 1, (  # +1: end of file
        f"the error points at line {error.line}, outside {path.name} ({len(lines)} lines)"
    )
    assert error.col is not None and error.col >= 1
