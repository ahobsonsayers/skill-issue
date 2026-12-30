---
name: writing-readmes
description: >
  Use when creating, updating, reviewing, or simplifying README.md or
  CONTRIBUTING.md.
keywords: [readme, readme.md, contributing, documentation, open source, markdown, voice, structure]
---

# Writing READMEs

A README is written for the person deciding whether to use the project and how
to get it running. `CONTRIBUTING.md` is written for someone changing the code.
Write by hand and keep it concrete. Every line should help a reader understand,
choose, use or trust the project.

## README vs CONTRIBUTING.md

Put user-facing information in `README.md`:

- What it is and why it exists
- Install, run and first-use commands
- Features, examples, screenshots and configuration
- Safety, limitations and common questions

Put contributor information in `CONTRIBUTING.md`:

- Local development setup and signing
- Build, run, test, lint and format commands for contributors
- Pull request checks and expectations
- House rules and links to `AGENTS.md`

End the README with one short pointer to `CONTRIBUTING.md` when it exists. Do
not duplicate contributor setup in both files.

Exception: when running from source is how users consume the project (a CLI,
library, boilerplate or self-hosted tool without a package), put the install
and run commands in the README as usage. Keep contributor-only checks and
release steps in `CONTRIBUTING.md`.

## Voice

- Plain, direct, factual. Write like a person explaining the project to another
  person.
- A README is a scan-friendly reference, not an essay or a book. Keep paragraphs
  to one to three sentences. Use bullets or numbered steps when they are easier
  to scan. Long narrative blocks are a defect.
- First person is normal for motivation: "I built this because...", "I prefer
  to spin up services in Docker..." Use "I" and "me" only where it makes sense
  to talk about the author specifically, such as motivation or thanks. Most of
  the README is about the project, not the author.
- When the author gives their reason for building the project, keep their
  wording and scope. Do not widen it into a value claim they did not make.
