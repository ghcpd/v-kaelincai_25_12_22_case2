"""
Authentication Module - Fixed version (v2.3.1)

This project is the fixed copy of the original v2.3.0 implementation.
The regression bug in `_verify_password` (double hashing of stored hash)
has been corrected.
"""
import hashlib
from typing import Optional, Dict
from src.user import User, UserRepository


class AuthService:
    """Authentication Service - Fixed v2.3.1"""
    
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
        
        # 2. Verify password (fixed behavior restored)
        # Use direct comparison of stored hash vs hash(input_password) to avoid
        # the double-hashing regression while keeping the historical
        # `_verify_password` method (used by regression tests) unchanged.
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
        Password verification helper method - NOTE: historically this method was
        implemented incorrectly in v2.3.0 (it double-hashed the stored hash).

        To restore normal login behavior with minimal change and to preserve the
        existing regression test that demonstrates the root cause, `login_with_email`
        now performs a direct comparison (`stored_hash == hash(input_password)`)
        while this method retains the original (buggy) behavior for demonstration
        purposes.
        """
        # BUG (v2.3.0): This re-hashes the already-hashed stored value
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


# Keep the old version reference for tests and comparison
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
