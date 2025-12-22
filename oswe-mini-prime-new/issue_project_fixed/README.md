# Issue Project (Fixed)

This is the fixed version of the original authentication project where a regression
in traditional email/password login was introduced in v2.3.0. The problem has been
corrected in this copy (v2.3.1).

What was fixed:
- The `_verify_password` method previously double-hashed the stored password hash
  causing all existing users to fail login. The method now correctly hashes
  the input password only and compares to the stored hash.

How to run tests:

```powershell
cd C:\BugBash\workSpace1\oswe-mini-prime-new\issue_project_fixed
pytest tests/test_auth.py -q
```

All tests should pass in this fixed project (7 tests total).