# message-unsend

Entry program for the make.fun bounty "The Message You Wish You Could
Unsend": writes one plain-text message (160 characters or fewer, no
explanation, just the line) to `/output/entry.txt`.

Run: `python3 main.py` (optional output path as argv[1], or set
`ENTRY_OUTPUT`). Tests: `python3 -m pytest tests/ -q` or
`python3 -m unittest discover tests`.

Candidate critique and backups live in `docs/kandidat.md`.
