![FORMA OBSCURA](docs/forma-obscura.svg)

# Forma Obscura

[中文](README.md) · [Download the skill](https://github.com/jose070805/forma-obscura/releases/download/v1.1.0/forma-obscura.zip) · [Read the method](skills/forma-obscura/SKILL.md)

**What do you notice first? What do you discover a moment later?**

A gap between two letters can hold a landscape. Return to the same frame with one object missing, and years may have passed.

Forma Obscura is an art direction skill for Codex. It helps with editorial composition, Chinese and Latin typography, posters, title sequences, architecture boards, portfolios and web design. For critique, it links an observation to a test. For production, it asks the agent to check the actual work at its intended viewing size.

## Chinese type direction · v1.1

[Chinese guide and exercises](skills/forma-obscura/references/chinese-type.md) · [Doubao Work ZIP](https://github.com/jose070805/forma-obscura/releases/download/v1.1.0/forma-obscura-doubao.zip)

Compare glyphs at the same visible height, refine a single stroke and proof the result. Includes four original written exercises and a Chinese lettering prompt. Font files and private collections are excluded.

## Install

Send this to Codex.

```text
Use $skill-installer to install https://github.com/jose070805/forma-obscura/tree/main/skills/forma-obscura
```

For manual installation, extract the ZIP above into `$CODEX_HOME/skills/` (default `~/.codex/skills/`). Check for `skills/forma-obscura/SKILL.md`. Start a fresh session and invoke `$forma-obscura`.

## Try it

> Use $forma-obscura to revise this cover. Keep the photograph and title. Let the distance between two words suggest the distance between the characters. Check at thumbnail size and keep the type editable.

> Use $forma-obscura to review the opening titles. Find the first moment when a viewer can finish reading the title. Give editing notes only.

## Four studies

| [01　Interval](skills/forma-obscura/references/plates/interval.svg) | [02　Afterimage](skills/forma-obscura/references/plates/afterimage.svg) |
| --- | --- |
| ![A dot between letters](skills/forma-obscura/references/plates/interval.svg) | ![A light core in a dark ring](skills/forma-obscura/references/plates/afterimage.svg) |
| At 160 px, does the dot split the word? | Does the center still hold in grayscale? |
| **03　Two baselines** | **04　Return** |
| ![Chinese and Latin forms](skills/forma-obscura/references/plates/two-baselines.svg) | ![Three frames with a fixed horizon](skills/forma-obscura/references/plates/return.svg) |
| Do the two blocks look equally heavy? | Hide the timestamps. Which frame suggests an absence? |

## Use your own collection

The method and four vector studies ship with the skill. The optional offline search script requires Python 3.9+ and uses the standard library. Rendering and editing depend on the tools available to your agent.

From the installed skill folder, try the following.

```sh
python -X utf8 scripts/pick.py -k notes "negative space"
python -X utf8 scripts/pick.py -k motion repeat
python -X utf8 scripts/pick.py --check
```

Point `--root` or `FORMA_OBSCURA_LIBRARY` at a folder with a [catalog](skills/forma-obscura/references/catalog.md). The script reads local files without network access. Selected results and images can enter your agent session, so only share material appropriate for that session.

Run the tests from the repository root with `python -m unittest discover -s tests`.
