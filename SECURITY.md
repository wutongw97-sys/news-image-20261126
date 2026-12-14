# Security policy

## Supported versions

Only the latest release on the `main` branch is supported.

## Reporting a vulnerability

Please do **not** open a public issue for security problems.

Instead, use GitHub's private vulnerability reporting for this
repository (Security tab → "Report a vulnerability"), or contact the
maintainer through their GitHub profile:
<https://github.com/wutongw97-sys>

Include what you found, how to reproduce it, and the impact you
believe it has. You should get an acknowledgement within a week.
Please give the maintainer a reasonable chance to fix the issue before
disclosing it publicly.

## Scope notes

`main.py` is standard-library only, runs offline, and only reads
`entry.png` and writes it to a directory you choose. The most relevant
reports are therefore things like path-handling surprises, misleading
verification output, or content-integrity problems (e.g. an image or
story that does not match its stated sources).
