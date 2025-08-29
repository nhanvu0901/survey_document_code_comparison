# User Management System Documentation

## Overview

The User Management System is a simple Python application that provides basic user authentication and profile management functionality. It stores user data in JSON format and provides essential CRUD operations for user accounts.

## Features

- User registration and account creation
- Password hashing using SHA-256
- User authentication
- User profile retrieval
- JSON-based data persistence

## Installation

```bash
pip install -r requirements.txt
```

## Basic Usage

### Creating a User Manager Instance

```python
from user_management import UserManager

manager = UserManager("users.json")
```

### User Operations

#### Creating Users
```python
success = manager.create_user("username", "password", "email@example.com")
```

#### Authenticating Users
```python
is_valid = manager.authenticate("username", "password")
```

#### Getting User Information
```python
user_data = manager.get_user("username")
```

## API Reference

### UserManager Class

The main class that handles all user management operations.

#### Constructor
- `__init__(self, data_file: str = "users.json")`
  - Initializes the user manager with specified data file

#### Methods

**create_user(username, password, email)**
- Creates a new user account
- Parameters:
  - `username` (str): Unique username
  - `password` (str): Plain text password (will be hashed)
  - `email` (str): User email address
- Returns: `bool` - True if successful, False if user already exists

**authenticate(username, password)**
- Validates user credentials
- Parameters:
  - `username` (str): Username to authenticate
  - `password` (str): Plain text password
- Returns: `bool` - True if credentials are valid

**get_user(username)**
- Retrieves user information (excluding password)
- Parameters:
  - `username` (str): Username to retrieve
- Returns: `Dict` or `None` - User data without password

**list_users()**
- Returns list of all usernames
- Returns: `List[str]` - All registered usernames

## Data Structure

User data is stored in the following format:

```json
{
  "username": {
    "password": "hashed_password",
    "email": "user@example.com",
    "created_at": "2024-01-01T12:00:00",
    "is_active": true
  }
}
```

## Security Considerations

- Passwords are hashed using SHA-256
- Original passwords are never stored
- User data is persisted in JSON format
- No additional security measures implemented

## Example Usage

```python
def main():
    manager = UserManager()
    
    # Create users
    manager.create_user("john_doe", "password123", "john@example.com")
    manager.create_user("jane_smith", "securepass", "jane@example.com")
    
    # Authenticate
    if manager.authenticate("john_doe", "password123"):
        user = manager.get_user("john_doe")
        print(f"Welcome {user['email']}")
```

## Limitations

- No password strength validation
- No account lockout mechanisms
- No role-based access control
- Simple JSON storage (not suitable for production)
- No logging or audit trail

## Future Improvements

- Add password complexity requirements
- Implement account lockout after failed attempts
- Add role-based permissions
- Use proper database storage
- Add logging and monitoring