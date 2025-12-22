"""
Authentication module tests
Includes test cases for v2.3.0 regression issue
"""
import pytest
import os
import sys

# Add project root directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.auth import AuthService, AuthServiceOldVersion
from src.user import UserRepository


class TestAuthenticationRegression:
    """Test authentication functionality regression issues"""
    
    @pytest.fixture
    def auth_service_new(self):
        """Create new version authentication service (v2.3.0 - has bug)"""
        return AuthService()
    
    @pytest.fixture
    def auth_service_old(self):
        """Create old version authentication service (v2.2.0 - works correctly)"""
        return AuthServiceOldVersion()
    
    def test_traditional_login_fails_in_new_version(self, auth_service_new):
        """
        ✅ Test 1: Traditional email login now works (regression issue FIXED)
        
        Scenario: Existing user tries to login with correct email and password
        Expected: Login successful
        Previous (v2.3.0): Authentication failed (regression bug)
        Current (v2.3.1): Login successful (bug fixed)
        """
        # Use existing test user
        email = "alice@example.com"
        password = "Hello123"  # Alice's correct password
        
        # Perform login
        result = auth_service_new.login_with_email(email, password)
        
        # Assert: Should login successfully - BUG IS NOW FIXED
        assert result["success"] is True, \
            f"User should be able to login with correct password! Error: {result['message']}"
        assert result["user"] is not None
        assert result["user"]["email"] == email
        assert result["user"]["name"] == "Alice Chen"
    
    def test_traditional_login_works_in_old_version(self, auth_service_old):
        """
        ✅ Test 2: Traditional email login works normally in old version (comparison test)
        
        Verify that old version functionality is normal, proving this is a refactoring-introduced issue
        """
        email = "alice@example.com"
        password = "Hello123"
        
        # Perform login
        result = auth_service_old.login_with_email(email, password)
        
        # Assert: Old version should work normally
        assert result["success"] is True
        assert result["user"] is not None
        assert result["user"]["email"] == email
        assert result["message"] == "Login successful"
    
    def test_all_existing_users_cannot_login(self, auth_service_new):
        """
        ✅ Test 3: All existing users can now login (regression issue FIXED)
        
        Test multiple users to prove that the regression bug has been fixed
        Previous (v2.3.0): All users failed to login
        Current (v2.3.1): All users can successfully login
        """
        # Test data: All users in users.json
        test_users = [
            {"email": "alice@example.com", "password": "Hello123", "name": "Alice Chen"},
            {"email": "bob@example.com", "password": "123", "name": "Bob Wang"},
            {"email": "charlie@example.com", "password": "123456", "name": "Charlie Liu"},
        ]
        
        failed_logins = []
        
        for user_data in test_users:
            result = auth_service_new.login_with_email(
                user_data["email"], 
                user_data["password"]
            )
            
            if not result["success"]:
                failed_logins.append(user_data["email"])
        
        # Assert: No users should fail login (BUG IS FIXED)
        assert len(failed_logins) == 0, \
            f"Users that failed to login: {failed_logins}. " \
            f"All existing users should be able to login after bug fix."
    
    def test_social_login_still_works(self, auth_service_new):
        """
        ✅ Test 4: Social media login works normally (new feature unaffected)
        
        Verify that newly added social media login is working
        Proves the issue is limited to traditional email login
        """
        result = auth_service_new.login_with_social(
            provider="Google",
            social_id="google_123456",
            email="newuser@gmail.com",
            name="New User"
        )
        
        # Assert: Social login should work normally
        assert result["success"] is True
        assert result["user"]["email"] == "newuser@gmail.com"
        assert "Google" in result["message"]
    
    def test_wrong_password_detection(self, auth_service_new):
        """
        ✅ Test 5: Wrong password should be correctly rejected
        
        Verify that even with the bug, incorrect passwords are still rejected
        This is a boundary condition test
        """
        result = auth_service_new.login_with_email(
            "alice@example.com",
            "wrong_password"
        )
        
        # Assert: Wrong password should be rejected (this behavior should be correct)
        assert result["success"] is False
        assert "Authentication failed" in result["message"]


class TestPasswordHashing:
    """Test password encryption logic"""
    
    def test_password_hash_consistency(self):
        """
        Test 6: Password hash consistency
        
        Verify that the same password hashed multiple times produces the same hash
        """
        auth = AuthService()
        password = "test_password_123"
        
        hash1 = auth.hash_password(password)
        hash2 = auth.hash_password(password)
        
        assert hash1 == hash2, "Same password should produce the same hash"
    
    def test_bug_root_cause_double_hashing(self):
        """
        🐛 Test 7: Root cause analysis - double hashing problem (DEMONSTRATION ONLY)
        
        This test demonstrates how the bug worked (for educational purposes):
        The old buggy _verify_password method hashed the already-encrypted hash again
        
        With the fix in place, this test verifies that the bug has been corrected
        """
        auth = AuthService()
        
        # Simulate password hash stored in database (already encrypted once)
        original_password = "Hello123"
        stored_hash = auth.hash_password(original_password)  # First encryption
        
        # Demonstrate: double hashing is different from single hashing
        double_hashed = auth.hash_password(stored_hash)  # Second encryption (wrong)
        single_hashed = auth.hash_password(original_password)  # Correct encryption
        
        # This shows the bug's essence - they should be different
        assert double_hashed != single_hashed, \
            "Double hash != single hash, this demonstrates the bug's nature"
        
        # Verify that the FIXED _verify_password works correctly
        # It should now return True, because the bug is fixed
        result = auth._verify_password(stored_hash, original_password)
        assert result is True, \
            "Fixed _verify_password: should return True when password matches"


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, "-v", "--tb=short"])
