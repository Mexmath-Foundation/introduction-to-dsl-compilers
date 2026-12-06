# `<Language name>` — guide for agents and people in a hurry

<!-- Written for a reader that will not read the source. Every command below is run from
     the repository root, in a clean clone, and every output block is pasted from a real
     run, complete. Replace every <…>; delete these comments. -->

## What this is
`<Language name>` is a textX language for <one sentence>. Programs are `*.<ext>` files;
the language is registered with the `textx` command through the package
`capstone/plugin/capstone_lang`. Full design: [`DESIGN.md`](DESIGN.md).

## Setup and checks
```shell
uv sync                                   # installs textX, Hypothesis and the plugin
uv run ruff check . && uv run ruff format --check .
uv run pytest capstone                     # <N> passed
```
Expected tail of the test run:
```
<paste>
```

## Running the language
```shell
uv run textx list-languages               # lists <name> (*.<ext>)
uv run textx check <file>                 # OK, or one positioned error
uv run textx generate <file> --target <target> [-o <dir>] --overwrite
```
Targets:

| Target | Produces | Where | Then |
|--------|----------|-------|------|
| `<target>` | <what> | `<file>.<out-ext>` next to the input, or `-o <dir>` | <how it is used: rendered / built / run> |

## Happy path
<!-- One subsection per file in examples/valid/, in the same order as DESIGN.md. -->

### `capstone/examples/valid/<minimal>.<ext>`
```shell
uv run textx check capstone/examples/valid/<minimal>.<ext>
```
```
<complete output>
```
```shell
uv run textx generate capstone/examples/valid/<minimal>.<ext> --target <target> --overwrite
```
```
<complete output of the command, then the complete produced file>
```
<!-- If the produced file is built or run (C, a Makefile, a script): the command and its
     complete output as well. -->

## Failures
<!-- One subsection per file in examples/invalid/, each breaking exactly one constraint;
     then the wrong-usage cases. Paste the complete error, position included. -->

### `capstone/examples/invalid/<name>.<ext>` — breaks constraint <#>: <rule in words>
```shell
uv run textx check capstone/examples/invalid/<name>.<ext>
```
```
<complete error output>
```

### Wrong usage
```shell
uv run textx check capstone/examples/valid/missing.<ext>        # a file that does not exist
uv run textx generate capstone/examples/valid/<minimal>.<ext> --target nonsense
```
```
<complete outputs>
```

## Layout
| Path | What it is |
|------|------------|
| `capstone/DESIGN.md` | the design: intention, examples, model, constraints, translation, decisions |
| `capstone/plugin/capstone_lang/grammar.tx` | the grammar |
| `capstone/plugin/capstone_lang/rules.py` | the semantic constraints (object and model processors) |
| `capstone/plugin/capstone_lang/translate.py` | the translation(s) and the `textx generate` targets |
| `capstone/plugin/capstone_lang/__init__.py` | registration of the language and the generators |
| `capstone/examples/valid/` | the example programs of `DESIGN.md` |
| `capstone/examples/invalid/` | one program per constraint, each with its `.expected` message fragment |
| `capstone/tests/` | the examples harness (provided), example-based and property-based tests |
| `capstone/AI.md`, `capstone/ai/` | the process record: declaration, prompts, skills, verification |
