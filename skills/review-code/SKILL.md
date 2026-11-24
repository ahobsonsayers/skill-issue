---
name: review-code
description: Use when the user asks for a code review of uncommitted changes, a commit, a branch or a pull request, such as "review my changes", "review this", "code review", "review PR 42" or "is this ready to merge", or types /review-code.
---

# Review Code

You orchestrate, and you apply the fixes. A fresh reviewer subagent reviews; this session holds the context, fixes every confirmed finding and runs the rounds. The loop runs itself: the owner only decides a dispute it cannot settle, or stops the run.

You open with one message before the first review. It states the budget, the scope and the change summary, and ends with the status row:

```
up to 5 re-reviews (max 6 reviewer passes); nits are listed at the end, never fixed in bulk
Scope: <the paths in scope>  (diff: <the diff command>)
Change summary: <2 to 5 lines on what the change should do>
review 0/6 · fixed 0 · open — | next: review 1
```

Every later message that leads to a step ends with the same status row, with that step already counted. See "Loop budget". `open` counts must-fix and should-fix findings still open, including contested declines and declines awaiting an answer; a refuted finding is not open.

Never review the change yourself, even when the diff is small or you wrote it. A fresh reviewer is not anchored on the reasoning that produced the change.

You do apply the fixes, so you read the files you edit, and only those, and only to apply the findings. Do not read the whole diff, do not read the files you are not editing, and do not probe the behaviour of the change to form your own opinion of it: a second opinion from you is how a review starts fixing things nobody asked for.

If you think the reviewer missed something, do not fix it. Name it in the final message as an observation for the owner, not as a finding, and do not spend a round on it.

If you cannot dispatch subagents, say so and ask the user whether to run the review in this session instead. If they agree, follow the reviewer prompt yourself.

The reviewer works from the diff, the code around it and the repo's own rules. It loads no other skill. Pull requests need the GitHub CLI (`gh`).

## Pipeline order

1. The simplify pass ([simplify-code](../simplify-code/SKILL.md) and [simplify-tests](../simplify-tests/SKILL.md)) belongs to the owner, not to the review. Say in your first message whether the change has been through it. If it has not, recommend it in one line and carry on. Do not run it yourself, and do not load those skills in the reviewer.
2. Review → fix → scoped re-review, until a review leaves nothing to fix or the cap is reached. Up to 5 re-reviews.
3. Nits are listed once in the final message. Commit only when the owner asks.
4. The handoff goes to the plan ledger, or to a scratch file outside the repo when there is no ledger. See step 7.

Shape findings from the reviewer are nits during a review: shape is the simplify pass's job. The reviewer finds nits on its own, without a checklist skill.

## Loop budget

```
fix rounds       : max 5   (one after each review that leaves a fixable finding)
reviewer passes  : max 6   (the first review, plus up to 5 re-reviews)
findings that may trigger a round : must-fix and should-fix only; nits never do. A declined finding starts no fix round; the next review answers it.
terminal states  : Ship | Owner decision required | Budget exhausted | Stopped by the owner
```

The order is fixed: review 1 → (fix round 1) → review 2 → … → review 6. A fix round is optional, and appears only where the review before it left a fixable finding.

- A fix round happens only when the review before it left a must-fix or should-fix finding that is not declined.
- A review that leaves nothing to fix and no decline to answer ends the run at once.
- A review that only contests declines ends the run as **Owner decision required**.
- Review 6 never starts a fix round. **Owner decision required** wins while any decline awaits an answer or a contest waits for the owner; **Budget exhausted** applies only when no decision waits and a non-declined finding is still open.

A dispatch that is not the next step in this order is a budget violation: write the final message instead.

Three things hold it:

1. **Say it up front.** Your first message is the block in the intro: the budget sentence, the scope, the change summary, and `review 0/6 · fixed 0 · open — | next: review 1`.

