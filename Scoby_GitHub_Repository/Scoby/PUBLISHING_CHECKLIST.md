# Safe GitHub Publishing Checklist

1. Review `.gitignore`; do not remove the local-config and secrets exclusions.
2. Keep `config/config.json`, `.env`, tokens, API keys, recordings, and model files out of the repository.
3. Search before committing:
   ```powershell
   git grep -n -I -E "api[_-]?key|secret|token|password|Bearer "
   ```
   Review matches manually; this command can also find harmless documentation text.
4. Check staged files:
   ```powershell
   git status
   git diff --cached
   ```
5. Initialize and push:
   ```powershell
   git init
   git add .
   git status
   git commit -m "Initial commit: SCOBY local AI voice assistant"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/scoby.git
   git push -u origin main
   ```
6. Create a public repository named `scoby` on GitHub first. Do not upload `.venv`, local config, voice files, model weights, or recordings.

If a real secret was ever committed, deleting it in a later commit is not enough: revoke/rotate it and clean the Git history.
