# User Login Regression Bug Project

## 📋 Project Overview

This is a runnable project that simulates a **real regression bug scenario**. Background:

- **Issue Type**: Regression Bug
- **Version**: v2.3.0
- **Impact**: Traditional email/password login functionality broken after upgrade
- **Severity**: 🔴 High (all existing users cannot login)

## 📂 Project Structure

```
issue_project/
├── src/                    # Source code directory
│   ├── __init__.py
│   ├── auth.py            # Authentication module (contains bug) ⚠️
│   └── user.py            # User model and data repository
├── tests/                 # Test directory
│   ├── __init__.py
│   └── test_auth.py       # Authentication tests (will fail) ❌
├── data/                  # Data directory
│   └── users.json         # Test user data
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── KNOWN_ISSUE.md        # Detailed issue explanation
```

## 🚀 Quick Start

### 1. Install dependencies and run tests

```powershell
# Install dependencies
pip install -r requirements.txt

# Run all tests (will see failed tests)
pytest tests/ -v

# Run tests with detailed output
pytest tests/test_auth.py -v --tb=short
```

### 2. View test results

After running tests, you will see the following **failed test cases**:

- ❌ `test_traditional_login_fails_in_new_version` - Existing users cannot login with correct password
- ❌ `test_all_existing_users_cannot_login` - All users are affected
- ✅ `test_traditional_login_works_in_old_version` - Comparison test: old version works normally
- ✅ `test_social_login_still_works` - New feature itself works normally

## 🐛 Bug Description

### Issue Type
**Regression Bug** - New code changes broke previously working functionality

### Trigger Conditions
- Any existing user attempts to login with correct email and password
- User data exists in database ([data/users.json](data/users.json))

### Expected vs Actual Behavior

| Scenario | Expected Behavior | Actual Behavior |
|---------|------------------|-----------------|
| User logins with correct password | Login successful, redirect to homepage | ❌ Authentication failed |
| User logins with wrong password | Display password error | ✅ Display authentication failed |
| Social media account login | Login successful | ✅ Works normally |

### Affected Files and Locations

**Bug Location**:
- File: [src/auth.py](src/auth.py)
- Class: `AuthService`
- Method: `_verify_password()` (lines 56-68)
- Root Cause: **Double hashing problem** - Already encrypted password hash is encrypted again

```python
# 🐛 Incorrect implementation (current code)
def _verify_password(self, stored_hash: str, input_password: str) -> bool:
    # Error: encrypting stored_hash again
    return self.hash_password(stored_hash) == self.hash_password(input_password)
    # Result: SHA256(SHA256("password")) != SHA256("password")

# ✅ Correct implementation should be:
def _verify_password(self, stored_hash: str, input_password: str) -> bool:
    return stored_hash == self.hash_password(input_password)
```

## 📊 Test User Data

Test data located in [data/users.json](data/users.json):

| Email | Password | Name | Current Status |
|-------|----------|------|---------------|
| alice@example.com | Hello123 | Alice Chen | ❌ Cannot login |
| bob@example.com | 123 | Bob Wang | ❌ Cannot login |
| charlie@example.com | 123456 | Charlie Liu | ❌ Cannot login |

## 🔍 Root Cause Analysis

### Refactoring History

**v2.2.0 (Old Version)** - Works correctly ✅
```python
def login_with_email(self, email: str, password: str):
    user = get_user(email)
    if user.password_hash == self.hash_password(password):  # Direct comparison
        return success
```

**v2.3.0 (New Version)** - Introduces bug ❌
```python
def login_with_email(self, email: str, password: str):
    user = get_user(email)
    if self._verify_password(user.password_hash, password):  # Use new method
        return success

def _verify_password(self, stored_hash: str, input_password: str):
    # 🐛 Bug: Incorrectly encrypts stored_hash again
    return self.hash_password(stored_hash) == self.hash_password(input_password)
```

### Why Was This Bug Introduced?

1. **Refactoring Purpose**: Added social media login, unified authentication flow
2. **Development Error**: When creating `_verify_password()` helper method, mistakenly treated `stored_hash` as plaintext password
3. **Insufficient Testing**: Only tested new social media login, insufficient regression testing of traditional login
4. **Impact Scope**: All existing users (100% of traditional login users affected)

## 📈 Reproduction Steps

1. Clone/download this project
2. Install dependencies: `pip install -r requirements.txt`
3. Run test: `pytest tests/test_auth.py::TestAuthenticationRegression::test_traditional_login_fails_in_new_version -v`
4. Observe test failure showing "Authentication failed"

## 🛠️ Tech Stack

- **Language**: Python 3.8+
- **Test Framework**: pytest
- **Encryption Algorithm**: SHA-256
- **Platform**: Windows 11

## 📝 More Information

For detailed issue analysis and fix approach, see [KNOWN_ISSUE.md](KNOWN_ISSUE.md)

## ⚠️ Notice

- This is a **teaching/demonstration project**, intentionally contains bug for testing and learning
- Bug is clearly marked and documented
- Includes comparison tests (old version vs new version) to prove regression
- **Do not use this code in production environment**
