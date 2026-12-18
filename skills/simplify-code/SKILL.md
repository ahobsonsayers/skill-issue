---
name: simplify-code
description: Use when asked to simplify, clean up, refactor, or tighten code, or to strip unneeded comments; or after writing or changing code that may be more complex than needed.
---

# Simplify Code

Refine code for clarity and maintainability without changing behavior. Readable and explicit beats short and clever. Follow the project's own conventions (`AGENTS.md`, linter config) and any code style or preference guidelines you have, such as a style skill or style guide. This is not a style pass: read the guidelines so your changes do not violate them. Project guidelines win over your own taste.

## Scope

First match wins. Do not ask when one matches, except where "Named scopes" says to ask. The result is a list of file paths. Say the list and how you got it before you edit.

1. **The user names a scope:** use it. See "Named scopes".
2. **This session changed files and they are still uncommitted:** those files, even on a feature branch.
3. **Uncommitted changes exist, but this session did not make them:** every uncommitted file (modified, staged, untracked). Say so. A session with no history of its own cannot tell whose change is whose.
4. **On a branch other than the default branch:** the whole branch.
5. **On the default branch with nothing uncommitted, or no git:** ask for a branch, PR or files, then stop.

The default branch is `origin/HEAD` (for example `origin/main`). If it is not set, use `main` or `master`. If neither exists, ask.

List the files of a diff with `git diff --name-only --diff-filter=d <diff args>`, plus `git ls-files --others --exclude-standard` for untracked files. For the whole branch the diff args are `$(git merge-base HEAD <default>)`.

Always skip generated, vendored, and minified files, lockfiles, and build or cache output (`__pycache__/`, `node_modules/`, `dist/`).

### Whose change is it

Another session may be working in the same checkout, and `git status` lists its files as uncommitted too. Do not simplify them. This session knows the files it wrote and edited: that is the scope. Include another session's file only when your change needs it, and say which file and why.

### Named scopes

- **Directories or files:** use them. Add "whole file" for the comment pass, as in "Comments".
- **Commits:** `git diff --name-only --diff-filter=d <oldest>^ <newest>`. Only the files those commits touched.
- **A branch or PR:** you edit the working tree, so the branch must be checked out. If it is not, ask before you run `git switch <branch>` or `gh pr checkout <pr>`. With uncommitted changes, do not check out: ask the user to commit or stash, then stop. The base is the default branch, or `origin/<baseRefName>` for a PR (`gh pr view <pr> --json baseRefName`, then `git fetch origin <baseRefName>`).
- **A feature, function or mutation instead of files:** the files that implement it. Say which. If you cannot tell, ask one question. A request narrower than this session's changes is never widened to all of them.

When the scope is a branch, look for its PR (`gh pr list --head <branch> --state all --json number,title,url --limit 1`) and skim its description and open review comments. They show what the change is for, so you do not simplify away something on purpose. Skip this when `gh` is missing.

Skip the simplification (not the comment pass) when:
- The code is already clean. Do not simplify for its own sake.
- You do not yet understand what it does.
- The simpler version would be measurably slower in performance-critical code.

## Process

