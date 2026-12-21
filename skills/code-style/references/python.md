# Python

Apply to all new and edited Python code; flag violations when reviewing. Also follow the final newline, comment and early-return rules in [SKILL.md](../SKILL.md).

## Split brackets: add a trailing comma

Always one line, or one item per line. If everything fits on one line, keep it on one line: do not split a short call and add a trailing comma. Never the middle form: opening bracket, all items packed on one indented line, closing bracket. This includes a single item alone on its line between the brackets: it still gets a trailing comma. `ruff format` keeps the middle form when it fits within the line width, so fix it by hand. If the items do not fit on one line, add a trailing comma after the last item, then run the formatter (`ruff format`). The trailing comma makes the formatter put one item per line.

```python
# Bad
job_input = SubmitJobInput(
    queue=queue, payload=payload, priority=Priority.HIGH, timeout=timeout
)

def submit_job(
    queue: Queue, payload: dict[str, str], priority: int, timeout: timedelta
) -> Job: ...

job = client.wait_for_completion(
    "JOB-001-with-a-very-long-identifier-that-pushes-the-call-past-the-line-width"
)

# Good
job_input = SubmitJobInput(
    queue=queue,
    payload=payload,
    priority=Priority.HIGH,
    timeout=timeout,
)

job = client.wait_for_completion(
    "JOB-001-with-a-very-long-identifier-that-pushes-the-call-past-the-line-width",
)

def submit_job(
    queue: Queue,
    payload: dict[str, str],
    priority: int,
    timeout: timedelta,
) -> Job: ...
```

The same applies to every bracketed list of items: call arguments, `def` parameters, list/dict/set/tuple literals, imports, and parenthesised `with` items.

## Blank lines around blocks

Put a blank line before and after every `if`, `for`, `while`, `with` and `try` block, so two blocks never touch and a block never touches the line above or below it. Always leave an empty line after the end of an `if` block, even when the next line is a `return` or `raise`. No blank line between an `if` and its `elif` / `else`, or directly after a line that opens a block.

```python
# Good
url = httpx.URL(jobs_url)

if not url.host:
    raise ConfigError("JOBS_URL is not set")

if not jobs_token:
    raise ConfigError("JOBS_TOKEN is not set")

self._url = url
```

## Name constants by what they hold

End a constant with a suffix that says its kind: `_PATH` for a URL path (`QUEUE_PATH`, `TOKEN_PATH`), `_URL`, `_SECONDS`. A bare `QUEUE` does not say what it is.

## No nested calls, no call chains

Never put a call inside a call, and never chain a call on the result of another call. Assign each step to a named variable, then use it. Plain subscripts such as `data["job"]` and one-step attribute access are fine.

```python
# Bad
job = json.loads(response.read())["job"]
cache.write_text(PRIORITY_PATTERN.sub(default_priority, text))
queue_dir = Path(queue_name).resolve()

# Good
response_text = response.read()
response_data = json.loads(response_text)
job = response_data["job"]

rewritten = PRIORITY_PATTERN.sub(default_priority, text)
cache.write_text(rewritten)

queue_path = Path(queue_name)
queue_dir = queue_path.resolve()
```

Exceptions: a constructor passed as an argument (next section), `raise JobError(...)`, and one built-in such as `len(x)` or `str(x)` passed as an argument. A method called on a constructor result is still a chain. A method called on a name or attribute, such as `os.environ.get(key)`, is not a chain: a chain is a call on the result of another call.

Do not define a function inside a function. Move it to module level and pass what it needs as arguments (`threading.Thread(target=run_worker, args=(queue,))`). A decorator's inner wrapper is the one exception.

## Constructors are not calls

"Assign, then use" is for calls that do logic. A constructor builds an object from values you already have, so build it inline as an argument. This includes validation and alternate constructors such as `Job.from_response(resp)`. Do not split it into a variable, and do not add a helper whose only job is to build it.

```python
# Good
job = submit_job(
    client,
    SubmitJobInput(
        queue=queue,
        payload=payload,
        priority=Priority.HIGH,
        timeout=timeout,
    ),
)
```

## Type everything

- Every parameter and every return has an annotation. A function that returns nothing is `-> None`, never unannotated.
- Annotate module-level constants and any local the type checker cannot infer (empty collections, `None` initial values).
- Avoid `Any`. Use a precise type, a `Protocol`, or a pydantic model. For JSON that has no fixed shape, write `dict[str, Any]` each time instead of a type alias.
- Use modern syntax: `list[str]`, `str | None`.

```python
def cancel_job(conn: Connection, job_id: uuid.UUID) -> None: ...
```

## Pydantic when it earns its keep

Use `pydantic.BaseModel` when the data needs what pydantic gives: validation, parsing or coercion, serialization, or it crosses a boundary (handler inputs and results, API payloads, config, anything read from outside the program).

- Put validation in `field_validator` / `model_validator`, not ad-hoc `if`/`raise` in callers.
- Use `Field(default_factory=...)` when a default must be built fresh.
- Do not add `ConfigDict` or `frozen=True` unless something needs it.

Do NOT convert a simple internal record. A small `NamedTuple` or `dataclass` that only groups a few trusted values inside one module stays as it is. Do not rewrite existing code to pydantic unless asked. Leave generated code alone.

For a new plain `dict` or positional tuple that carries named fields, use a `NamedTuple` or `dataclass`, or pydantic if it meets the bar above.

## Order the file

Imports, then constants, then functions, then the `__main__` block. Group constants by what they are for, in the order the code uses them. Put a helper above the function that calls it, so `main` comes last.

## Common Mistakes

- Nesting calls (`write_text(sub(...))`) or chaining them (`Path(x).resolve()`) instead of assigning each step.
- Defining a helper function inside another function.
- Leaving two `if` blocks, or a block and the next statement, with no blank line between them.
- A constant such as `QUEUE = "/api/v1/queues"` with no `_PATH` / `_URL` / `_SECONDS` suffix.
- Packing the items on one indented line between the brackets instead of adding the trailing comma, including a single item alone on its line.
- Splitting a call that fits on one line into one item per line with a trailing comma.
- Hand-formatting to look like the formatter output instead of running the formatter.
- Leaving `-> None` off a function because "it returns nothing".
- Converting a working `NamedTuple` or `dataclass` to pydantic with no validation, parsing or boundary need.
- Writing a module-docstring preamble that narrates the file instead of documenting the symbols.
