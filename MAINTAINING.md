# Notes for maintainers

## Setting up the repository

1. Push this folder to a public repository called `yetCalc-themes` with the branch `main`. The app loads
   `https://raw.githubusercontent.com/Yet-Zio/yetCalc-themes/main/index.json`.
2. In Settings > Actions > General, allow workflows to read and write.
3. Start the workflow Publish once. It creates the release `files`, uploads all files and updates the index.
4. If the branch `main` is protected, allow the workflow to push to it.

## Reviewing a pull request

1. The check has to be green.
2. Only files in one new or changed folder belong in it. Look closely at changes to `scripts/` or `.github/`.
3. Import the file in the app and look at it.
4. Is the name fine, and does the contact lead to where it says?

## Good to know

- GitHub turns off scheduled workflows when a public repository has no activity for 60 days. Then the numbers of downloads stand still until
  you turn the workflow on again, everything else keeps working.
- `stats.json` keeps the total, because GitHub starts counting again when a file of a release is replaced. Do not delete it.
- The app shows a new list after about five minutes, because GitHub keeps files in a cache.
