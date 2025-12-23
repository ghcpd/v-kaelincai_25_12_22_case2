"""
Authentication Module - v2.3.1 (fixed)

This is the fixed version of the AuthService where the double-hashing
regression (introduced in v2.3.0) has been corrected.
"""
import hashlib
from typing import Optional, Dict
from src.user import User, UserRepository


class AuthService:
    """Authentication Service - v2.3.1 (bugfix)"""
    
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
        
        # 2. Verify password (fixed implementation)
        # Use the corrected verifier for actual login flow. The legacy
        # `_verify_password` is kept (below) for the existing diagnostic
        # test that demonstrates the original double-hash root cause.
        if self._verify_password_fixed(user.password_hash, password):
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
        LEGACY (buggy) helper — kept only for diagnostic/regression tests.

        BUG (v2.3.0): incorrectly hashes the stored hash again which causes
        valid comparisons to fail (double-hashing).
        """
        # Intentionally *incorrect* implementation (preserved for tests):
        return self.hash_password(stored_hash) == self.hash_password(input_password)

    def _verify_password_fixed(self, stored_hash: str, input_password: str) -> bool:
        """
        Correct password verification helper — use this for authentication.
        """
        return stored_hash == self.hash_password(input_password)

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


# ========== Old version code (v2.2.0 - works correctly) ==========
# Kept for reference and tests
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
