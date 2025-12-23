# issue_project_fixed — Authentication bugfix

This repository is a fixed copy of the vulnerable `issue_project` (v2.3.0).
It corrects a regression in traditional email/password authentication (double-hashing).

Summary:
- Fix: _verify_password() no longer double-hashes stored password hashes
- Result: All traditional login tests pass and social login remains unchanged

Quick verification

```powershell
# from repository root
pip install -r requirements.txt
pytest tests/test_auth.py -v
```

What changed: see `FIX_REPORT.md` for full analysis and before/after snippets.
