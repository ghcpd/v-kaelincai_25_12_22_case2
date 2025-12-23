Issue project (fixed) - Authentication

This repository is a fixed version of the authentication regression from v2.3.0.

What was fixed
- Root cause: password verification double-hashed the stored password hash.
- Fix: _verify_password now compares stored_hash == hash(input_password).

Run tests
- pytest tests/test_auth.py -v

All tests should pass in this fixed copy.