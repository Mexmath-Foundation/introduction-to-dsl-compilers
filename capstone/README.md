# Capstone: a DSL of your own, end to end

## TL;DR
Topics 5–7 built one language in three stages: a grammar that turns text into a model, rules
that reject models the grammar cannot, and translations that make something of a valid model.
The capstone is the same three stages for a language **you** design, in a domain of your
choice (or one from the list below), plus the two things a real language ships with: a
written design and a guide that lets someone — a person or an AI agent — run it without
reading the code. The work is done in **groups of up to four**: one folder,
[`capstone/`](.), one pull request, one group defence.

What a finished capstone contains, in one table:

| # | Deliverable | Where | The bar |
|---|-------------|-------|---------|
| 1 | Design document | [`DESIGN.md`](DESIGN.md) | intention, example programs, the model, every constraint, the translation(s) |
| 2 | Grammar, examples, the plugin | [`plugin/capstone_lang/`](plugin/capstone_lang/__init__.py), [`examples/`](examples/) | `textx check` and `textx generate` work on your files from a clean `uv sync` |
| 3 | Semantic rules | `plugin/capstone_lang/rules.py` | at least three constraints the grammar cannot express; at least one object processor and one model processor; positioned errors |
| 4 | Translation | `plugin/capstone_lang/translate.py` | at least one of visualize / interpret / generate, as a visitor or a template |
| 5 | AI guide | [`AGENTS.md`](AGENTS.md) | a fresh agent, given only this file and the repository, runs every example and reproduces every output and every error |
| 6 | Tests | [`tests/`](tests/) | example-based for every constraint and every example; property-based with a generator of well-formed programs |
| 7 | Process record | [`AI.md`](AI.md) | how the work was done: the AI tools used, the key prompts and skills, what their output got wrong and how it was verified — or, without AI, how the group divided and checked the work |
| 8 | Defence | in person, the whole group | fifteen minutes: each member answers for a part of the work — a processor, a property, a design decision, a prompt |

The sections below say what each bar means. AI tools are **allowed** in this project, on
one condition: their use is declared and documented in `AI.md`, and that record is graded
like every other part (section 7). The sizes are deliberately small: the grade
rewards a language that is **finished and consistent** — every claim in `DESIGN.md` has a
test, every example in `AGENTS.md` runs — over a large one that almost works.

## Step 0: the group, the topic, and a proposal before the code
**The group.** One to four students. The group works in **one** repository — one member's
private course repository, the others added as collaborators — on the `capstone` branch,
and every member commits under their own GitHub account: the history is part of the
submission. `DESIGN.md` starts with the member list and the pull request description
ends with a table of who did what. The requirements scale with the group:

| Group | Constraints beyond the grammar | Translations | Property kinds |
|-------|-------------------------------|--------------|----------------|
| 1–2 | at least 3 | at least 1 | the three of "Tests" |
| 3–4 | at least 5 | at least 2, with a differential or consistency test between them | the three, plus one per translation |

Two ways to get a topic:

