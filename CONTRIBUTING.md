# Contributing

Thanks for your interest. This is a small, early-stage project, so
contributions of any size are welcome — especially the roadmap items in
the [README](README.md#roadmap).

## Ground rules

- **Facts need sources.** Any news content must name its source
  (wire service, outlet) the way the existing edition does. No invented
  or unsourced claims.
- **Illustrations are illustrations.** AI-generated images must be
  labelled as such; never present them as photographs.
- **Standard library only** for `main.py`, unless a change is discussed
  in an issue first. The delivery step must stay deterministic and
  offline.
- **Keep the invariants:** output is 1024×1024 PNG, under 1 MiB, and
  byte-identical across runs. `python3 main.py --check` enforces this.

## Workflow

1. Open an issue first for anything beyond a typo fix, so we can agree
   on the approach.
2. Fork, branch, and make your change.
3. Run the checks locally:

   ```bash
   python3 -m unittest discover -s tests -v
   python3 main.py --check
   ```

4. Open a pull request describing what changed and why. CI must pass;
   the maintainer reviews every PR before merging.

## Reporting bugs

Use the bug-report issue template. Include your Python version, the
command you ran, and the full output. For anything security-sensitive,
see [SECURITY.md](SECURITY.md) instead of opening a public issue.
