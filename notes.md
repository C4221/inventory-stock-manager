# Notes

Notes for whoever is working in this repository.

CSC/BIF243 Python project. Two students, console inventory app, Python 3,
standard library only.

## Who owns what

| Person | Owns |
|---|---|
| Karim Abou Issa | `Product` class, `Product.sell`, menu loop, input checks, `save_data`/`load_data` - issues #2 and #5 |
| Mohamad Khanafer | Add product, Find product, Summary report - issues #1, #3 and #4 |

## Rules

- Never push to `main`. Work on a branch, open a pull request, then merge. The
  full steps are in `CONTRIBUTING.md`.
- Only edit the functions that carry the owner's `# Owner:` comment.
- Run `python -m unittest -v` before opening a pull request. It must pass.
- Keep calculations and data updates separate from input and printing.
- Short commit messages that say what changed.
