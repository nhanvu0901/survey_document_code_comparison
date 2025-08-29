"""
User Management System
A simple user management system with authentication and profile management.
"""

import hashlib
import json
import os
from datetime import datetime
from typing import Dict, List, Optional


class UserManager:
    def __init__(self, data_file: str = "users.json"):
        self.data_file = data_file
        self.users = self._load_users()

    def _load_users(self) -> Dict:
        """Load users from JSON file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {}

    def _save_users(self) -> None:
        """Save users to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.users, f, indent=2)

    def _hash_password(self, password: str) -> str:
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()

    def create_user(self, username: str, password: str, email: str) -> bool:
        """Create a new user account"""
        if username in self.users:
            return False

        self.users[username] = {
            "password": self._hash_password(password),
            "email": email,
            "created_at": datetime.now().isoformat(),
            "is_active": True
        }
        self._save_users()
        return True

    def authenticate(self, username: str, password: str) -> bool:
        """Authenticate user with username and password"""
        if username not in self.users:
            return False

        hashed = self._hash_password(password)
        return self.users[username]["password"] == hashed

    def get_user(self, username: str) -> Optional[Dict]:
        """Get user information (excluding password)"""
        if username not in self.users:
            return None

        user_data = self.users[username].copy()
        del user_data["password"]
        return user_data

    def list_users(self) -> List[str]:
        """List all usernames"""
        return list(self.users.keys())


def main():
    manager = UserManager()

    # Create sample users
    manager.create_user("john_doe", "password123", "john@example.com")
    manager.create_user("jane_smith", "securepass", "jane@example.com")

    # Test authentication
    if manager.authenticate("john_doe", "password123"):
        print("Authentication successful")
        user = manager.get_user("john_doe")
        print(f"User: {user}")

    print(f"Total users: {len(manager.list_users())}")


if __name__ == "__main__":
    main()