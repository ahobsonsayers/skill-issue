# skill-issue

A **public** collection of skills for LLM coding agents. Markdown-first; scripts only when a skill needs executable helpers. No build, test framework, lint, or CI: validate a skill by re-running it against a real task, or with dry-run subagents in a scratch git repo.

## Public content policy

Everything pushed is public at once. A leak means a history rewrite, a force-push, and a GitHub Support purge, so check before you commit.

- **No personal info**: no hostnames/URLs, usernames, account names, database/endpoint names, household services, or your own deployments. If a skill contains, needs, or is unsure about personal info, it does not belong here.
- **Public APIs are fine** if every credential is an env var and nothing identifies your accounts.
- **Examples are fictional, generic, and jobs-only.** Use one made-up project, a job-submission API: `Job`, `Queue`, `Client`, `submit_job`, `get_job`, `cancel_job`, `job_id`, `priority`, `payload`, `timeout`, `JOB-001`, env prefix `JOBS_`. Never use names from real work, and never mix in other domains (invoices, projects, reports, images).
  - An example shows the rule and nothing else. Never copy code the user pastes or mimic its names or shape: rewrite it as a different jobs example. Cover other forms of the rule in prose.
  - When you touch a skill, rewrite any of its examples that look lifted from one real project.
  - Exceptions: a skill about a public tool or API uses that tool's own sample values (`omdb`). A skill whose subject is not application code (tool config, prose) uses neutral placeholders (`acme`, `example.com`).
- **Taste is fine, identity is not**: opinionated style rules are welcome, written as generic rules anyone could adopt. No `## User Preferences` section, no wrapper CLIs, private file layouts, or setups that only exist on the author's machine. Style rules yield to a project's own config.
- **Before finishing a skill**, scan it for real names, personal setups, and non-generic examples. Fix any hit.
- Decide scope before creating a skill. Moving one out later costs commits in two repos.

## Never write to `~/.agents/skills/`

It holds symlinks to `skills/*/`, managed by `task`. Edits there are overwritten on the next `task install`.

- New or edited skills go in `skills/<name>/SKILL.md`. Changes show up through the symlink at once.
- Run `task install` only after adding or removing a skill directory. It runs `git pull`, so if pulling is not allowed, symlink the new skill by hand: `ln -sfn "$PWD/skills/<name>" ~/.agents/skills/<name>`.

## Commands (go-task, `Taskfile.yaml`)

- `task install`: runs `remove`, then `git pull`, then symlinks `skills/*/`. `git pull` fails or merges on a dirty or diverged tree.
- `task install:relative`: uses `ln -sfr`, which does **not** work with macOS `ln`. Use `task install` on macOS.
- `task remove`: removes only the symlinks for skills present in `./skills/`.
- `task clean`: removes broken symlinks.
- Bare `task` only lists tasks. There is no default task.

## Structure

- `skills/<name>/SKILL.md` is required. Frontmatter `name` must equal the directory name, because the symlink is named after the directory.
- `skills/<name>/references/*.md` holds deep dives. Say in `SKILL.md` **when** to read each one (`code-style` maps file types to `references/<language>.md`).
- `skills/<name>/scripts/*` only when a skill needs executable helpers.
- `evals/<name>/evals.json` holds a skill's eval cases (agentskills.io format), with fixtures in `evals/<name>/files/<eval_name>/`. Never inside `skills/<name>/`: `task install` symlinks that folder, so evals would ship to every install. Not tracked: run output (`*-workspace/`).
- No templates or config files inside skill directories.
- Keep `SKILL.md` under ~500 lines / 5k tokens.

## Writing skills

- `description` states **when** to use the skill ("Use when…") with trigger phrases. That drives activation. It does not summarize the workflow, because an agent that reads the summary follows it instead of the skill. The spec's "what" is the one-line purpose, not the steps. Extra frontmatter keys (`keywords`, `tags`, `trigger`) vary by skill; do not force consistency.
- Every line answers "would the agent get this wrong without it?" If not, cut it. No generic advice, no restating tool docs.
- Prescriptive when fragile (exact commands, no extra flags), explained when flexible. Give a default, not a menu.
- Add a `Common Mistakes` bullet each time you correct the agent. Record only durable, generalizable lessons.
- A working, verified skill beats convention.
- Env-var skills: declare vars in a `| Variable | Required | Secret | Purpose |` table, run a presence-only preflight (`[ -z "${!v}" ]`), and never read, echo, print, or log secret values (use `$VAR` only). See [skill-env-config](skills/skill-env-config/SKILL.md).
- Skills are self-contained. Repeating a rule that another skill also states is fine. Defer to another skill only through an explicit cross-reference written in the skill.
- Link other skills with relative links: `[name](../name/SKILL.md)`. For a skill installed separately, note the dependency and its owner in the dependent skill. Do not vendor it.

Spec: <https://agentskills.io/specification>. Best practices: <https://agentskills.io/skill-creation/best-practices>. Evals: <https://agentskills.io/skill-creation/evaluating-skills>. Reference implementation: <https://github.com/anthropics/skills/tree/main/skills/skill-creator>.

## Evals

An eval is a test for a skill: a realistic prompt plus assertions about the result. Each one runs with and without the skill, and the skill must score higher. Expected when output has objective checks, optional for subjective output. To run one, copy its `files/<eval_name>/` into an empty scratch directory, run the `prompt` there with and without the skill, and grade each run against the `assertions` (the skill-creator skill automates this). Keep run output in `<name>-workspace/`, which git ignores. Format and method: <https://agentskills.io/skill-creation/evaluating-skills>.

Put cases in `evals/<name>/evals.json`: `skill_name`, then per case `id`, `prompt`, `expected_output`, optional `files` from `evals/<name>/files/<eval_name>/`, and `assertions`. The eval is the case. An assertion is one pass/fail check inside it. `expected_output` is the target, not a check. Write assertions as specific, observable statements, not "looks good". `expectations` is the skill-creator alias, and `expected_behavior` is the older Anthropic name. Copy the layout from `evals/code-style/evals.json`.

Pressure tests check whether an agent follows the skill. Evals check whether the output is good. Different gates. Run the without-skill case first, as the baseline the skill must beat. Then run each case in a fresh subagent, once with the skill and once without it, or against the previous version. Run from a scratch copy, and keep the workspace outside the skill. Do not show the runner `expected_output` or `assertions`. Grade every assertion with evidence. Start with 2-3 cases, vary the prompts and include one edge case, and add assertions after the first run. Fix or replace one that fails in both. The ones that pass with the skill and fail without are the value. Review the outputs yourself. Skip evals for subjective output or when the user opts out.

`<name>-workspace/iteration-N/<case>/{with_skill,without_skill}/` holds `outputs/`, `timing.json` and `grading.json`. The iteration holds `benchmark.json`. `grading.json` lists `assertion_results`, which the skill-creator calls `expectations`. Run a new iteration after a skill change.

Add or change an eval whenever you add or change a skill rule. To write one:

- Add an entry to `evals/<name>/evals.json`. Put input files in `evals/<name>/files/<eval_name>/` and list their repo-relative paths in `files`.
- Write `prompt` the way a user would type it. Never name the skill: that forces it to trigger.
- `expected_output` is one sentence. Each `assertion` is one checkable statement about the result, not about where it was saved.
- Cover the edge cases too: a form the skill must not flag, and a project rule (`AGENTS.md`, linter config) that beats the skill.
- Drop an assertion that passes without the skill. It proves nothing.
- The public content policy applies: fictional jobs-only examples and fixtures.