* **Your own.** Any domain you can describe on one page, in which programs are short texts
  with structure and *rules the grammar cannot see*. Good signs: you can write three
  different example programs in ten minutes; you can name three ways a program could be
  wrong although it parses; you know what the language should *do* (draw, run, generate).
  Bad signs: the domain is a data format with no rules (JSON with other brackets); the
  language is a general-purpose one in disguise (variables, loops, functions — a
  semester's work, not a capstone); the only "constraint" is a type check on literals.
* **From the list.** See "Proposed topics" below. Each comes with the hard constraint that
  makes it a semantics problem; the rest of the design is still yours.

Either way, the **proposal comes first**: a pull request from the `capstone` branch
containing `DESIGN.md` alone (the sections "Intention", "Example programs" and
"Constraints" filled in; the rest may be sketches). The lecturer answers in the pull
request within a few days — approved, or approved with changes (usually: smaller). Code
written before the proposal is approved is written at your own risk; a topic that turns
out to be too big is cut, not extended.

Take a state machine as the template for size, not as the topic: the ATM is taken, and so
is the traffic light.

## 1. The design document: `DESIGN.md`
The template in this folder has the sections; fill them in, do not rename them. This is the
document a reviewer reads first and the one you defend.

* **Intention.** Who writes programs in this language, what they describe, what the
  language does for them that a library or a config file would not. Three sentences are
  enough if they are precise. A sentence of **non-goals**: what the language refuses to be.
* **Example programs.** At least three, in the language itself, each with a sentence of
  what it means. Together they exercise every construct of the grammar; at least one is
  "realistic" (something the intended user would actually write), at least one is minimal.
  These are the files in `examples/valid/`.
* **The model.** The textX rules and their attributes, as a table like "The model" in
  [`topic-5/README.md`](../topic-5/README.md#the-model): rule, attributes, what each holds,
  which attributes are references (`[Rule]`) and which are containment. The grammar file
  is the truth; the table is how a reader learns it without parsing it in their head.
* **Constraints.** A numbered table, as in [`topic-6/README.md`](../topic-6/README.md#the-rules):
  the rule in words, **where it is enforced** (the grammar, an object processor, a model
  processor, or textX itself — reference resolution), the object the error points at, and
  the words the message contains. At least three rows are processors. A constraint the
  grammar *could* express but a processor checks instead needs a sentence of why.
* **Translation.** What the language produces (a diagram, a run, a program in another
  language), in which target notation, and what a user does with the result. For an
  interpreter: what the input is and what the trace looks like. For generated code: how it
  is built and run.
* **Decisions.** The choices that could have gone another way, and why they went this way:
  what happens on an undeclared name, whether order matters, what is ignored and what is an
  error. Three to five bullets. (Compare the two decisions of Topic 7's interpreter: they
  were specified so that the two translations could be compared. Yours are yours to make,
  and to write down.)

## 2. The grammar, the examples and the plugin
The language lives in the package [`plugin/capstone_lang/`](plugin/capstone_lang/__init__.py),
which is already wired into the project exactly like `atm-lang` in Topic 7: `uv sync`
installs it, and the `textx` command finds it through the entry points in
[`plugin/pyproject.toml`](plugin/pyproject.toml). You do not change `pyproject.toml` at
the repository root or the plugin's; you fill in the package:

* `grammar.tx` — the grammar. Name the language and its file extension in the
  `@language` decorator in `__init__.py` (the decorator's arguments are the only place the
  name is spelled; the package name `capstone_lang` stays).
* `rules.py` — the processors, registered on the metamodel by `metamodel()` so that every
  way of loading a program (the `textx` command, the tests, your translation) applies them.
* `translate.py` — the visitor(s) or template(s), and a `@generator` per target.

With the package filled in, from a clean clone:
```shell
uv sync
uv run textx list-languages                                 # yours is listed
uv run textx check capstone/examples/valid/*.<ext>           # OK, OK, OK
uv run textx check capstone/examples/invalid/*.<ext>         # one error per file
uv run textx generate capstone/examples/valid/<one>.<ext> --target <target> --overwrite
```
`examples/valid/` holds the programs of `DESIGN.md`; `examples/invalid/` holds **one file
per constraint** (at least one per row of the constraints table that is not enforced by
the grammar, plus at least two syntax errors), each breaking exactly one rule, each with a
sidecar `<name>.expected` whose first line is a fragment of the error message the file must
produce. The starter test [`tests/test_examples.py`](tests/test_examples.py) reads these two
folders: every valid file must load, every invalid file must fail with a `TextXError` whose
message contains the fragment and whose position is inside the file. It is provided as it
is and must pass; it is also the first thing the reviewer runs.

Size guidance: a grammar of 8–25 rules. Fewer and there is nothing to constrain; more and
the rules and the tests will not be finished.

## 3. Semantic rules
As in Topic 6: processors attached to the metamodel, raising `TextXSemanticError` with
`get_location(obj)` of the object the user has to fix, never a check by hand after
`model_from_file` returns. Required:

* at least **three constraints** that the grammar cannot express — five for a group of
  three or four (uniqueness, reachability, consistency between distant parts of the
  program, a count, an order);
* at least **one object processor** (a property of one object, checked when it is built)
  and at least **one model processor** (a property of the whole program). Say in
  `DESIGN.md` why each constraint is the kind it is;
* every error has a position inside the file and a message that names the culprit (the
  name, the event, the number — whatever the user will search for);
* when a program breaks several rules, which one is reported is defined (the order of
  registration) and written down.

A constraint that textX enforces for you (an unresolved reference, a non-unique name that
*is* referenced) counts as a row in the table but not as one of your three.

## 4. Translation
At least one of the three translations of Topic 7 — two for a group of three or four —
as a **visitor** over the model or a **Jinja2 template**, registered as a `@generator` so
that `textx generate --target <name>` produces it:

* **visualize** — a diagram (Mermaid, DOT, SVG) the README renders, or a text layout;
* **interpret** — run a program on an input and produce a trace or a result;
* **generate** — code or data in another language (C, SQL, HTML, a config format, a
  Makefile …) that is then *used*: built, executed or loaded by the tool it is for, and that
  use is part of the AI guide.

The target has a lexical layer of its own (Topic 7, slide 25): every piece of user text that
lands in the output passes through an escaping function, and `examples/valid/` contains a
program that would break the target without it. Two translations with a differential test
between them (the interpreter against the generated program, as in Topic 7) are required
of the larger groups and extra credit for the others: they are the strongest evidence that
the semantics is well defined.

## 5. The AI guide: `AGENTS.md`
A guide written for a reader that has never seen the project and will not read the source:
an AI coding agent, or a colleague in a hurry. It is a plain Markdown file in the
[AGENTS.md](https://agents.md/) convention, with the template's sections:

* **Setup and checks** — the exact commands (`uv sync`, the lint, the tests), what a clean
  run prints;
* **Running the language** — the `textx` commands above, one per target, and what each
  produces, where;
* **Happy path** — every file in `examples/valid/`, each with the command and the
  **complete expected output** (the diagram text, the trace, the generated file), as
  fenced blocks. Output that is a file is shown; output that must be built or run (C, a
  Makefile) is run, and *that* output is shown too;
* **Failures** — every file in `examples/invalid/`, each with the command and the complete
  error message textX prints, position included; plus what happens on a wrong command line
  (missing file, unknown target);
* **Layout** — what each file in `capstone/` is for, in one line each, so that a reader
  knows where to look and where not to.

The acceptance test for this document is literal: the reviewer gives an AI agent the
repository and this file, nothing else, and asks it to run every example and report whether
the output matches. **Every mismatch is a defect of the guide or of the language**, and both
are graded. Write the guide last, from a clean clone, by running the commands and pasting
the output — not from memory.

## 6. Tests
Two kinds, as in every topic since Topic 5, in [`tests/`](tests/):

**Example-based.** For every constraint: a program that breaks it, loaded through the
plugin's `metamodel()`, with the error's `line`, `col` and a fragment of `message` asserted
(the examples harness does the same from files; the tests may reuse them, but at least the
position assertions are yours). For every valid example: it loads, and its translation is
the expected text (an exact comparison for a diagram or a trace; for generated code that is
built, the result of running it).

**Property-based**, with Hypothesis:
* a strategy that generates **well-formed programs** of your language — as data, rendered
  to text, as `well_formed_atms()` / `render()` did in Topics 6 and 7 — and the property
  that every generated program loads without error;
* at least one **mutation** strategy: take a well-formed program, break one constraint on
  purpose, and the property that it is rejected for that constraint, at that position;
* at least one property of the **translation**: a structural property of the output (one
  diagram line per element; the trace is as long as the input plus one; the generated code
  compiles), or agreement between two translations.

Two generic properties you may add, if they apply to your language: a round trip (render
the model back to text, parse it again, compare the models) and a parse-tree property
(every object has a position, every reference resolves to an object of the model).

## 7. The process record: `AI.md`
Every group submits [`AI.md`](AI.md) (the template is in this folder). It has one of two
shapes, and both are graded on the same scale (6 of the 40 points):

**With AI.** The record of how AI tools were used to build the language:

* a **declaration**: which tools and models, and a table *deliverable → how AI was
  involved* (grammar, rules, translation, tests, `DESIGN.md`, `AGENTS.md`: none / drafted
  by AI then rewritten / written with AI, reviewed / generated and kept as is);
* the **key prompts**, verbatim, in `ai/prompts/` — the ones that produced something that
  ended up in the submission: the first prompt for a part, and the follow-up that fixed
  what the first answer got wrong. Five to fifteen prompts, not the whole chat log;
* the **skills and standing instructions**, if any, in `ai/skills/`: a `SKILL.md`,
  `CLAUDE.md`, `.cursorrules`, a system prompt — whatever told the tool how this course
  writes textX grammars, processors with `get_location`, Hypothesis strategies;
* a **verification table**: for each AI-produced piece, what you checked it with (a test,
  `textx check`, reading it against `DESIGN.md`), what was wrong, what you changed. An
  AI output that was kept without a check is noted as such.

**Without AI.** A short working record instead: who did what and in which order, how the
parts were integrated, how each member checked another's part, and what the tests found
during the work.

Both shapes are checked against the repository: the history, the code and the prompts must
tell one story. AI use that is found and was not declared is the one case that costs
points everywhere: the record scores 0 and the defence treats the undeclared part as not
the group's work. Declared AI use never lowers the score of the product parts (1–6): the
language is graded on what it is, the record on how it was made.

The criteria for the record:

| Criterion | Points | What earns them |
|-----------|-------:|-----------------|
| Declaration | 1 | complete and specific; the table matches what the code and the history show |
| Prompts | 2 | specific to the domain and to textX (the model's rule names, the error contract, the test shape), not "write me a DSL"; a visible iteration — what the first answer got wrong and the prompt that fixed it. *Without AI:* the division of work and the integration order are specific and visible in the history |
| Verification | 2 | every AI-produced piece has a named check, a found defect or an explicit "kept as is"; the found defects are real (a test that failed, a wrong position, a missing escape) and the fixes are in the code. *Without AI:* each part was checked by a member who did not write it, and the record says what was found |
| Reusable instructions | 1 | a skill or standing instruction that encodes the course's conventions and was used for more than one part; or, without one, a prompt template reused across parts. *Without AI:* a written convention the group followed (naming, error messages, test layout) that the code visibly obeys |

A record that documents an unproductive use of AI honestly — a prompt whose output was
discarded, with the reason — scores as well as a productive one. What scores badly is a
record that cannot be matched to the code, and a verification column that says "looked
fine".

## 8. The defence
Fifteen minutes, in person, the whole group present, after the pull request is reviewed.
You open the repository; the lecturer picks the questions **and who answers each** — not
the group: explain one processor (why that kind, what it points at), one property (what it
generates, what it would catch), one design decision from `DESIGN.md` (what the alternative
was), walk through one translation on an example, and — for a group that used AI — take
one prompt from `ai/prompts/`, say what the tool answered and what you changed. Any member may be asked about any
part, whatever the contribution table says: the group signed the whole submission. The
defence confirms the group's grade from the pull request and can adjust it **per member**;
a member who cannot explain the part they are asked about lowers their own grade, and the
course rules on AI use apply.

## Proposed topics
Each is small enough to finish and has at least one real semantic problem. Pick one as it
is or adapt it; the proposal step applies either way.

| Topic | Programs describe | The constraint that is not a grammar's job | A natural translation |
|-------|-------------------|--------------------------------------------|------------------------|
| **Quiz** | a test: questions, answer options, the correct one(s), points, sections | exactly one correct option unless the question is multi-choice; points add up to the declared total; a section is not empty | HTML or Markdown of the quiz; a grader that scores an answer sheet |
| **Recipe** | ingredients with amounts and units, steps that use them, servings | every ingredient is used by some step and every step's ingredient is declared; units are consistent per ingredient; no step references a later step | scaled recipe for N servings; a shopping list; a step dependency diagram |
| **Pipeline** | tasks with inputs, outputs and commands | every input is produced by a task or declared as a source; no cycles; each file has one producer | a Makefile or a shell script that runs; a DOT graph of the pipeline |
| **Survey / form** | questions, answer types, skip logic (`if q3 == "no" goto q7`) | jumps target existing later questions; every question reachable; no two questions share an id | HTML form; an interpreter that walks a filled-in answer sheet |
| **Timetable** | rooms, groups, teachers, slots, and classes that need one of each | no room, group or teacher is double-booked; a class fits its room's capacity | a per-group timetable as Markdown; a conflict report |
| **Turtle graphics** | moves, turns, pen up/down, named repeatable figures | a figure is defined before use and does not call itself; the pen is down for at least one stroke | SVG; an interpreter that computes the bounding box |
| **Chess puzzle** | a position and a forced line of moves | the position is legal (one king each, pawns not on the back rank); each move is possible from the previous position | an SVG board; a FEN/PGN generator for a chess engine |
| **Unit conversion** | quantities with units and a set of conversion rules | the rules form no contradictory cycle; every unit in a query is reachable from the requested one | a converter that evaluates a query; a DOT graph of units |
| **Access policy** | roles, resources, permissions, role inheritance | no inheritance cycle; a permission names a declared resource; no role both grants and denies the same thing | a matrix as Markdown; a checker that answers "may role R do X on Y?" |

## Grading
The capstone is worth **40 points**: 34 for the language and its documents, 6 for the
process record. As in every topic, meeting the requirements is 3 of 5 — here 24 of 40; quality lifts a part toward its maximum; the maximum is a part with
nothing to criticise or a real extension. The parts:

| Part | Points | 60 % (meets the requirements) | 100 % |
|------|-------:|-------------------------------|-------|
| Design document | 7 | every section filled, consistent with the code | a reader could re-implement the language from it; decisions argued |
| Grammar, examples, plugin | 5 | parses the examples, registered, `textx check` works | grammar idiomatic (abstract rules, no accidental ambiguity), examples realistic |
| Semantic rules | 7 | the required number of rules, both processor kinds, positioned errors | rules that matter in the domain; order defined; messages a user understands |
| Translation | 5 | the required targets, correct on the examples | escaping handled; two targets with a differential test (for groups of 1–2) |
| AI guide | 5 | an agent reproduces every happy path and every failure | nothing to ask; wrong-usage cases covered |
| Tests | 5 | example-based for everything; the three property kinds | strategies that find real bugs; a mutation strategy per rule |
| Process record | 6 | the four criteria of section 7 at their first level | prompts and checks a reader could learn from |
| **Total** | **40** | | |

The defence awards no points of its own: it confirms the group's total and can lower it
**per member** — a member who cannot explain the part they are asked about does not get
the group's points for that part. Where the history shows a member contributed nothing, the
same applies to the whole. Incomplete submissions are reviewed if the pull request says
what is missing, as in every topic. A language whose `AGENTS.md` claims an output the code
does not produce is graded as not working, whatever the code does.

## Acceptance criteria
1. `DESIGN.md` was submitted first and approved in the pull request; the final version is
   consistent with the code (every constraint in the table has a processor or a grammar
   rule and an invalid example; every example program is in `examples/valid/`).
2. `uv sync && uv run textx list-languages` lists your language; `textx check` accepts
   every valid example and rejects every invalid one with a positioned error.
3. At least three semantic constraints beyond the grammar, at least one object processor
   and one model processor, all raising `TextXSemanticError` from inside loading.
4. At least one translation registered as a `textx generate` target, with target escaping.
5. `AGENTS.md` lets an agent reproduce every happy path and every failure exactly.
6. All tests pass: `uv run pytest capstone` — the provided examples harness, your
   example-based tests, and property-based tests of the three kinds in "Tests".
7. `AI.md` is submitted in one of its two shapes and matches the code and the history; with
   AI use, the key prompts and the skills are in `ai/`.
8. Lint and formatting pass; the solution is submitted as one pull request from the
   `capstone` branch of the group's repository (see the root [README](../README.md)), with
   every member's commits in it and the contribution table in its description; the group
   defence is held with every member present.

## Rules
* **AI tools (ChatGPT, Claude, Copilot, Cursor, or any similar tool) are allowed in this
  project, unlike in the topics, on one condition: every use is declared in `AI.md`, with
  the key prompts and skills in `ai/`, as section 7 describes.** Undeclared AI use is
  treated as the group not having done that part. The reviewer also uses an agent, for
  one thing: reading `AGENTS.md` and running what it says; run that check yourself before
  submitting.
* Whatever a tool produced, the group answers for it at the defence as its own work:
  understand it before you keep it.
* Do not copy solutions from other groups or from the internet. Topics may repeat
  between groups; designs and code may not.
* You may (and should) consult the lecture materials, the examples of Topics 5–7 and the
  documentation linked below.

## Timeline
Four deadlines, announced in the classroom: groups and topics named to the lecturer (one
message per group); the proposal (`DESIGN.md`) in the pull request; the final pull
request, CI green; the group defences.

## Useful links
* [Topic 5](../topic-5/README.md), [Topic 6](../topic-6/README.md), [Topic 7](../topic-7/README.md) — the three stages, on the ATM; their `examples/` folders are the toolbox.
* [textX documentation](https://textx.github.io/textX/) — grammar, scoping, processors, [registration](https://textx.github.io/textX/registration.html) of languages and generators.
* [AGENTS.md](https://agents.md/) — the convention the AI guide follows.
* [Hypothesis documentation](https://hypothesis.readthedocs.io/).
