# GitHub Actions workflows

Apply to all new and edited `.github/workflows/*.yml` / `*.yaml` files; flag violations when reviewing. Also follow the final newline and comment rules in [SKILL.md](../SKILL.md).

Do not apply to other YAML files (docker-compose, Helm, etc.) or third-party reusable workflows you don't own.

Contents: permissions, step IDs, job field order, reusable workflow calls, step field order, hyphenated IDs, unquoted values, `run:` hygiene, exporting values, artifact names, common mistakes.

## Top-Level Permissions

Declare `permissions:` once at workflow top level and never inside a job. Set the widest scope any job in the workflow needs, so a job never overrides it. A reusable workflow's nested jobs can only request scopes the caller grants, so the caller's top-level permissions must cover them too:

```yaml
# good — global permissions cover every job and called workflow
permissions:
  contents: write

jobs:
  build:
    name: Build
    ...
  push:
    name: Push
    ...

# bad — job-level permissions
jobs:
  push:
    name: Push
    permissions:
      contents: write
    ...
```

A job-level `permissions:` block replaces the top-level one and can break a called reusable workflow whose nested job requests more than the caller allows. Always keep permissions global.

## Step IDs Only When Referenced

Give a step an `id:` only if something later references it (`steps.<id>.outputs.*` or `steps.<id>.conclusion`). `id:` is not a label — `name:` already identifies the step. Most steps need no `id:`:

```yaml
# good — no id, nothing references it
- name: Build jobs API
  run: make build

# good — id earns its place: an output is consumed
- name: Get release label
  id: get-release-label
  run: ... # writes to $GITHUB_OUTPUT
- name: Print release label
  env:
    LABEL: ${{ steps.get-release-label.outputs.label }}
  run: echo "$LABEL"

# bad — id with no consumer
- id: build-jobs-api
  run: make build
```

## Job Field Ordering

Every job must have `name:` and it must be the first field. Other fields follow in this order, omitting what does not apply:

```
name → needs → if → runs-on → permissions → env → steps
```

```yaml
# good
jobs:
  build:
    name: Build
    needs: lint
    runs-on: ubuntu-latest
    steps:
      - name: Build
        run: make build

# bad — missing name
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Build
        run: make build

# bad — name not first
jobs:
  build:
    runs-on: ubuntu-latest
    name: Build
    steps: [...]
```

## Reusable Workflow Call Ordering

Jobs that call a reusable workflow put `with:` before `secrets:`. This order is mandatory:

```
name → needs → if → uses → with → secrets
```

```yaml
# good
jobs:
  build:
    name: Build
    uses: owner/repo/.github/workflows/build.yaml@main
    with:
      service-name: jobs-api
    secrets:
      JOBS_API_KEY: ${{ secrets.JOBS_API_KEY }}

# good
jobs:
  build:
    name: Build
    uses: owner/repo/.github/workflows/build.yaml@main
    with:
      service-name: jobs-api
    secrets: inherit

# bad — secrets before with
jobs:
  build:
    name: Build
    uses: owner/repo/.github/workflows/build.yaml@main
    secrets:
      JOBS_API_KEY: ${{ secrets.JOBS_API_KEY }}
    with:
      service-name: jobs-api
```

## Step Field Ordering

Steps use a fixed field order. This order is mandatory; any field present must appear in this position, no exceptions:

```
name → id → if → uses → with → run → shell → working-directory → env → timeout-minutes
```

Any other field (`continue-on-error`, ...) goes last. `name:` is always first. `id:` always follows `name:` and precedes `uses:`. Never put `id:` before `name:`.

```yaml
# good
- name: Get release label
  id: get-release-label
  uses: ./.github/actions/get-release-label
  with:
    service-name: jobs-api

- name: Build
  run: make build
  env:
    MODE: release
```

`uses:` and `run:` never appear in the same step. Every step has a `name:`, phrased as a verb-noun (`Get release label`, `Checkout code`, `Setup buildx`). A step `id:` is the same words, hyphenated: `get-release-label`. Rename IDs and their `steps.<id>` references together.

## Hyphenated IDs and Contexts

User-defined identifiers (step IDs, `inputs.*`, `outputs.*`) use hyphens, not underscores. Built-in GitHub contexts (`github.*`, `env.*`, `matrix.*`, `secrets.*`) keep their native names. Repository variable and secret names (`vars.*`, `secrets.*`) allow only letters, digits and `_`, so they stay as they are.

```yaml
# good
on:
  workflow_call:
    inputs:
      tag-name:
        type: string
    outputs:
      release-label:
        value: ${{ jobs.build.outputs.release-label }}

# bad
on:
  workflow_call:
    inputs:
      tag_name:
        type: string
    outputs:
      release_label:
        value: ${{ jobs.build.outputs.release_label }}
```

Step IDs follow the same rule: `id: build-jobs-api`, not `id: build_jobs_api`.

## Unquoted Scalar Values

Don't quote values unless YAML requires it (strings containing special chars, numbers that must stay strings):

```yaml
# good
runs-on: ubuntu-latest
env:
  MODE: production
  VERSION: 1.0.0

# bad
runs-on: 'ubuntu-latest'
env:
  KEY: "value"
  TAG: 'latest'
```

## run: Hygiene

### No Context Expressions in run:

Never put `${{ }}` inside `run:`. Bind context values via `env:` instead:

```yaml
# good
- name: Print tag
  env:
    TAG: ${{ inputs.tag-name }}
  run: echo "$TAG"

# bad
- name: Print tag
  run: echo "${{ inputs.tag-name }}"
```

