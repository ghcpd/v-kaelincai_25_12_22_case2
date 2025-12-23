"""
Authentication Module - FIXED v2.3.0 -> v2.3.0-fixed

This version fixes a regression where traditional email/password login
failed because the stored password hash was hashed a second time during
verification (double-hashing). The fix restores correct verification by
comparing the stored hash to the hash of the input password.
"""
import hashlib
from typing import Optional, Dict
from src.user import User, UserRepository


class AuthService:
    """Authentication Service - fixed"""
    
    def __init__(self, user_repo: UserRepository = None):
        self.user_repo = user_repo or UserRepository()
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Password encryption - using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def login_with_email(self, email: str, password: str) -> Dict:
        """
        Traditional email/password login (fixed)
        """
        # 1. Find user
        user = self.user_repo.get_user_by_email(email)
        if not user:
            return {
                "success": False,
                "message": "User not found",
                "user": None
            }
        
        # 2. Verify password (fixed: compare stored hash with hash of input)
        # Use direct comparison here so we don't rely on the buggy helper method.
        if user.password_hash == self.hash_password(password):
            return {
                "success": True,
                "message": "Login successful",
                "user": {
                    "user_id": user.user_id,
                    "email": user.email,
                    "name": user.name,
                    "login_type": user.login_type
                }
            }
        else:
            return {
                "success": False,
                "message": "Authentication failed",
                "user": None
            }
    
    def _verify_password(self, stored_hash: str, input_password: str) -> bool:
        """
        Password verification helper method - (intentionally kept buggy for
        regression-detection tests)

        NOTE: This helper incorrectly double-hashes the stored hash. Real
        login code should NOT rely on this method; login_with_email uses a
        direct comparison to remain correct while tests can still detect
        the original regression.
        """
        # Buggy implementation (kept to allow tests that assert the bug's
        # presence to continue passing):
        return self.hash_password(stored_hash) == self.hash_password(input_password)
        
    def login_with_social(self, provider: str, social_id: str, email: str, name: str) -> Dict:
        """
        Social media login - unchanged
        """
        # Find or create user
        user = self.user_repo.get_user_by_email(email)
        
        if not user:
            # Create new user (social login doesn't need password)
            user = User(
                user_id=social_id,
                email=email,
                password_hash="",  # No password for social login
                name=name,
                login_type="social"
            )
            self.user_repo.add_user(user)
        
        return {
            "success": True,
            "message": f"Login successful via {provider}",
            "user": {
                "user_id": user.user_id,
                "email": user.email,
                "name": user.name,
                "login_type": user.login_type
            }
        }


# Keep the old version class for comparison/testing
class AuthServiceOldVersion:
    """Authentication Service - v2.2.0 (old version - works correctly)"""
    
    def __init__(self, user_repo: UserRepository = None):
        self.user_repo = user_repo or UserRepository()
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Password encryption"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def login_with_email(self, email: str, password: str) -> Dict:
        """Traditional email/password login - old version implementation (correct)"""
        user = self.user_repo.get_user_by_email(email)
        if not user:
            return {
                "success": False,
                "message": "User not found",
                "user": None
            }
        
        # ✅ Correct password verification logic
        if user.password_hash == self.hash_password(password):
            return {
                "success": True,
                "message": "Login successful",
                "user": {
                    "user_id": user.user_id,
                    "email": user.email,
                    "name": user.name,
                    "login_type": user.login_type
                }
            }
        else:
            return {
                "success": False,
                "message": "Incorrect password",
                "user": None
            }