1. Find the code in scope. Read the code style and preference guidelines for its languages before you change anything, so that no simplification breaks them: `AGENTS.md` and the files it points to, linter config, and any style skill or guide.
2. Run the tests for a baseline. Find the command in `AGENTS.md`, the README, a `Taskfile`/`Makefile`, or CI config. If there are no tests, use the project's linter or build. If there is no check at all, tell the user. If the baseline already fails, say so and stop.
3. Before changing or removing anything, find out why it exists: what calls it, what edge cases it handles, whether an old constraint still applies (Chesterton's Fence). If unclear, read more context first.
4. Make one code simplification at a time (leave comments to the comment pass in step 5). Run tests after each. If they fail, undo that change by editing the file back. Never use `git checkout`, `restore`, `stash`, or `reset` to undo: uncommitted work in the tree is the user's. Never commit.
5. Do the comment pass (below) once, then run the tests once, plus the linter and build if the project has them.
6. Confirm the result is simpler: fewer branches, less nesting, or fewer concepts to hold in mind, not just different. A longer but flatter version counts.
7. Report: files changed, test result, and every comment you kept that needs more than two lines or that you were unsure about (write "none" if there are none).

Do not mix refactoring with feature or bug-fix work.

## What to simplify

- No nested ternaries. Use `if`/`else` or `switch`.
- Never inline a named variable into a call or chain to save a line. Style rules like assign-then-use or no nested calls beat shorter code. Do not use a construct the guidelines forbid, such as a comprehension or a ternary, because it is shorter.
- Remove abstractions that do nothing. Keep helpful abstractions and separation of concerns. Do not merge unrelated concerns to save lines.
- Comments: shorten them. Keep the fact, cut every word it does not need.

## Comments

The comment pass runs even when the code is clean. Review the comments on the lines in the diff of each file in scope, including trailing comments. For new files and files the user named, review the whole file. Include Dockerfiles and config files. A moved or renamed file, or code moved into a new file, is not new code: leave its existing comments alone and review only lines the author really added.

Default is **keep**, then shorten. Comments are the author's, and a reader finds them useful more often than not. Delete only these kinds: step labels, banner separators, ALL CAPS shouting, package justifications, history ("previously X"), comments that are wrong or stale, and pure echoes of the next line (`# increment i`, `# loop over users`).

Always keep:
- A non-obvious constraint, workaround, security note, protocol rule, or trap.
- The **rule or intent** behind logic that takes effort to decode.
- Trailing comments that give meaning, units, or cross-references to a value or argument (`"pool_timeout": 30,  # Seconds to wait for a free connection`). They are documentation, not narration, even when the name hints at it.
- Short plain-language comments that summarize a block so it is faster to skim, even if the code is readable. Only delete them if they are wrong.

Do not rewrite or collapse code only to remove the need for a comment, or to save lines (for example, folding a multi-line dict or call onto one line). The author's layout is their style.

Never delete these, even though they look like comments:
- License headers and shebangs.
- Directives and pragmas: `# syntax=`, `# noqa`, `//nolint`, `# type: ignore`, `//go:build`, `# hadolint ignore`.
- Version pins on pinned dependencies (`uses: actions/checkout@<sha> # v4`) and `renovate` annotations.
- Docstrings of public APIs. Trim narration inside them, not the docstring.

When unsure, keep it. If you want to delete a comment that is not clearly in the delete list above, keep it and mention it in the report instead.

Write new comments as one line. Use two only when the second carries a new fact. Shorten an existing comment that runs longer than its fact, even when you keep it. Keep the fact and cut the words. Never merge two separate facts into one dense line. If a real constraint needs more, keep it and tell the user. Do not move it to another file.

Write short simple sentences. Never use semicolons or em or en dashes in a comment. Split a long sentence into two instead.

State the present constraint, never the rejected alternative. Write "must preserve submission order: workers assume FIFO", not "previously X" or "we chose A over B". Delete rejected alternatives, and offer to move them to a decision doc (`AGENTS.md`).

## Red flags — stop and reconsider

- A simplification needs test changes to pass. You likely changed behavior.
- You fold a named variable into a call or chain to save a line. Style guidelines often say assign first and forbid nested calls and call chains. Keep the variable.
- You skipped the style guidelines, or your change goes against them.
- The "simplified" code is longer or harder to follow.
- You rename to match your taste, not project convention.
- You change blank lines or spacing that the formatter accepts. Those are the author's style.
- You delete a short, accurate comment only because it restates the code or the name. Leave it unless it is wrong, stale, history, banner noise, or a pure echo of the next line.
- You delete many comments in one pass. A large comment deletion count means you are being too aggressive: re-read each one against "Always keep".
- The "simplified" version is harder to read for the author or reviewer, even if it is shorter.
- You remove error handling to make code look cleaner.
- You batch many simplifications into one hard-to-review change.
- You edit code outside the task scope.

## Common Mistakes

- Deleting a directive, pin comment, or license header because it looks like a comment.
- Undoing a failed change with `git checkout`, `restore`, or `stash`, which wipes the user's uncommitted work.
- Running the full tests after every single comment deletion. Do one run after the comment pass.
- Deleting a comment that states the rule behind hard-to-read logic because it "describes what the code does". It explains the intent.
- Moving long comments into a README or other file nobody asked for.
- Editing generated files, vendored code, or lockfiles because `git status` lists them.
- Simplifying another session's uncommitted files because `git status` lists them. The scope is what this session changed.
- Simplifying the whole branch when this session's own uncommitted changes exist.
