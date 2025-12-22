#!/usr/bin/env python
"""
Manual Functionality Validation Tests
Validates the authentication system without pytest
"""

print("=" * 80)
print("MANUAL FUNCTIONALITY VALIDATION")
print("=" * 80)

from src.auth import AuthService
from src.user import UserRepository

# Initialize the service
auth = AuthService()
print("\n✓ AuthService initialized successfully")
print("✓ UserRepository loaded successfully")

# Test 1: Traditional Login - Valid Users
print("\n" + "=" * 80)
print("TEST 1: Traditional Login with Valid Credentials")
print("=" * 80)

test_users = [
    ("alice@example.com", "Hello123", "Alice Chen"),
    ("bob@example.com", "123", "Bob Wang"),
    ("charlie@example.com", "123456", "Charlie Liu"),
]

for email, password, expected_name in test_users:
    result = auth.login_with_email(email, password)
    status = "✓ PASS" if result["success"] else "✗ FAIL"
    print(f"\n{status}: {email}")
    print(f"  Success: {result['success']}")
    print(f"  Message: {result['message']}")
    if result["user"]:
        print(f"  User Name: {result['user']['name']}")
        print(f"  Login Type: {result['user']['login_type']}")

# Test 2: Traditional Login - Wrong Password
print("\n" + "=" * 80)
print("TEST 2: Traditional Login with Wrong Password")
print("=" * 80)

result = auth.login_with_email("alice@example.com", "WrongPassword123")
status = "✓ PASS" if not result["success"] else "✗ FAIL"
print(f"\n{status}: Wrong password correctly rejected")
print(f"  Success: {result['success']}")
print(f"  Message: {result['message']}")

# Test 3: Traditional Login - User Not Found
print("\n" + "=" * 80)
print("TEST 3: Traditional Login - Non-existent User")
print("=" * 80)

result = auth.login_with_email("nonexistent@example.com", "Password123")
status = "✓ PASS" if not result["success"] else "✗ FAIL"
print(f"\n{status}: Non-existent user correctly rejected")
print(f"  Success: {result['success']}")
print(f"  Message: {result['message']}")

# Test 4: Social Login
print("\n" + "=" * 80)
print("TEST 4: Social Media Login")
print("=" * 80)

result = auth.login_with_social(
    provider="Google",
    social_id="google_test_123",
    email="socialtest@gmail.com",
    name="Social Test User"
)
status = "✓ PASS" if result["success"] else "✗ FAIL"
print(f"\n{status}: Social login successful")
print(f"  Success: {result['success']}")
print(f"  Message: {result['message']}")
print(f"  User Email: {result['user']['email']}")
print(f"  Login Type: {result['user']['login_type']}")

# Test 5: Password Hashing Consistency
print("\n" + "=" * 80)
print("TEST 5: Password Hashing Consistency")
print("=" * 80)

password = "TestPassword123"
hash1 = auth.hash_password(password)
hash2 = auth.hash_password(password)
status = "✓ PASS" if hash1 == hash2 else "✗ FAIL"
print(f"\n{status}: Same password produces same hash")
print(f"  Hash 1: {hash1[:32]}...")
print(f"  Hash 2: {hash2[:32]}...")
print(f"  Match: {hash1 == hash2}")

print("\n" + "=" * 80)
print("MANUAL VALIDATION COMPLETE")
print("=" * 80)
