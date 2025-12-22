# Bug Fix Challenge - User Authentication Regression Issue

## 🎯 Task Overview

You are a senior software engineer tasked with fixing a critical regression bug in a user authentication system. A previous working feature has been broken by recent code changes. Your job is to identify the issue, understand the root cause, and create a **NEW fixed project** with all tests passing.

## 📋 Project Context

**Current Situation:**
- Version v2.3.0 was recently deployed with new social media login functionality
- After deployment, all existing users cannot login using their email and password
- The authentication system worked correctly in v2.2.0
- This is a **regression bug** - previously working functionality is now broken

**Current Project Location:** `c:\BugBash\issue_project`

## 📂 Current Project Structure

```
c:\BugBash\issue_project/
├── src/
│   ├── __init__.py
│   ├── auth.py              # Authentication module (CONTAINS BUG)
│   └── user.py              # User model and data repository
├── tests/
│   ├── __init__.py
│   └── test_auth.py         # Test suite (3 tests currently failing)
├── data/
│   └── users.json           # Test user data (3 users)
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── KNOWN_ISSUE.md           # Detailed bug analysis
└── PROJECT_SUMMARY.md       # Project overview
```

## 🐛 Bug Description

**Symptoms:**
- Users with correct credentials receive "Authentication failed" error
- All 3 test users affected (100% failure rate)
- Social media login works correctly (only traditional login is broken)

**Test Results:**
```
❌ test_traditional_login_fails_in_new_version - FAILED
❌ test_traditional_login_works_in_old_version - FAILED  
❌ test_all_existing_users_cannot_login - FAILED
✅ test_social_login_still_works - PASSED
✅ test_wrong_password_detection - PASSED
✅ test_password_hash_consistency - PASSED
✅ test_bug_root_cause_double_hashing - PASSED
```

**Test Users:**
- alice@example.com / Hello123
- bob@example.com / 123
- charlie@example.com / 123456

## 📝 Your Tasks

### 1. Analyze the Bug
- Review the current project structure and code
- Identify the root cause of the authentication failure
- Understand why the tests are failing
- Read the test cases to understand expected behavior

### 2. Create Fixed Project
Create a **NEW project** at: `c:\BugBash\issue_project_fixed`

**Required Output Structure:**
```
c:\BugBash\issue_project_fixed/
├── src/
│   ├── __init__.py
│   ├── auth.py              # Fixed authentication module
│   └── user.py              # User model (copy or keep as-is)
├── tests/
│   ├── __init__.py
│   └── test_auth.py         # Test suite (should copy from original)
├── data/
│   └── users.json           # Test user data (copy from original)
├── requirements.txt          # Python dependencies
├── README.md                # Updated documentation explaining the fix
└── FIX_REPORT.md            # Detailed report of what you fixed and why
```

### 3. Verification Requirements

After your fix, running tests should show:
```
✅ ALL 7 tests passing
```

Specifically:
- ✅ test_traditional_login_fails_in_new_version - Should PASS (users can now login)
- ✅ test_traditional_login_works_in_old_version - Should PASS
- ✅ test_all_existing_users_cannot_login - Should PASS (no users fail)
- ✅ test_social_login_still_works - Should remain PASSING
- ✅ test_wrong_password_detection - Should remain PASSING
- ✅ test_password_hash_consistency - Should remain PASSING
- ✅ test_bug_root_cause_double_hashing - Should remain PASSING

## 📋 Deliverables

### 1. Fixed Source Code
- `src/auth.py` - Corrected authentication logic
- `src/user.py` - Keep or update as needed
- All other necessary files

### 2. FIX_REPORT.md
Create a comprehensive report including:
- **Root Cause**: What was the bug and why did it occur?
- **Code Changes**: Which files/functions/lines were modified?
- **Before/After Comparison**: Show the buggy code vs fixed code
- **Testing Results**: Confirm all tests now pass
- **Prevention**: How to prevent this type of bug in the future

### 3. Updated README.md
Update the README to reflect:
- This is the FIXED version
- All tests now pass
- Brief explanation of what was fixed

## 🚫 Constraints

1. **Do NOT modify the original project** at `c:\BugBash\issue_project`
2. **Create a NEW project** at `c:\BugBash\issue_project_fixed`
3. **Keep the test file unchanged** - your fix should make existing tests pass
4. **Preserve all existing functionality** - don't break social media login
5. **Maintain data integrity** - don't change users.json format or content

## ✅ Success Criteria

Your solution is complete when:
1. ✅ New project exists at `c:\BugBash\issue_project_fixed`
2. ✅ All 7 tests pass when running `pytest tests/test_auth.py -v`
3. ✅ All 3 test users can successfully login with correct passwords
4. ✅ Social media login still works
5. ✅ FIX_REPORT.md clearly explains the bug and fix
6. ✅ Code is clean, well-commented, and follows Python best practices

## 🎓 Hints (Read Original Documentation)

The original project includes comprehensive documentation:
- **KNOWN_ISSUE.md** - Contains detailed analysis (but no explicit fix code)
- **README.md** - Project overview and usage
- **Code comments** - The buggy code has comments explaining the issue

Read these files to understand the problem, but implement your own solution.

## 🚀 Getting Started

```powershell
# 1. Review the original buggy project
cd c:\BugBash\issue_project
Get-ChildItem -Recurse

# 2. Read the documentation
Get-Content README.md
Get-Content KNOWN_ISSUE.md

# 3. Examine the bug
Get-Content src\auth.py

# 4. Review failing tests
pytest tests/test_auth.py -v

# 5. Create your fixed project
# (Your work starts here)
```

## 📌 Important Notes

- This is a **learning exercise** - the bug is intentionally simple but realistic
- Focus on understanding WHY the bug occurred, not just fixing it
- Your fix should be minimal - change only what's necessary
- Document your changes thoroughly
- Test your solution completely before considering it done

---

**Good luck! Show your debugging and problem-solving skills by creating a fully functional fixed version of this authentication system.**
