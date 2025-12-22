"""
Authentication Module - v2.3.0
Added social media login functionality, refactored authentication logic

⚠️ WARNING: This version contains a regression bug
Traditional email/password login functionality is broken after refactoring
"""
import hashlib
from typing import Optional, Dict
from src.user import User, UserRepository


class AuthService:
    """Authentication Service - v2.3.0"""
    
    def __init__(self, user_repo: UserRepository = None):
        self.user_repo = user_repo or UserRepository()
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Password encryption - using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def login_with_email(self, email: str, password: str) -> Dict:
        """
        Traditional email/password login
        
        ⚠️ BUG LOCATION: This function contains a regression issue
        """
        # 1. Find user
        user = self.user_repo.get_user_by_email(email)
        if not user:
            return {
                "success": False,
                "message": "User not found",
                "user": None
            }
        
        # 2. Verify password
        # 🐛 BUG: This is where the problem lies!
        # During refactoring, password was incorrectly double-hashed
        # Old version code (correct):
        #     if user.password_hash == self.hash_password(password):
        # 
        # New version code (incorrect):
        #     In v2.3.0 refactoring, to unify social media login and email login verification
        #     Developer introduced the _verify_password method
        #     But incorrectly hashed the already-encrypted password_hash again inside that method
        if self._verify_password(user.password_hash, password):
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
        Password verification helper method - v2.3.0 new addition
        
        ⚠️ This is the root cause of the bug
        """
        # 🐛 BUG: Here stored_hash is hashed again!
        # The correct approach should be:
        #     return stored_hash == self.hash_password(input_password)
        # 
        # But during refactoring, it was incorrectly written as:
        #     Treating stored_hash as plaintext password and hashing it again
        return self.hash_password(stored_hash) == self.hash_password(input_password)
        
        # Result:
        # stored_hash = SHA256("password123")  # Stored in database
        # input_password = "password123"       # User input
        # 
        # During comparison:
        # SHA256(SHA256("password123")) == SHA256("password123")  # False!
    
    def login_with_social(self, provider: str, social_id: str, email: str, name: str) -> Dict:
        """
        Social media login - v2.3.0 new feature
        
        This feature works correctly because it doesn't rely on password verification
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
# Below is for reference, showing the correct implementation before refactoring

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