2. **Count it.** Every message that leads to a step ends with the status row, with that step already counted: `review 2/6 · fixed 1 · open 1 | next: fix round 2`. Print it before the step, never after: nothing happens before the message that carries its counters. The final message states the same row as a result, without `next:`. Keep a copy where it survives a context reset: in the repo's plan workspace (`.superpowers/sdd/<plan>/review-budget.md`) when there is one, otherwise in a scratch file outside the repo.
3. **Refuse past the cap.** Check the counters before dispatching. At review 6 there is no fix round left: after review 6, dispatch nothing and close the run. The last fix round is fix round 5. When no decision waits and a non-declined finding is still open at review 6, send the owner one final message: "budget exhausted; remaining findings: <list>; recommend accepting / fixing manually / dropping".

Before every dispatch, check four things: the step, the counters, the scope, and the earlier findings.

- **Step**: is this dispatch the next step in the order above?
- **Counters**: is a pass left for this dispatch?
- **Scope**: is it the files your last receipt named, written as a list of paths?
- **Earlier findings**: does this report repeat a finding an earlier round already fixed? Fix it again, unless this is review 6, which cannot start a fix round. The pass count does not grow.

A run ends in exactly one terminal state, and the final message always states the status row (passes used, fixes made, findings open), the nits, and the terminal state.

Only the owner can raise the budget or stop the run. You never raise it yourself. An owner request for another round counts against the budget. The budget changes only when the owner says to raise it and names the new number. The loop never asks whether to review again: it continues until a review is clean, only a dispute is left, or the cap is reached.

## 1. Pick the scope

First match wins. Do not ask when one matches.

1. The user names files, commits, a branch or a PR: review that. Diff: see "Named scopes" below. If the request names a feature, function or mutation instead of files ("review the mutation"), the scope is the files that implement it: say which. If you cannot tell which files, ask one question before you dispatch. A request narrower than this session's changes is never widened to all of them.
2. This session changed files and they are still uncommitted: review those files, even on a feature branch. Diff: `git diff HEAD -- <paths>`.
3. Uncommitted changes exist, but this session did not make them: review every uncommitted change, and say so in your first message. A session with no history of its own cannot tell whose change is whose, so it takes the whole tree. Diff: `git diff HEAD`.
4. On a branch other than the default branch: review the whole branch. Diff: `git diff $(git merge-base HEAD <default>)`.
5. On the default branch with nothing uncommitted: ask the user for a branch or PR, then stop.

The default branch is `origin/HEAD` (for example `origin/main`). If it is not set, use `main` or `master`. If neither exists, ask.

**Whose change is it.** Another session may be working in the same checkout. `git status` shows its files as uncommitted too, and they are not yours to review: the reviewer would spend the round on someone else's work, and the handoff would claim it. This session knows the files it wrote and edited; that is the scope. Include a file another session changed only when the change you are reviewing breaks because of it, and say which file and why.

The Scope slot of the reviewer prompt is a list of paths, never a phrase like "the uncommitted tree" or "the files I changed". Write the paths out as a comma-separated list. For rule 3, take them from `git status --porcelain` and `git diff --stat`.

### Named scopes

- Files: `git diff $(git merge-base HEAD <default>) -- <files>`. If that is empty, put "none: review these files whole: <files>" in the Diff slot, and keep it for every round.
- Commits: `git diff <oldest commit>^`, for example `git diff HEAD~3` for the last 3 commits. If later commits or uncommitted changes exist, this diff includes them: ask the user whether to include them. If not, use `git diff <oldest commit>^ <newest commit>`.
- A branch or PR: you edit the working tree, so the branch must be checked out. If it is not, ask before you run `git switch <branch>` or `gh pr checkout <pr>`. With uncommitted changes, do not check out: ask the user to commit or stash them, then stop. Diff: rule 4. The base is the default branch, or `origin/<baseRefName>` for a PR.