- Contractions are fine. Short sentences are better than formal prose.
- Warm, friendly tone fits personal projects: direct address ("Please open
  issues...", "Give it a star!"), light humour, a pun or playful aside, an
  occasional emoji or exclamation mark. Keep it a light touch, not a
  performance. Serious tools stay plain.
- Be honest about limitations, risk and unofficial access. Say what can break.
- Use exact commands, paths, values and versions. Do not invent features.
- No em dashes or en dashes. Use commas, colons, parentheses or separate
  sentences. A spaced hyphen - like this - is fine. No semicolons either.
- Open with something concrete. "A Docker image that boots the app..." or "A tool to watch listings..." fits. Avoid vague openers such as "A tool that helps you..." with no clear subject or outcome.
- No marketing copy or generic AI phrases: "seamless", "powerful", "leverage",
  "whether you're X or Y", "in today's fast-paced world".
- Keep personal flourishes when they carry meaning: a banner, a `Why the name?`
  FAQ entry, a short origin story, or a small note about how the project is used.

## Working method

1. **Inspect before writing.** Read manifests, scripts, entry points, tests,
   existing docs and the current README. Find the real install command, main
   workflow, platform limits and contributor flow. Do not guess.
2. **Decide the reader.** A user installing an app, a self-hoster running a
   container, a developer importing a library and an agent calling a CLI need
   different first steps.
3. **Choose the smallest shape that works.** Start with the project type's
   normal path, then add sections only where they prevent confusion or misuse.
4. **Draft in reader order.** Put the plain value first, then the shortest path
   to a useful result, then common usage, boundaries and optional reference.
   Put the most common command or import near the top.
5. **Cut before finishing.** Remove repeated summaries, generic feature dumps,
   badge noise, copied `--help` tables and sections that only restate a nearby
   paragraph. Move deep reference to `docs/`.
6. **Check the result cold.** Can a newcomer say what this is, whether it fits,
   how to start, and what could go wrong? Run or inspect examples where
   practical. Check every relative link and image path.
7. **Apply available cleanup skills.** Before finishing, check whether an
   installed skill handles prose cleanup, humanizing or writing improvement.
   Invoke it if present. Do not assume a particular skill exists. Keep only
   changes that preserve the rules here and the project's voice.

## Structure

Choose sections because the project needs them, not to fill a template. A
normal order is:

1. **Name and one-line description.** H1 is the product or app name, even when
   the repo name differs.
2. **Logo or banner and optional badges.** Use these when they exist or add
   useful package, build or license links. Not required. Keep badge rows short.
3. **Short intro or `## Why`.** One or two sentences on what it does and who it
   is for. Add `Why` when the motivation or gap it fills matters. Open with what
   was built, give the alternatives or gap, then close with the author's own
   reason. Do not repeat the one-line description in a slower overview.
4. **Quick start, Run or Install.** Get the user to a working result with the
   shortest useful command. For apps, put the install link or badge near the top.
   For Docker tools, show `docker run` or compose. For libraries, show install
   and a minimal example.
5. **Features.** Short bullet list, normally 4 to 7. Lead with the benefit.
   Skip when the intro already explains enough.
6. **Usage or examples.** One real end-to-end example is better than fragments
   or a feature catalogue. Apps get screenshots. Libraries get code. Tools get
   a command and expected result.
7. **Configuration.** Put this after the first working run. Use an example config
   or a table for environment variables.
8. **How it works.** Use for non-obvious systems, safety rules or surprising
   behaviour. Numbered steps work well. Skip architecture tours by default.
9. **FAQ or Troubleshooting.** Real questions and common failures only.
10. **Safety or Disclaimer.** Put account risk, unofficial status, rate limits
    and destructive warnings where the user will read them.
11. **Contributing.** One short link to `CONTRIBUTING.md` when present.

Optional sections: `Requirements`, `Acknowledgements`, `Credits`, `Known
limitations`, `Why the name...`. Skip a section rather than filling it with
boilerplate.

Default visual style: left-aligned H1 with an optional banner, logo or badges.
Do not add a centered title block, nav-link row or closing call-to-action block
unless the project already uses one. Keep the project's existing visual identity.

## Section notes

- **Requirements:** only non-obvious needs such as a device, `/dev/kvm`, Docker,
  Task, a spare account or an API key. Skip standard language setup.
- **Features:** concrete outcomes, not internal implementation. Explain what the
  user can do. Longer feature lists belong in docs.
- **Commands and examples:** show the command before explaining it. Make blocks
  copy-paste ready, with language tags and no `$` prompt. Use realistic values.
  Placeholders must be obvious and required imports or setup included.
- **Configuration:** table columns should be variable, default and purpose.
  Keep large reference tables at the end.
- **Acknowledgements:** use one bullet per project or source: link the name,
  then give a brief description of what it was used for. Place it before
  `Disclaimer`. Example:
  `- [acme-tool](https://example.com/acme): helped with job payload
  validation.`
- **Disclaimer:** use `Disclaimer` rather than a vague heading such as
  `Good to know` for unofficial status, account risk and breakage warnings.
- **Callouts:** use GitHub notes, warnings and tips for important exceptions.
  Bold lead-ins such as `**Note:**` are also fine.
- **Screenshots and media:** use a few meaningful ones that live in the repo.
  Do not use a screenshot as the only explanation of required steps.
- **Lists and tables:** Do not force every section into bullets: choose
  whichever is faster to scan. Use a table only when it is shorter or clearer
  than the text.
- **Table of contents:** only for long READMEs with many sections. GitHub shows
  an outline already.
- **Repo trees:** skip unless navigation is the point.
- **Length:** simple apps and tools are often 20 to 60 lines. Complex
  self-hosted tools or libraries with real configuration can be longer. Aim for
  the shortest README that remains complete for first use.
- **Licensing:** link `LICENSE` if useful. Never add a standalone License
  section.

## Rewriting an existing README

- Keep the strongest material and the project's voice. Rewrite around working
  commands, examples and useful sections instead of replacing everything.
- Move maintainer content such as release steps, CI secrets and debug guides to
  `CONTRIBUTING.md` or `docs/`, then leave a link. Do not silently delete it.
- Do not remove decoration the author chose, such as badges or banners, unless
  asked.
- Check that removed or rewritten commands still match the current code.

## Avoid

- Release versioning, CI, signing secrets and maintainer workflow details in a
  user README.
- A `Development` section in an app README when the details belong in
  `CONTRIBUTING.md`.
- Duplicating `CONTRIBUTING.md`, docs pages, changelogs or license text.
- Full feature specifications, exhaustive file trees and step-by-step tutorials.
- Long configuration dumps before the user has run the project once.
- Empty headings copied from another project's README.
- Unverified examples, dead links or missing image paths.
