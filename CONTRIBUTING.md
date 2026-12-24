# Contributing

Thanks for helping improve VS Code Dev Snippets!

## Adding a snippet

1. Fork the repo and create a branch: `git checkout -b add/<prefix>-snippet`.
2. Add your snippet to `snippets/html.json` (or the matching language file
   under `snippets/`). Keep the existing format:

   ```json
   "My Snippet Name": {
     "prefix": "myprefix",
     "body": [
       "<div class=\"$1\">",
       "\t$0",
       "</div>"
     ],
     "description": "Short description of what it inserts"
   }
   ```

3. Rules:
   - **Prefix:** short, lowercase, descriptive, and not already used
     (check the table in the README).
   - **Body:** valid, semantic HTML; use tabstops (`$1`, `$2`, … `$0`)
     and placeholders (`${1:default}`) for the parts users will edit.
   - **Description:** one line saying what the snippet inserts.
   - No placeholder/lorem content that users must delete to use it.
4. Add a row for your prefix to the table in `README.md`.
5. Run the validator — it must pass:

   ```bash
   python3 scripts/validate_snippets.py
   ```

6. Test it in VS Code: press `F5` in this repo to open an Extension
   Development Host, create an `.html` file, and expand your prefix.

## Fixing a bug

Open an issue first if the fix changes a prefix or removes a snippet —
people's muscle memory depends on prefixes. Small body fixes can go
straight to a PR.

## Pull request checklist

- [ ] Validator passes (`python3 scripts/validate_snippets.py`)
- [ ] README prefix table updated (for new/changed snippets)
- [ ] Snippet tested in an Extension Development Host (`F5`)
- [ ] No unrelated reformatting of existing snippets