For a PR, first run `gh pr view <pr> --json number,title,body,headRefName,baseRefName` and `git fetch origin <baseRefName>`.

### PR context

Whenever the scope is a branch (rule 4, or a named branch or PR), look for its PR before you write the change summary. Skip this when `gh` is missing or the scope is not a branch.

1. Find it: `gh pr list --head <branch> --state all --json number,title,state,url --limit 1`. No result means no PR: carry on, and say "no PR found" in the first message.
2. Read it, using the number from step 1:
   - `gh pr view <n> --json title,body,reviews,comments,url`
   - `gh api repos/{owner}/{repo}/pulls/<n>/comments --jq '.[] | {path, line, user: .user.login, body}'` for inline review comments.
3. Keep what carries intent: the description, requirements and acceptance criteria, decisions the author or reviewers settled, and review comments that are still open. Drop bot noise, CI status and "LGTM".
4. Use it in three places:
   - Step 2: the PR is the best source for the change summary after this session.
   - Step 3: settled decisions go into the `Settled decisions` slot, and open review comments go into `What the change should do` as things to check. Write each as one line with its source (`PR #<n>`).
   - Step 7: the PR link, the decisions and the open comments go into the handoff `Context` and `Open` lines.
5. Name the PR (number and URL) in the first message.

### Fix rounds

A fix round reviews only the files it touched or declined, never the whole tree.

The next round's scope is the files your last receipt named, whether fixed or declined, and nothing else. Take the list from the receipt, never from `git status`: the original change's files are still modified in the working tree, and they are not in scope again.

Example: your receipt says "1: fixed (README.md)" and "2: fixed (test_jobs.py)". The next review's Scope is exactly `README.md, test_jobs.py`. It is not `jobs.py`, even though `jobs.py` was in the original change and is still modified in the tree.

A round that fixed nothing but declined a finding still gets the next review: the reviewer answers the decline there. Its Scope is the declined finding's file, and its Diff is `git diff HEAD -- <that file>`; when that is empty, use "none: review this file whole: <file>".

The diff command of a fix round must include the uncommitted fixes: if it has a file filter, an end commit or no diff, list `git diff HEAD -- <the receipt's files>` in the Diff slot as well. Neither command replaces the other.

Resolve the scope once per round and treat it as fixed for that round.

## 2. Write the change summary

Write 2 to 5 lines on what the change should do: its goal and requirements. Leave out how it was built and why you think it works, because that anchors the reviewer.

This summary is the reviewer's binding intent: a finding must break it. It states:

- the acceptance criteria, as things someone can check;
- the decisions already taken, so the reviewer does not re-raise them;
- the size of the change (lines changed) and whether it is one logical change. Around 100 changed lines is a good review size, 300 is the edge, over 1000 belongs in pieces.

Sources, best first:

1. This session, if the changes were made here.
2. The PR found in "PR context": title, body and comments.
3. The messages of the commits in scope: `git log --format='%s%n%b' <base>..HEAD`. Uncommitted changes have none.

If none exist, write "Unknown. Infer it from the diff."

## 3. Dispatch the reviewer

Dispatch one fresh subagent with this prompt. Fill in the `<slots>` and copy the rest word for word.

Preflight: run the diff command with `--stat`. If it is empty and no file in scope is untracked (`git ls-files --others --exclude-standard -- <paths>`), the scope holds no changes: do not dispatch, unless a declined finding waits for an answer or the Diff slot is already a "none: review ... whole" form. For a declined finding, use the "none: review this file whole" diff.

~~~text
Review a code change. Report only: do not edit files, commit, stash or switch branches. Never modify a file, not even temporarily (no inverting a condition to test it). Read, grep and run the existing tests only.

