# How we work on this repo

## Rules

1. **Never push to `main` directly.** Everything goes through a branch and a
   pull request.
2. One branch per feature, named `feature/<what-it-does>`.
3. Small commits, and say what changed in the message. `Add duplicate ID
   check` is good. `update` and `fix stuff` are not.
4. `python -m unittest -v` has to pass before you open the pull request.
5. Someone other than the author reads the pull request. Karim merges it.
6. Move your card on the project board when you start, and write `Closes #N`
   in the pull request so it moves to Done on its own when it is merged.
7. Only edit the functions you own. There is an `# Owner:` comment above each
   one - if you need to change someone else's, ask first.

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
