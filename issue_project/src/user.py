"""
User Model Module
Defines user data structures and basic operations
"""
from typing import Optional, Dict
import json
import os


class User:
    """User class"""
    
    def __init__(self, user_id: str, email: str, password_hash: str, name: str, login_type: str = "email"):
        self.user_id = user_id
        self.email = email
        self.password_hash = password_hash
        self.name = name
        self.login_type = login_type  # "email" or "social"
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "user_id": self.user_id,
            "email": self.email,
            "password_hash": self.password_hash,
            "name": self.name,
            "login_type": self.login_type
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'User':
        """Create user object from dictionary"""
        return cls(
            user_id=data["user_id"],
            email=data["email"],
            password_hash=data["password_hash"],
            name=data["name"],
            login_type=data.get("login_type", "email")
        )


class UserRepository:
    """User data repository"""
    
    def __init__(self, data_file: str = None):
        if data_file is None:
            # Default to data/users.json
            current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            data_file = os.path.join(current_dir, "data", "users.json")
        
        self.data_file = data_file
        self.users = self._load_users()
    
    def _load_users(self) -> Dict[str, User]:
        """Load user data from file"""
        if not os.path.exists(self.data_file):
            return {}
        
        with open(self.data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        users = {}
        for user_data in data:
            user = User.from_dict(user_data)
            users[user.email] = user
        
        return users
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email address"""
        return self.users.get(email)
    
    def add_user(self, user: User):
        """Add user"""
        self.users[user.email] = user
        self._save_users()
    
    def _save_users(self):
        """Save user data to file"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            data = [user.to_dict() for user in self.users.values()]
            json.dump(data, f, indent=2, ensure_ascii=False)