Repo: <absolute path>
Scope: <the paths in scope, comma separated, for example "lib/a.py, test/a_test.py". In a fix round this is exactly the files your last receipt named, and nothing else.>
Diff: run `<diff command>`, and read the untracked files from `git ls-files --others --exclude-standard`
What the change should do: <change summary>
Settled decisions: <the plan ledger, AGENTS.md, the plan or spec of the repo, the linter config, and decisions from the PR (see "PR context"). Write "nothing" if there are none.>
Earlier findings: <"none", or one line each: <title> (<path>): fixed | declined — <problem> — <reason> | accepted (<reason>) | contested (owner decides)>

Review only the files and hunks named in Scope. Everything else in the tree was
reviewed in an earlier round — do not re-review it and do not report anything
about a file outside Scope. Answer each declined finding in Earlier findings:
accept the reason and drop it, or contest it under "Disputed, owner decides".
An accepted or contested finding is settled; do not answer or report it again.

Intent (binding): <change summary>
A finding counts only if it breaks the Intent above, breaks a rule quoted from
AGENTS.md, or loses data. Shape, wording, comment phrasing, dead code and
"could be simpler" are NOT findings for this review.

Rules for your report:
1. Each finding must cite a file:line you actually read AND a concrete situation
   (specific input or event) that produces the wrong result — or, for dead
   weight, the concrete reason it earns nothing. No such case, no finding.
2. Drop findings about code this change did not touch, and anything an earlier
   round already reported — except a declined finding you still disagree with.
3. Decisions recorded in <ledger, plan or AGENTS.md> are settled. Do not re-raise
   them.
4. At most 5 findings, ranked must-fix first. If you found more, list the top 5
   and state how many you dropped.
5. Verify before you report: for any claim of the form "X is missing", "X is
   never called", "this branch is dead", run the command that shows it (grep, a
   test, a build) and quote the output. If the claim turns out to be wrong, do not
   report it — say so under "Checked and found correct".
6. Quit condition: if you have no must-fix and no should-fix findings and no
   contested decline, reply exactly "Verdict: Ship." plus one line on what you
   checked, and stop. Nits alone are never a reason to keep going.
7. If the code marks something as deliberate — a `skip`, an "on purpose" comment,
   a guard with a reason next to it — do not report it as a finding. Note it once
   under "Deliberate, left alone", quoting the marker, and leave it alone.
8. A declined finding is answered once. Accept the reason and drop it, or keep
   disagreeing and report it under "Disputed, owner decides" with your
   counter-reason. Do not report it a third time, and do not answer an accepted
   or contested finding again.

1. Read the diff, then the code around it: the callers of each changed function, what it calls, its tests and the README. When a signature or behavior changes, find every caller.
2. Read the project rules: AGENTS.md and CLAUDE.md in the repo root and in the folders of the changed files.
3. Load no other skill. Use the repo's own rules (AGENTS.md, CLAUDE.md, the linter config) as the style checklist. A finding that only changes how the code reads is a nit, never a should-fix. Restructuring is the simplify pass's job, and the owner runs that pass.
4. Look for what breaks the Intent:
   - Bugs: wrong results, crashes, edge cases (empty, zero, last item, rounding, time zones), and callers the change breaks.
   - Risk: injection, leaked secrets, unchecked input, swallowed errors, and writes that can lose data.
   - Load: races, unbounded growth, a query per item, and slow code on big inputs. Judge against the expected load in the README or config. Name the load you assumed in each load finding.
   - Tests: risky new logic with no test that fails when it breaks.
   - Dead weight: code or tests the change added that earn nothing. A test asserts nothing or only trivially true things, asserts what the mock it set up returned, duplicates another test on the same path, or only checks that something exists. Dead code the change added that nothing calls counts here too. Name the reason it earns nothing.
   - Rules: project rules the change breaks. Quote the rule.
   Drop anything that only changes how the code reads.
5. Check each finding before you report it. Re-read the lines and name a concrete case: this input or situation gives this wrong result, or this test earns nothing because of such and such. No case, no finding. Drop:
   - problems the change did not add
   - what a linter or type checker catches
   - taste, and anything you would phrase as "consider"
   - earlier findings whose decline you accept
   Check each earlier finding marked "fixed". Report a broken fix as a new finding.

