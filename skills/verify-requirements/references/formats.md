# Formats

## verification/requirements.md

- Above the first requirement, one line: ``Test command: `COMMAND` ``. The script runs it in the project's shell, from
  the project's root, on every `build` and `status`. Choose a quick command, and read it first if someone else wrote it.
- A requirement starts with `## ID: Title`. An id is capital letters or digits, a hyphen and a number, such as `REQ-001`
  or `LOGIN-12`. Never reuse the id of a requirement you removed: old records name it.
- The text under the heading is the requirement. Any Markdown is allowed except another `## ` heading and
  a list item that looks like a mistyped link, such as `- source: ...` or `- tests: ...`.
- A link is a list item of its own: `- code: LINK`, `- test: LINK` or `- context: LINK`. At least one `code` and one
  `test` link are required.

A `LINK` is a path from the project's root, alone or with `#NAME`:

| Link | What goes into the package |
|---|---|
| `src/app.js` | the whole file |
| `app.py#Cart.total` | that function, class or method, with its decorators (Python files only); every definition of it, if there are several |
| `src/app.js#totals` | the lines between a comment holding `verify:begin totals` and one holding `verify:end totals` |

If a file has the two comments for a name, they win over a Python name. A link outside the project is
refused. An assignment to a Python name, such as `total = cached(total)`, is not part of `#total`, and neither is an `if`
around a definition. Put the comments around the whole when it matters.

## verification/packages/ID.md

A package holds, in this order: its id, the reviewer's instructions, the requirement, the test command's result, and
the text of each link. The id is the start of the SHA-256 of everything after it, so the same inputs always give the
same package and any change gives another id. A package over 40,000 characters (about 10,000 tokens) is refused. Link
smaller parts or split the requirement. Packages can be built again at any time, so you need not commit them.

## The reviewer's reply

```
package: 4f3cb9f00cc5e658
code: pass
tests: fail
findings:
No test passes a negative total, so removing that check would go unnoticed.
```

The script needs exactly one `package:`, one `code:` and one `tests:` line before `findings:`, each on a line of
its own, indented or not, but not in a list. It keeps the whole reply.

## verification/records.jsonl

One JSON object per line, added by `record` and never changed. Commit this file. Each record holds `id`, `verdict`,
`package`, `code`, `tests`, `reviewer`, `recorded` (UTC), `commit` (null outside git), `uncommitted_changes`, `parts`
(the SHA-256 of each part of the package) and `reply`. The verdict is `pass` only if both answers are.
`reviewer` is what you typed. The script cannot check that the reviewer really was a fresh one.

## status

| State | Meaning |
|---|---|
| `pass` | every review of exactly this package said pass |
| `fail`, `unclear` | at least one review of exactly this package said so; the worst one stands until something changes |
| `stale` | reviewed before, and the requirement, a linked part, the test command or the reviewer's instructions changed |
| `unreviewed` | no record yet |
| `broken link` | a linked file or name is gone |
| `removed` | it has records but is no longer in the requirements; listed for information only |

Exit codes: 0 when the tests pass and every requirement is `pass`, 1 when something needs work, 2 when a file, link or
reply cannot be used. So `status` can also run in CI.

`status` sees only what is linked. If `total()` calls `round_up()` and only `total()` is linked, a change in
`round_up()` makes nothing stale. Link such a helper as `context:`.
