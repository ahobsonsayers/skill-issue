---
name: simplify-code
description: Use when asked to simplify, clean up, refactor, or tighten code, or to strip unneeded comments; or after writing or changing code that may be more complex than needed.
---

# Simplify Code

Refine code for clarity and maintainability without changing behavior. Readable and explicit beats short and clever. Follow the project's own conventions (`AGENTS.md`, linter config) and the [code-style](../code-style/SKILL.md) skill.

## Scope

Pick the first rule that matches:

1. **The user names a scope** (files, directories): use it.
2. **The user asks for the whole branch:** all changes on the branch vs `main`, plus uncommitted and untracked files.
3. **Default:** uncommitted changes (modified, staged, untracked per `git status`).
4. **No uncommitted changes, on a branch other than `main`:** the whole branch vs `main`.
5. **No uncommitted changes, on `main`, or no git:** ask the user what to simplify.

List branch files with `git diff --name-only --diff-filter=d $(git merge-base HEAD main)`, plus `git ls-files --others --exclude-standard` for untracked files. Use `master` or `origin/HEAD` if `main` does not exist.

Always skip generated, vendored, and minified files, lockfiles, and build or cache output (`__pycache__/`, `node_modules/`, `dist/`).

Skip the simplification (not the comment pass) when:
- The code is already clean. Do not simplify for its own sake.
- You do not yet understand what it does.
- The simpler version would be measurably slower in performance-critical code.

## Process

1. Find the code in scope.
2. Run the tests for a baseline. Find the command in `AGENTS.md`, the README, a `Taskfile`/`Makefile`, or CI config. If there are no tests, use the project's linter or build. If there is no check at all, tell the user. If the baseline already fails, say so and stop.
3. Before changing or removing anything, find out why it exists: what calls it, what edge cases it handles, whether an old constraint still applies (Chesterton's Fence). If unclear, read more context first.
4. Make one code simplification at a time (comment deletions are not simplifications). Run tests after each. If they fail, undo that change by editing the file back. Never use `git checkout`, `restore`, `stash`, or `reset` to undo: uncommitted work in the tree is the user's. Never commit.
5. Do the comment pass (below) once, then run the tests once, plus the linter and build if the project has them.
6. Confirm the result is simpler: fewer branches, less nesting, or fewer concepts to hold in mind, not just different. A longer but flatter version counts.
7. Report: files changed, test result, and every comment you kept that needs more than two lines or that you were unsure about (write "none" if there are none).

Do not mix refactoring with feature or bug-fix work.

## What to simplify

- No nested ternaries. Use `if`/`else` or `switch`.
- Remove abstractions that do nothing. Keep helpful abstractions and separation of concerns. Do not merge unrelated concerns to save lines.

## Comments

The comment pass runs even when the code is clean. Review the comments on the lines in the diff of each file in scope, including trailing comments. For new files and files the user named, review the whole file. Include Dockerfiles and config files.

Delete comments that narrate the code: what it does, step labels, banner separators, ALL CAPS shouting, package justifications, history. Keep a comment only if the code would invite a wrong change without it: a non-obvious constraint, counter-intuitive workaround, security note, protocol rule, or trap. Git log owns history.

Never delete these, even though they look like comments:
- License headers and shebangs.
- Directives and pragmas: `# syntax=`, `# noqa`, `//nolint`, `# type: ignore`, `//go:build`, `# hadolint ignore`.
- Version pins on pinned dependencies (`uses: actions/checkout@<sha> # v4`) and `renovate` annotations.
- Docstrings of public APIs. Trim narration inside them, not the docstring.

When unsure: if you can tell what the comment does and it only narrates, delete it. If you cannot tell what it does or what reads it, keep it and report it.

A kept comment is one line. Use two only when the second carries a new fact. If a real constraint needs more, keep it and tell the user. Do not move it to another file.

State the present constraint, never the rejected alternative. Write "must preserve submission order: workers assume FIFO", not "previously X" or "we chose A over B". Delete rejected alternatives, and offer to move them to a decision doc (`AGENTS.md`).

## Red flags — stop and reconsider

- A simplification needs test changes to pass. You likely changed behavior.
- The "simplified" code is longer or harder to follow.
- You rename to match your taste, not project convention.
- You remove error handling to make code look cleaner.
- You batch many simplifications into one hard-to-review change.
- You edit code outside the task scope.

## Common Mistakes

- Deleting a directive, pin comment, or license header because it looks like a comment.
- Undoing a failed change with `git checkout`, `restore`, or `stash`, which wipes the user's uncommitted work.
- Running the full tests after every single comment deletion. Do one run after the comment pass.
- Moving long comments into a README or other file nobody asked for.
- Editing generated files, vendored code, or lockfiles because `git status` lists them.
