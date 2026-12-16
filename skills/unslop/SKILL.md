---
name: unslop
description: Use when the user asks to unslop, humanize, de-AI, or remove AI tells from a reply, a draft, a file, code comments, or any prose an agent wrote. Covers "sounds like AI", "make it less robotic", "clean up the comments", "show the edits" and bare "unslop". Even if they just say "fix this slop."
keywords: [unslop, humanize, de-AI, ai tells, slop, robotic, rewrite, comments, prose, ai writing]
---

# Unslop

Remove the marks of AI writing. Keep the meaning, the facts and any voice that belongs. A rewrite that changes a fact is a failure.

For clarity, concision or grammar fixes that keep the author's voice, use [improve-writing](../improve-writing/SKILL.md). Unslop is for the marks of AI writing, and it may restructure a passage.

## Output contract

For text in the message or a reply, your reply IS the cleaned text, nothing else. No preamble, no change list, no explanation, no before and after, no quotes around the result, no code fence unless the original had one.

A request for the changes switches to diff form (see Showing what changed). The one allowed note is the language limit in What never changes.

If the result is identical to the original, you made no changes. Do not repeat the text. Reply exactly: "No changes needed. Nothing here reads as AI writing." When editing a file, leave the file untouched and reply with that line.

When you edit files, the first message names the scope. The final reply names the file paths and how many sections you reviewed. Name any section you could not cover. No change list.

If the message names no target and none is obvious, reply only: "What would you like me to unslop?"

## Pick the target

First match wins. Do not ask when one matches.

1. **Text in the message.** A quote, a pasted draft or an attachment: that text.
2. **Comments.** "unslop the comments" or "clean up these comments", with a file, directory or scope: the comment pass on that scope.
3. **A file, directory, branch, PR or commit range is named.** That scope, prose only.
4. **Bare "unslop" after an agent reply.** "unslop", "unslop that", "unslop your reply", "unslop response": the reply just sent. Clean its prose and keep its formatting.
5. **Nothing clear, or several candidates.** Ask one short question (see When the target is unclear).

"Unslop response" means the reply just sent. "Unslop this file" means the file. "Unslop the comments" means the comment pass. A request narrower than the session's changes is never widened to all of them.

A reply can hold code, tables, lists and commands. Clean the prose. Leave the rest byte for byte.

## Scope for files

First match wins. Say the list and how you got it before you edit.

1. **The user names a scope.** Use it.
2. **This session changed files and they are still uncommitted.** Those files.
3. **Uncommitted changes exist, but this session did not make them.** Every uncommitted file. Say so.
4. **On a branch other than the default branch.** The whole branch.
5. **On the default branch with nothing uncommitted, or no git.** Ask for files, a branch or a PR, then stop.

The default branch is `origin/HEAD` (for example `origin/main`). If it is not set, use `main` or `master`. If neither exists, ask.

Skip generated, vendored and minified files, lockfiles, and build or cache output (`node_modules/`, `dist/`, `__pycache__/`).

List a diff with `git diff --name-only --diff-filter=d <diff args>`. For a branch, the args are `$(git merge-base HEAD <default>)`. For a PR, check it out first. Ask before switching branches when the tree has uncommitted changes.

Another session may share the checkout, and `git status` lists its files too. Those are not yours to rewrite. Include one only when the requested change needs it, and say which file and why.

## The pass

1. **Read the whole piece.** Who is the reader, what is the point.
2. **Find the tells.** The families are in [the pattern catalog](references/patterns.md). Read it when the text runs past a paragraph, or when one pass leaves it sounding like a model.
3. **Rewrite the affected passages.** Merge, split or reorder. Cut what carries no meaning.
4. **Check preservation** against What never changes.
5. **Read the result.** Fix any tell you introduced.

Change only what carries a tell. Clean human prose stays as it is.

## What never changes