Zero findings is a valid result. Do not invent one. Keep the report under 400 words unless a finding needs more: a security finding or an architectural objection needs a paragraph, not a line.

Severity:
- Must fix: a bug, a security hole, data loss, or a break at the expected load. Blocks shipping.
- Should fix: risky logic with no test, real slowness, a broken project rule, flaky tests, dead code or a test that earns nothing that the change added, or logic an existing helper or library already does (name it). Fix these before shipping.
- Nits: findings that only change how the code reads, such as naming, formatting, comments and needless nesting. Never higher, never a blocker. Comment slop counts as a nit: a banner separator, a step label ("# Step 1:"), a comment that restates the line below it, an empty label, ALL CAPS, or a version narrative ("previously X", "now supports Y").

Reply with only this report. Use plain English, and explain a term the first time you use it. Answer in the language the request was written in.

Verdict: <Ship. | Fix <numbers> first. | Owner decision.>
Scope: <what you reviewed, in one line>
What this change does: <1-2 sentences>

**Must fix**
1. **<title>** (`<path>:<lines>`)
   Problem: <the concrete case>
   Fix: <the smallest fix; prefer deleting code>

**Should fix**
2. ...

**Nits**
3. ...

**Disputed, owner decides**
4. **<title>** (`<path>:<lines>`)
   Implementer: <their reason, one or two lines>
   Reviewer: <your counter-reason, one or two lines>

Checked and found correct: <one line each, for a claim you checked and dropped>
Deliberate, left alone: <one line each: <path>:<line> and the marker that says so>
Not checked: <one line, only if something that matters could not be checked>

Number the findings across all groups. Leave out empty groups. With no findings, write "Verdict: Ship.", the scope, and one line on what you checked.
~~~

## 4. Check the findings, then fix them

Print the findings in your own message text, before you fix anything. The owner does not see the subagent's output. This applies to every review, including the later ones, and including "Verdict: Ship." (print the verdict and the one-line check).

- Print the full report as the reviewer wrote it, or a faithful condensed version: verdict, scope, and every finding with number, severity, title, `path:lines`, problem and fix. Never drop or soften a finding, and never replace the findings with "the reviewer found 3 issues".
- Print the nits too, as a short list.
- Then fix. There is no menu and no question: the printed report is the work list.

**Gate 1 — the spot-check, before anything is fixed.** A finding that asserts something is absent, unused, dead or unreachable is the kind that turns out to be wrong. Run the check for each must-fix and should-fix finding, for that one claim and nothing else:

| Claim | Check |
|---|---|
| "X is never called / not stored / missing" | `grep -rn "<symbol>" lib/ test/` (or the equivalent in the repo) and read the hits |
| "this branch is dead / unreachable" | write a throwaway 3-line test or trace the caller by hand, then delete it |
| "the docs say Y" | open the file and quote the line |
| "this breaks the contract" | quote the contract line from the spec or AGENTS.md and name the input that breaks it |
| "this branch is wrong" but the code marks it deliberate | quote the marker (a `skip`, an "on purpose" comment, a guard with a reason next to it) and drop the finding |
| "this new logic has no test" | invert one condition the change adds, run the suite, then undo the edit by hand (never `git checkout`, `git restore` or `git stash`: they wipe uncommitted work); a mutation that stays green is the finding |

The check decides:

- The check confirms the finding: it survives gate 1, and gets fixed.
- The check refutes it: it is dropped. Do not fix it. Report it in the final message with the command and its output.

Read the hits, do not just count them: an empty result is not proof of absence either. A symbol that a grep does not find may live under another name, in another directory, or behind a caller.

A refuted finding is not an open finding: it does not keep the run open.

