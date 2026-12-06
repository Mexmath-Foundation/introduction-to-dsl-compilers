"""Capstone: your language as a textX plugin.

Three things live in this package, one per file, and this module registers them
with the ``textx`` command:

* ``grammar.tx`` -- the grammar;
* ``rules.py``   -- the semantic constraints, as object and model processors,
  attached to the metamodel by ``metamodel()`` so that *every* way of loading a
  program applies them (``textx check``, the tests, the translations);
* ``translate.py`` -- the translation(s), each exposed as a ``textx generate``
  target by a ``@generator`` function below.

Fill in ``NAME`` and ``EXTENSION``; keep the package name ``capstone_lang`` and
the function name ``capstone_language`` (``plugin/pyproject.toml`` points at it).
Add a ``@generator`` per target and list it in ``plugin/pyproject.toml``.
"""

from pathlib import Path

from textx import generator, language, metamodel_from_file

from capstone_lang import rules, translate

HERE = Path(__file__).resolve().parent

NAME = "capstone"  # the language's name: `textx list-languages`, `@generator(NAME, ...)`
EXTENSION = "cap"  # programs are *.cap files; examples/valid/*.cap, examples/invalid/*.cap


def metamodel():
    """The metamodel with every semantic rule registered. Use this, never a bare
    ``metamodel_from_file``: a program loaded without the rules is not a valid program."""
    mm = metamodel_from_file(HERE / "grammar.tx")
    rules.register(mm)
    return mm


@language(NAME, f"*.{EXTENSION}")
def capstone_language():
    """<One sentence: what programs in this language describe.>"""
    return metamodel()


def _target_file(model, output_path, suffix):
    src = Path(model._tx_filename)
    folder = Path(output_path) if output_path else src.parent
    folder.mkdir(parents=True, exist_ok=True)
    return folder / (src.stem + suffix)


@generator(NAME, "text")
def text_generator(metamodel, model, output_path, overwrite, debug, **custom_args):
    """<One sentence: what this target produces.> Rename the target, the suffix and
    the function it calls; register every further target the same way."""
    out = _target_file(model, output_path, ".txt")
    if out.exists() and not overwrite:
        print(f"-- Skipping: {out} exists (use --overwrite)")
        return
    out.write_text(translate.to_text(model))
    print(f"-> {out}")
