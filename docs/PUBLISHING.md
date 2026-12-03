# Publishing the Repository

The project starter archive does not create a GitHub repository automatically. Create an empty repository named `four-minds` under the intended GitHub account, then publish this directory.

## Option A: GitHub CLI

From the project root, after installing and authenticating the GitHub CLI:

```bash
git init -b main
git add .
git commit -m "chore: initialize Four Minds project"
gh repo create danvric/four-minds --source=. --remote=origin --push
```

Choose the repository visibility deliberately. Use `--public` or `--private` with `gh repo create` if you want to set it explicitly.

## Option B: GitHub website

1. Create a new repository named `four-minds` under the intended account.
2. Do not initialize it with a README, license, or `.gitignore`; this starter already contains those files.
3. Extract the archive and open a terminal in the `four-minds/` directory.
4. Run:

```bash
git init -b main
git add .
git commit -m "chore: initialize Four Minds project"
git remote add origin https://github.com/danvric/four-minds.git
git push -u origin main
```

If the repository owner or name differs, update the remote URL and the README badges before pushing.
