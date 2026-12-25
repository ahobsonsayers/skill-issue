---
name: code-style
description: Use when writing, editing, or reviewing code in any language, or checking style, naming, formatting, comments, error handling, nesting, or structure. Per-language references exist for Python, Go, GitHub Actions workflows and Docker Compose files.
---

# Code Style

For Python, Go, GitHub Actions or Docker Compose, read the matching reference below. For any other language, apply the rules on this page.

| Code | Read |
| ---- | ---- |
| Python (`.py`) | [references/python.md](references/python.md) |
| Go (`.go`) | [references/go.md](references/go.md) |
| GitHub Actions (`.github/workflows/*.yml`, `*.yaml`) | [references/github-actions.md](references/github-actions.md) |
| Docker Compose (`compose.yaml`) | [references/docker-compose.md](references/docker-compose.md) |

A project's own linter config or `AGENTS.md` wins on conflict, and so does an explicit user request for another style. A language reference wins over this page when it is stricter. Leave generated and third-party code alone.

## All languages

Readability and simplicity over concision. Prefer more lines that are easy to read over fewer lines that are dense.

- **Assign, then use.** Put a computed value in a named variable first, then pass the variable. Do not build it inline inside a call or chain calls. This is a strong default: skip it when the value is already a plain name or literal. The Python and Go references make it a hard rule.

```text
# Do
timeout = estimate_timeout(payload)
job = submit_job(queue, timeout)

# Don't
job = submit_job(queue, estimate_timeout(payload))
```

## End Every File With a Newline

Every file you write or edit ends with exactly one newline. No missing final newline, no extra blank line at the end. Formatters add it: run the formatter (`ruff format`, `gofmt`) and keep its output. No formatter covers workflow YAML or Markdown, so check those yourself before saving.

## Never Nest — Return Early

Always aim to exit early when you can. Check the fast path or error first, then return immediately (or `continue` inside a loop) so the happy path stays at the outermost indentation. Do this even for a single `if`: prefer `if !condition { return }` followed by unindented code over wrapping the rest of the function in `if condition { ... }`. Keep code as non-nested as possible. Flatten guards into sequential checks instead of nesting them. A loop body with one guard is fine.

```go
// bad: nesting inside the guard
if job.Failed {
	err := retryJob(job)
	if err != nil {
		return fmt.Errorf("retry job: %w", err)
	}
}

// good: early return, flat happy path
if !job.Failed {
	return nil
}

err := retryJob(job)
if err != nil {
	return fmt.Errorf("retry job: %w", err)
}
```

When a per-language reference exists, it carries the detailed wording for that language on top of this rule.

## Comments

Applies to every language, before any per-language reference. A comment earns its place only by saying something the code does not: the why, a constraint, or non-obvious behavior.

- Remove slop: banner separators (`// ==== SECTION ====`), restating the line below it, `// Step 1:` narration, empty labels (`// Main logic`, `// Note: this is important`), decorative emoji, end markers.
- Write today's fact, not history: no version narratives, no "previously X", no issue numbers. A comment must be true when read cold; git log owns history.
- One line, two only when the second carries a new fact. Natural developer voice, sentence case, never ALL CAPS.
- Keep real information: workarounds, security notes, protocol rules, edge cases, licensing.
- When editing code, remove slop comments in what you touch; never delete comments that carry real information.
- Short simple sentences. No semicolons and no em or en dashes. Cut a comment down to the fact it carries, and split it into two short sentences rather than one long one.
- No file or package preamble comments or module docstrings: code documents itself. Design and usage context belongs in a README or the docs of a specific symbol.
