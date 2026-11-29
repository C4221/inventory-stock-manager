# How we work on this repo

## Rules

1. **Never push to `main` directly.** Every change goes through a branch and a pull request.
2. One branch per feature. Name it `feature/<what-it-does>`.
3. Small commits with short messages that say what changed: `Add duplicate ID check`, not `update` or `fix stuff`.
4. Run `python -m unittest -v` before opening a pull request. It must pass.
5. Someone other than the author reviews the pull request. Karim merges it.
6. Move your issue card on the project board: **In Progress** when you start, it goes to **Done** by itself when your PR is merged (write `Closes #N` in the PR description).
7. Only edit the functions you own (see the `# Owner:` comment above each one). If you need to change someone else's function, ask them first.

## First time setup

```
git clone https://github.com/C4221/inventory-stock-manager.git
cd inventory-stock-manager
git config user.name "Your Full Name"
git config user.email "your-github-email@example.com"
python inventory.py
python -m unittest -v
```

Use the same email as your GitHub account, otherwise your commits will not be linked to your profile.

## Working on your feature

```
git switch main
git pull
git switch -c feature/your-branch-name

# ... edit, test ...
git add inventory.py test_inventory.py
git commit -m "Add find_by_name with case-insensitive search"

git push -u origin feature/your-branch-name
```

Then open the link Git prints (or go to the repo page and click **Compare & pull request**), fill in the template and ask for a review.

## After your pull request is merged

```
git switch main
git pull
```

## If main changed while you were working

```
git switch main
git pull
git switch feature/your-branch-name
git merge main
```

If Git reports a conflict, open the file, keep both people's code, remove the `<<<<<<<`, `=======`, `>>>>>>>` lines, run the tests, then `git add` and `git commit`.