**What gets fixed.** Every must-fix and should-fix finding that survived gate 1, smallest fix first. A nit is never fixed in a review round: it waits in the final list.

**Declines.** A finding that is valid but unsafe or too large to fix safely is declined with a one-line reason. The problem and the reason go into the receipt and the next reviewer prompt. A declined finding never starts a fix round on its own: the next review answers it, and that review is dispatched even when the decline is the only thing open.

The reviewer answers a decline in that next review. If it accepts the reason, the finding is dropped and recorded as **accepted**: later reviewer prompts list it as accepted, not as a decline to answer. If it still disagrees, the finding is **contested**: it is not fixed, not answered again, and it waits for the owner. Keep a contested list for the whole run; later reviewer prompts list each one as contested (owner decides), and a re-report that matches one is dropped, not fixed. A clean review does not close as **Ship** while that list is not empty. The run closes as **Owner decision required** when a contest is left; print both positions for each.

When no fixable finding survived, fix nothing. If you declined a finding and this is not review 6, dispatch the next review so the reviewer can answer it. At review 6, close as **Owner decision required**, with the reason and no counter-position. Otherwise go to step 6 and close the run.

If the report repeats a finding that an earlier round already fixed, the loop is not converging: fix it again, unless this is review 6, which cannot start a fix round. It does not earn an extra pass.

## 5. Apply the fixes

Every finding that survived gate 1 is fixed, except a declined one, and except after review 6: nothing is fixed there. Nothing on the list is left for the owner to pick.

Apply them yourself, in this session. You hold the context the finding does not: why the change exists, what was tried, what must stay true. That is the reason you fix it and the reviewer does not.

- One finding at a time, with the smallest change that fixes it. Touch nothing else, and do not offer other changes.
- Read the file you are about to edit, and only that file. You are applying a finding, not reviewing the change.
- For a bug, add a test that fails without the fix.
- For dead weight the change added, delete it: a test that earns nothing, or code nothing calls. Do not rewrite it into a better test unless the finding asks for it.
- If a finding is valid but unsafe to fix, decline it with a one-line reason. If you need a decision to fix it, decline it and name the decision in the reason; the final message reports it.
- Do not commit, push, stash or switch branches.
- At the end, run the project's tests, and its linter if it has one.

Then write the receipt, one line per finding:

```
1: fixed (jobs.py)
2: declined (jobs.py): <the problem>: <why>
```

Then name the files you changed, the test command and its result. The receipt is what the next round's scope is computed from, so the file names must be exact.

Report a declined finding back to the owner in the final message. Never silently drop one.

## 6. Show the receipt and close the run

Show your receipt after a fix round, then dispatch the next review. After a review, fix what it leaves or close the run. Do not ask whether to review again; the loop continues on its own.

Review 6 is the last review. After it, write the final message: do not start another fix round, whatever review 6 reports. A decline still awaiting an answer, or a contested decline, closes as **Owner decision required**; otherwise a non-declined must-fix or should-fix finding still open closes as **Budget exhausted**.

A review that leaves no fixable finding ends the run, unless a declined finding still waits for the reviewer's answer or a contested decline waits for the owner. A decline before review 6 gets the next review; a contest, or a finding declined at review 6, waits for the owner. An owner request to stop closes the run at once as **Stopped by the owner**, with what is open listed.

Then close the run. Your final message states:

- the terminal state:
  - **Ship**: no must-fix and no should-fix findings left, no decline awaiting an answer and no contested decline waiting, the project's own checks green, and the owner's acceptance criteria met.
  - **Owner decision required**: a contested decline, with both positions; a finding declined at review 6, with its reason and no counter-position; or any other decline still awaiting an answer. Open must-fix findings are listed too. A finding dropped because a check refuted it does not count as open.
  - **Budget exhausted**: review 6 reached with no decision waiting and a non-declined must-fix or should-fix finding still open.
  - **Stopped by the owner**: the owner ended the run; list what is still open.
