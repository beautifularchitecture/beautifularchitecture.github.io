---
name: sync-google-drive-books
description: "Sync a Google Drive book collection into the Hugo books page. Use when asked to refresh, sync or regenerate the books library from Google Drive links or an exported list."
argument-hint: "Source (rclone remote/path, exported markdown list, or JSON) and optional output page path"
user-invocable: true
disable-model-invocation: false
---

# Sync Google Drive Books

Regenerate the books library page (`content/english/books.md`) from a book list without committing credentials.

## Inputs

- Default output page: `content/english/books.md`.
- Preferred source options (choose one):
  1. **Exported Markdown list** (no credentials): a `.md` file with the same shape as the books index (`## Category`, then `- [Title](https://drive.google.com/file/d/<id>/view) — note`).
  2. **rclone** (browser OAuth handled by rclone, no secret in repo): an rclone remote/path such as `gdrive:Books`.
  3. **Local `.env` + Google Drive API script flow** (no committed secret): values in `.env`, template in `.env.example`.

## Procedure

1. Confirm the source and the output path. Do not overwrite `content/english/books.md` without stating what source will be used.
2. If using **rclone**:
   - Check `rclone` is installed (`rclone version`).
   - Use a remote configured locally with browser OAuth (`rclone config`). Do not store rclone config in this repo.
   - List files as JSON:

   ```sh
   rclone lsjson "REMOTE:PATH" --recursive --files-only
   ```

   - Then generate the page:

   ```sh
   python3 .github/skills/sync-google-drive-books/sync_books.py --rclone-json /tmp/opencode/books.json --output content/english/books.md
   ```

   `rclone lsjson` does not provide Google Drive web view URLs for every backend/config. If URLs are missing, use the Markdown/Drive-link export source instead.

3. If using **exported Markdown list**:

   ```sh
   python3 .github/skills/sync-google-drive-books/sync_books.py --markdown /path/to/books.md --output content/english/books.md
   ```

4. If using **`.env` + Google Drive API**:
   - Copy `.env.example` to `.env` locally and fill values. Never commit `.env`.
   - `.gitignore` already ignores `.env` and `.env.*`; keep `!.env.example` so the template can be committed.
   - Install deps once (local machine): `python3 -m pip install --user google-api-python-client google-auth-oauthlib`
   - Run (opens browser for Google login each run):

   ```sh
   python3 .github/skills/sync-google-drive-books/sync_books.py --drive --env .env --output content/english/books.md
   ```

   The script reads `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_DRIVE_FOLDER_ID` from `.env`. It does not persist a refresh token.

5. After generation, run:

   ```sh
   npm run build
   ```

   Fix any Hugo/content errors before finishing.

## Credential rules

- Do not commit secrets, OAuth tokens, service-account JSON or `.env`.
- Prefer browser login (rclone OAuth or Google desktop OAuth) so credentials are not stored in the repo.
- If a token must be cached locally, store it outside the repo or in a gitignored path and document the path.

## Notes

- The generated page keeps Google Drive links clickable.
- The page uses client-side Open Library cover lookup by title and falls back to a generic book icon when no cover is found.
- Do not add `copy 2`/duplicate-copy links unless the user asks.
