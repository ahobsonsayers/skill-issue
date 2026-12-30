---
name: writing-changelogs
description: >
  Use when writing, updating, or reviewing changelog entries, GitHub release
  notes, or a release body.
keywords: [changelog, release notes, github release, release body, features, fixes, human readable, changelog entries]
---

# Writing Changelogs

Write changelog notes for a person deciding whether to update and what changed
for them. A human changelog is not an exhaustive commit list. Mention the
important, useful changes and leave the small internal work out.

## Shape

Separate features from fixes with these headings:

- Use `## Features` and `## Fixes`. Omit a section when it has no items.
- Under each heading, give every item a short `###` headline and one short
  paragraph, normally one to three sentences.
- Lead with the user outcome. Do not use `feat:`, `fix:`, PR numbers, commit
  hashes, file names or internal function names.
- A change that is both a feature and a fix goes where its main value sits.
  Do not list it twice.
- Write in plain, factual language. No hype, no superlatives and no filler
  clause about how much easier something is.
- No em dashes or en dashes. No semicolons. Short sentences are fine.

## What to keep and cut

Keep user-visible features and meaningful fixes:

- New things the user can do
- Behaviour changes that affect everyday use
- Fixes for broken or annoying flows, especially data loss, sign-in, logging,
  saving and sync
- Reliability work the user will feel, such as fewer sign-outs or retries

Cut:

- Refactors, dependency updates, CI, tests, docs, formatting and repo chores
- Tiny copy, spacing or colour tweaks unless they fix a real problem
- One item per commit. Merge related commits into one change.
- Internal mechanics such as queue states, table names, endpoints and class
  names, unless the user deals in them directly

## Working method

1. **Find the range.** Find the previous release tag and compare it with this
   release. Read the commit log and the actual diff, plus the README and
   user-facing strings for names and context.
2. **List the user-visible changes.** Group related commits into one change.
   Mark each as a feature or a fix before drafting.
3. **Cut the small stuff.** Drop anything a user would not notice or act on.
   If a release has only small changes, say so in one short line instead of
   padding it.
4. **Draft Features, then Fixes.** Give every item an outcome headline and a
   short paragraph. Say what changed and why it matters, using the words the
   product uses.
5. **Check the result cold.** Every claim must be true to the code and diff.
   Features and fixes must sit under the right heading. No internal names or
   commit jargon. No item describes a change the release does not contain.
6. **Apply available cleanup skills.** Before finishing or posting the notes,
   check whether an installed skill handles humanizing, prose cleanup or
   writing improvement, for example [unslop](../unslop/SKILL.md) or
   [improve-writing](../improve-writing/SKILL.md). Invoke the matching skill on
   the draft if present. Do not assume either exists. Keep only changes that
   preserve the rules here and the project's voice.

## GitHub releases

- Read the current release body first. Update notes with
  `gh release edit <tag> --notes-file <file>`.
- Keep any existing compare or full changelog link at the bottom.
- Do not touch release assets or upload binaries unless asked.
- If the release does not exist yet, write the body to a file first so the
  user can review it.

## Example

```markdown
## Features

### Retry a failed job from the queue

Each failed job now has a Retry action that sends it back to the queue with the
same payload and priority. The original failure stays in the job history.

### Filter the queue by priority

The queue view can now show only one priority level. The filter stays selected
when you reopen the app.

## Fixes

### Queue counts stay in sync after a worker reconnects

The queue view no longer shows stale job counts after a worker comes back.
Counts refresh as soon as the connection returns.
```

## Common mistakes

- Mixing fixes into Features or features into Fixes.
- Listing every commit, refactor or dependency bump instead of the changes a
  user cares about.
- Copying commit subjects such as `feat(queue): ...` into the notes.
- Naming internal code states or classes in user-facing prose.
- Writing a vague heading such as "Improvements" with no concrete outcome.
- Adding filler clauses like "making it easier to..." instead of saying what
  the user can now do.
- Replacing the short paragraphs with a long list of bold-label fragments.
- Skipping the installed cleanup skill step, or assuming a particular skill
  is installed.
- Editing a GitHub release before checking its current body and assets.
