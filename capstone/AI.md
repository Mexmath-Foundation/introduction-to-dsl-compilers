# Process record

<!-- One of the two shapes below; delete the other. Graded on the four criteria of
     section 7 of README.md (6 points). Everything here is checked against the code and
     the git history: one story. Replace every <…>. -->

## Shape A — AI tools were used

### Declaration
Tools and models: <e.g. Claude Code (claude-…), ChatGPT (gpt-…), Copilot in VS Code>.

| Deliverable | AI involvement | Who reviewed it |
|-------------|----------------|-----------------|
| `DESIGN.md` | none / drafted by AI, rewritten / written with AI, reviewed / generated, kept | <member> |
| grammar (`grammar.tx`) | | |
| rules (`rules.py`) | | |
| translation (`translate.py`) | | |
| examples (`examples/`) | | |
| tests (`tests/`) | | |
| `AGENTS.md` | | |

### Key prompts
<!-- Verbatim, in ai/prompts/, one file per prompt, named <nn>-<part>-<what>.md: the
     first prompt for a part, and the follow-up that fixed what the first answer got
     wrong. Five to fifteen in total. The file holds the prompt, the tool and model, a
     one-line summary of the answer (not the whole answer), and what you did with it. -->

| # | File | Part | What it asked for | What the answer got wrong → the follow-up |
|---|------|------|-------------------|--------------------------------------------|
| 1 | `ai/prompts/01-grammar-first-draft.md` | grammar | <…> | <…> → prompt 2 |
| 2 | `ai/prompts/02-grammar-fix-…md` | grammar | <…> | kept |
| … | | | | |

### Skills and standing instructions
<!-- In ai/skills/: every SKILL.md, CLAUDE.md, .cursorrules, system prompt or prompt
     template the group used, as it was used. One line each: what it encodes and which
     parts it was used for. "None" is a valid answer. -->

| File | Encodes | Used for |
|------|---------|----------|
| `ai/skills/<name>/SKILL.md` | <e.g. how this course writes processors: get_location, the error contract, the test shape> | rules, tests |

### Verification
<!-- One row per AI-produced piece that ended up in the submission. "Check": what you
     ran or read it against. "Found": a real defect (a failing test, a wrong position,
     a missing escape, a rule the grammar already enforced) or "nothing". "Changed":
     what you did, visible in the code. A piece kept without a check says so. -->

| Piece | Check | Found | Changed |
|-------|-------|-------|---------|
| <e.g. `check_unique_names`> | <e.g. `examples/invalid/dup.<ext>`, the harness> | <e.g. pointed at the first declaration, not the second> | <e.g. `get_location(items[i])`, commit `<sha>`> |
| | | | |

## Shape B — no AI tools were used

### Who did what, in which order
<!-- Specific: parts, members, order of integration; the history must show it. -->

### How each part was checked by someone who did not write it
<!-- One line per part: who checked it, with what, what was found. -->

### The conventions the group agreed on
<!-- Naming, error messages, test layout — a few lines the code visibly follows. -->
