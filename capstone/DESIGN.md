# `<Language name>` — design

**Group:** <name> (<GitHub account>), <name> (<GitHub account>), … — repository `<account>/introduction-to-dsl-compilers`

<!-- Keep the section names: the review and the defence follow them. Replace every <…>.
     The proposal is this file with "Intention", "Example programs" and "Constraints"
     filled in; the rest may be sketches until the proposal is approved. -->

## Intention
<!-- Who writes programs in this language, what a program describes, what the language
     does for its user that a library call or a config file would not. Three precise
     sentences. Then one sentence of non-goals: what the language refuses to be. -->

**Users:** <…>

**A program describes:** <…>

**What the language does with it:** <…>

**Non-goals:** <…>

## Example programs
<!-- At least three, in the language, each with one sentence of meaning. Together they
     use every construct of the grammar; one is realistic, one is minimal. The same
     files live in examples/valid/. -->

### `examples/valid/<minimal>.<ext>` — <one sentence>
```
<program>
```

### `examples/valid/<realistic>.<ext>` — <one sentence>
```
<program>
```

### `examples/valid/<awkward>.<ext>` — <one sentence: the program that needs escaping in the target>
```
<program>
```

## The model
<!-- One row per textX rule. "Kind": object rule / abstract rule / match rule. For every
     attribute: its type, whether it is a reference ([Rule]) or containment, and its
     multiplicity. The grammar file is the truth; this table is how a reader learns it. -->

| Rule | Kind | Attributes | Meaning |
|------|------|------------|---------|
| `<Program>` | object | `name=ID`, `<items>*=<Item>` | the whole file |
| `<…>` | | | |

## Constraints
<!-- Numbered. "Enforced by": grammar / textX (reference resolution) / object processor /
     model processor. At least three rows are processors; at least one object processor
     and one model processor. The number is the order of checking when a program breaks
     several rules. For a processor that checks what the grammar could express, add a
     sentence of why below the table. -->

| # | Rule, in words | Enforced by | The error points at | The message names | Invalid example |
|---|----------------|-------------|---------------------|-------------------|-----------------|
| 1 | <…> | model processor | <the object> | <the word(s)> | `examples/invalid/<…>.<ext>` |
| 2 | <…> | object processor | | | |
| 3 | <…> | | | | |

## Translation
<!-- What is produced, in which notation, and what the user does with it. For an
     interpreter: the input and the shape of the trace. For generated code: how it is
     built and run. Visitor or template, and why. The escaping function for the target. -->

**Target `<name>`** (`textx generate <file> --target <name>`): <…>

## Decisions
<!-- Three to five choices that could have gone another way, each with the alternative
     and the reason. Undeclared names, order, what is ignored vs. an error, ... -->

* <…>
* <…>
* <…>
