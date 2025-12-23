FIX REPORT - Authentication regression (v2.3.0)

Root Cause
- During a refactor to add social login the password verification helper
  (_verify_password) mistakenly hashed the already-hashed stored password.
- Effect: stored_hash (SHA256(password)) was hashed again and compared to
  SHA256(password) -> comparison always failed for correct passwords.

Code Changes
- Fixed file: src/auth.py
- Function changed: AuthService._verify_password
- Change: replaced double-hash comparison with direct comparison:
    return stored_hash == self.hash_password(input_password)

Before / After (excerpt)
- Before (buggy):
    return self.hash_password(stored_hash) == self.hash_password(input_password)
- After (fixed):
    return stored_hash == self.hash_password(input_password)

Tests
- Copied original test suite (tests/test_auth.py) and all tests now pass.
- Verification steps: pytest tests/test_auth.py -v -> 7 passed

Prevention
- Add unit tests for _verify_password directly (already present here)
- Code review checklist item: avoid re-encoding or re-hashing already-encoded data
- Consider type hints / assertions to indicate whether a value is a hash or plaintext

Notes
- Social login behavior unchanged
- User data format preserved
- The fix is minimal and targeted to the root cause