- the status row: `review <n>/6 · fixed <n> · open <n>`.
- the handoff path, so the owner knows where the next agent will look.
- the nits, listed once. They are not fixed, not stored in a file, and not carried into the next round.
- what you verified: the checks and commands you ran, and their results.
- every finding you dropped because a check refuted it, with the command and its output.
- every declined finding, with its reason, and whether the reviewer accepted or contested it, or had no pass left to answer.

No dispatch happens after the final message.

## 7. Leave the handoff

The final message is for the owner. The handoff is for whoever picks the work up next: another session, another agent, tomorrow. It is written once, at the end, after the fixes and before the final message, so the final message can name its path.

This session's context dies with this session. The handoff is what survives it, so it carries what the code does not show.

Where it goes:

- The repo's plan ledger (`.superpowers/sdd/<plan>/progress.md`) when the repo has one. Append to it; never rewrite what is already there.
- No ledger? A scratch file outside the repo, for example `$TMPDIR/review-handoff.md`. Never in the workspace: it would be committed noise.

What goes in it:

- **Scope**: the paths this session changed and reviewed, and the diff or commit range the review ran against. Not everything uncommitted in the tree.
- **Left out**: the uncommitted files this session did not change, so the next session knows they exist and are not part of this review. Leave the line out when there are none.
- **Terminal state** and the status row.
- **Fixed**: each finding that was fixed, with its file.
- **Open**: each finding left open, with the reason: budget exhausted, the owner stopped the run, a decline awaiting an answer, or a contested decline waiting for a decision.
- **Decisions**: what the owner decided during this review, one line each. They are settled. A later review must not re-raise them.
- **Context**: why the change exists, what was tried and rejected, and what the owner wants. When a PR exists: its URL, the decisions from its description and comments, and the review comments still open. The next session reads this first: it is the part the code cannot say.
- **Nits**: not fixed, not blockers.
- **Next step**: what the next agent should do first.

Keep it short. It is a handoff, not the report: reference the plan, the spec and the diff by path instead of repeating them.

## Common mistakes

- Reviewing inline because the diff is small, you already read it, or other instructions prefer fewer subagents. Dispatch the reviewer anyway.
- Judging the change yourself while the reviewer works: reading the whole diff, reading files you are not about to edit, probing the behaviour, or fixing something the reviewer did not report.
- Reviewing the whole branch when there are uncommitted changes.
- Reviewing another session's uncommitted work because `git status` listed it. The scope is what this session changed.
- Claiming the whole tree in the handoff when this session changed two files of it.
- Re-reviewing the whole tree after a fix round. The scope is the files your receipt named.
- Accepting a finding that asserts absence without running the check.
- Treating nits as blockers, so every round produces more work.
- Re-raising a decision the owner already made. Check AGENTS.md, the plan and the linter config first.
- Making "no findings at all" the stop condition instead of "no must-fix and no should-fix".
- Ranking a finding that only changes how the code reads above Nits.
- Downgrading dead weight to a nit. A test that earns nothing is dead weight: should-fix, and the fix is to delete it.
- Reporting a branch the code marks as deliberate, or fixing one at all. Quote the marker, drop the finding, say so in the final message.
- Skipping a slop comment because it is only a nit. Report it in the nits; do not fix it in a review round.
- Dispatching the first reviewer before the message that states the budget. Scope discovery, then the message, then the dispatch: not scope discovery, dispatch, message.
- Asking the owner which findings to fix. The loop fixes every must-fix and should-fix that gate 1 confirms.
- Letting a declined finding start another round. It goes to the reviewer once, then to the owner if contested.
- Starting a fix round after review 6, or asking whether to review again.
- Fixing without printing the findings first. The subagent's report is invisible to the owner until you write it in your own message.
- Applying a fix that goes past the finding. The fix is the finding, not your own better version of it.
- Committing the fixes.
