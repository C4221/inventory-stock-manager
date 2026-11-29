# Notes

Notes for whoever is working in this repository.

CSC/BIF243 Python project. Three students, console inventory app, Python 3,
standard library only.

## Who owns what

| Person | Owns |
|---|---|
| Karim Abou Issa | `Product` class, `Product.sell`, menu loop, input checks (done, on `main`) |
| Mohamad Khanafer | issue #1 Add product and issue #3 Find product - branch `feature/add-find` |
| Ali Dirani | issue #4 Summary report and issue #5 Save and Load - branch `feature/report-save-load` |

## Rules

- Never push to `main`. Work on a branch, open a pull request, then merge. The
  full steps are in `CONTRIBUTING.md`.
- Only edit the functions that carry the owner's `# Owner:` comment.
- Run `python -m unittest -v` before opening a pull request. It must pass.
- Keep calculations and data updates separate from input and printing.
- Short commit messages that say what changed.