### Multiline Command Substitution

When `$(...)` does not fit on one line, put the brackets on their own lines, indent the command one level, and put one argument per line, each ending in `\`. Do not forget the `\`: without it the next line runs as a separate command.

```yaml
# good
- name: Build image
  run: |
    IMAGE=$(
      uv run --script scripts/build.py \
        jobs/api \
        jobs/api/config.json
    )
    echo "image=$IMAGE" >> "$GITHUB_OUTPUT"

# bad — the command starts on the bracket line
- name: Build image
  run: |
    IMAGE=$(uv run --script scripts/build.py \
      jobs/api jobs/api/config.json)
```

### No for Loops, No Bash Arrays

`for item in $(cmd)` splits on any whitespace, and arrays (`arr=(...)`) are easy to get wrong. For a fixed list, use a job `matrix`. For command output, use `while read -r` with process substitution:

```yaml
# good
- name: Print job IDs
  run: |
    while read -r item; do
      echo "$item"
    done < <(jq -r '.jobs[].id' jobs.json)

# bad
- name: Print job IDs
  run: |
    for item in JOB-001 JOB-002 JOB-003; do
      echo "$item"
    done

# bad
- name: Print job IDs
  run: |
    items=(JOB-001 JOB-002 JOB-003)
    echo "${items[@]}"
```

To loop over the lines of a file, redirect it: `done < jobs.txt`. Do not feed the loop with `<<< "$(cmd)"`: empty output still runs the body once, with an empty item.

### No ${VAR} Braces

Use `$VAR` unless a suffix/prefix makes braces genuinely needed:

```yaml
# good
- name: Print home
  run: echo "$HOME"

# bad
- name: Print home
  run: echo "${HOME}"
```

## Assign Before Export

Compute and assign the value first, then export it to `$GITHUB_OUTPUT` (or `$GITHUB_ENV`) on the last line with one simple `echo`. Never inline a literal or a transformation inside the export line:

```yaml
# good — compute, then export
- name: Get release label
  id: get-release-label
  run: |
    LABEL="release-$(echo "$SERVICE_NAME" | tr '/:.' '---')"
    echo "label=$LABEL" >> "$GITHUB_OUTPUT"

# good
- name: Set version
  run: |
    VERSION="1.2.3"
    echo "VERSION=$VERSION" >> "$GITHUB_ENV"

# bad — transformation inline in the export line
- name: Get release label
  id: get-release-label
  run: echo "label=release-$(echo "$SERVICE_NAME" | tr '/:.' '---')" >> "$GITHUB_OUTPUT"

# bad — literal inlined into export
- name: Set version
  run: echo "VERSION=1.2.3" >> "$GITHUB_ENV"
```

### Multi-line values

For multi-line or complex outputs, use a heredoc delimiter. If the content can come from outside the workflow, use a random delimiter (e.g. `ghadelimiter_$(uuidgen)`) so the content cannot end the block early:

```yaml
# good
- name: Write result
  run: |
    {
      echo "result<<EOF"
      echo "line one"
      echo "line two"
      echo "EOF"
    } >> "$GITHUB_OUTPUT"

# bad — single-line for multi-line content
- name: Write result
  run: echo "result=line one" >> $GITHUB_OUTPUT
```

## Artifact Names in Reusable Workflows

Artifacts are scoped to the workflow RUN, not to a reusable-workflow call. If a reusable workflow writes artifacts that it (or its consumer jobs) reads back within the same run, and the caller may invoke it more than once per run, the artifact names MUST be namespaced per call — e.g. derive a prefix from a required input (`service-name`) and use it on both the write and read sides. With `actions/upload-artifact@v4` and later, artifacts are immutable, so a hardcoded name like `build` makes the second upload fail with a conflict.

## Common Mistakes

- Per-job `permissions:` blocks — declare `permissions:` once at workflow top level with the widest scope needed; a job-level block can under-grant a called reusable workflow.
- Adding `id:` to steps nothing references — `id:` is for consumed outputs only, not a label.
- Exporting literals or inline transformations straight to `$GITHUB_ENV` / `$GITHUB_OUTPUT` — assign first, export last.
- Putting `uses:` before `id:` — fixed order is `name` → `id` → `if` → `uses` → `with` → `run` → `shell` → `working-directory` → `env` → `timeout-minutes`.
- Putting `secrets:` before `with:` on a reusable workflow call — fixed order is `name` → `needs` → `if` → `uses` → `with` → `secrets`.
- Omitting `name:` on a job or step — every job and step has one, first.
- Using `inputs.tag_name` or `id: build_jobs_api` — hyphens, not underscores (built-in `github.*`/`secrets.*`/`env.*`/`matrix.*` and `vars.*` are exempt).
- Quoting scalars that don't need it — `runs-on: ubuntu-latest`, not `'ubuntu-latest'`.
- Inline `${{ }}` in `run:` — bind to `env:` and reference `$VAR`.
- `for` loops or `arr=(...)` arrays in `run:` — use a `matrix` for fixed lists, `while read -r ... done < <(cmd)` for command output.
- `VAR=$(command \` with the arguments after the bracket: put `$(` and `)` on their own lines, one argument per line.
- `${VAR}` when `$VAR` suffices — drop braces unless needed for disambiguation.
- Single-line `echo "key=value" >> $GITHUB_OUTPUT` for multi-line values — use heredoc.
- A hardcoded artifact name in a reusable workflow that can be called twice — namespace it per call.