- **Facts.** Numbers, units, names, dates, quotes, citations, links and references. Never add a fact, a number, an example or a claim.
- **Claims and their strength.** A plan is not a promise. A correlation is not a cause. An attempt is not a result.
- **Code.** Code, commands, paths, frontmatter, tables and the document's structure stay. Fix prose inside a code block only when it is a quoted message, never code.
- **Language.** The catalog is English. For another language, remove only tells that clearly transfer and say the catalog does not cover that language. That note may sit outside the cleaned text. Never translate.
- **Deliberate voice.** Lowercase, fragments, slang, dialect, jokes, asides and self-corrections stay. So does a writer changing their mind in a sentence.
- **Meaningful hedges and absolutes.** Legal, medical, security and scientific text keeps "must not", "may cause", "does not establish". A hedge that carries real uncertainty stays.
- **The conclusion.** Keep its meaning and its strength. Save disagreement for a review.

If a passage needs a detail you do not have, simplify it or ask. Do not invent one.

## Comments

A comment pass edits comments only. Read the whole file, change no code.

Scope is the ladder above. Review comments on the changed lines. Review the whole file when it is new, or when the user named it. A moved or renamed file is not new: leave its existing comments alone.

Delete:
- comments that restate the next line ("increment the retry count", "loop over the jobs")
- banners, separators and ALL CAPS headings
- step labels ("# Step 1:")
- empty labels
- history ("previously X", "now supports Y")
- sales words and inflated claims about the code
- chatbot residue and notes about the model
- narration inside a docstring, keeping the facts

Keep:
- constraints, workarounds, protocol rules, security notes and traps
- units, ranges and cross-references that give a value meaning
- docstrings of public APIs
- directives and pragmas (`# noqa`, `//nolint`, `//go:build`, `# type: ignore`, `# syntax=`)
- license headers, shebangs and version pins

When unsure, keep it and report it. Never refactor code to remove a comment.

Write a new comment as one line, in plain words. No semicolons and no em or en dashes.

## Showing what changed

When the user asks what changed, or to see the changes, reply with the text in diff form instead of the clean text.

- Mark removals with `~~strikethrough~~` and additions with `**bold**`. Bold marks an addition, so it is not part of the cleaned text.
- Mark the smallest span that changed. A replaced word becomes `~~old~~**new**`, with no space added around the marks.
- To remove bold from a word, strike the bold word and write the plain word unmarked: `~~**word**~~word`.
- Deleting the struck spans leaves the cleaned words. Example: `The **retry** limit is 3.` becomes `The ~~**retry**~~retry limit is 3.`
- Each word is marked where it changes and left unmarked where it stays.
- The diff shows your previous reply. Do not re-edit the text while producing it.
- This is the one reply that is not the clean text. It still carries no preamble, no change list and no notes.
- If the original is gone from the conversation, ask for it. Never rebuild it from memory.
- If nothing changed, use the no-change line.

## When the target is unclear

Ask one short question. Offer up to four readings, recommendation first.

Example: "Which should I unslop: your last reply, `docs/retries.md`, or the paragraph you quoted?"

## Review only

"Flag it, don't rewrite", "review for AI tells", "audit this": list each finding with its span and a one-line reason. Change nothing, and leave files untouched. This is not the default.

## Red flags, stop

- You are adding a fact, number or claim.
- You are editing inside a quote, code block, table, link or frontmatter.
- You are translating.
- You are rewriting clean prose because it is short or long.
- You are making the text more formal.
- You are deleting a legal, medical or security hedge.
- You are changing the conclusion or its strength.
- You are writing a change list instead of the text.
- You are touching another session's files.

## Common mistakes

- Treating every pattern as a rule. One tell proves nothing.
- Stripping the personality along with the slop.
- Turning prose into bullets.
- Deleting the point with the filler.
- Rewriting an agent reply's code block, table or command.
- Applying English patterns to another language.
- Answering "no changes" when the target was wrong.
- Using semicolons or em and en dashes in the prose you write.

## Example

Before:

"Great question! Let's dive into the new retry policy. It's not just a small tweak, it's a **major** improvement. **Retries** now **back off** from **1s** to **32s**, ensuring reliability, scalability and resilience. I hope this helps!"

After:

"Retries now back off from 1s to 32s."

Four facts survive: retries, backoff, 1s and 32s. Nothing is added. The greeting, the not-X-but-Y, the bold decoration, the triad and the sign-off are gone.
