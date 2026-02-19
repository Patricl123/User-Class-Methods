# User Management System

## Description:
This project is an object-oriented Python implementation of a user management system, allowing the creation, storage, and management of user records. It includes classes for users, a service to handle user data, and utility functions for generating user IDs, emails, and passwords. The project also includes unit tests for all methods.

## Features:
- **User Class**: Stores details of individual users such as `user_id`, `name`, `surname`, `email`, `password`, and `birthday`.
- **UserService Class**: Manages a collection of users, allowing adding, finding, deleting, updating users, and getting the total number of users.
- **UserUtil Class**: Provides utility functions for generating user IDs, strong passwords, and validating emails.
- **Unit Tests**: Unit tests are included to ensure the correctness of all methods and functionalities.

## Classes:
1. **User**
   - Instance Variables:
     - `user_id`: Unique identifier for the user.
     - `name`: First name of the user.
     - `surname`: Last name of the user.
     - `email`: Email of the user.
     - `password`: Password of the user.
     - `birthday`: Birthday of the user.
   - Methods:
     - `__init__(self, user_id, name, surname, birthday)`: Initializes user details.
     - `get_details(self)`: Returns formatted user details.
     - `get_age(self)`: Computes and returns the user's age.

2. **UserService**
   - Class Attribute:
     - `users`: A dictionary to store all `User` objects (`key` is the `user_id`, `value` is a `User` object).
   - Class Methods:
     - `add_user(cls, user)`: Adds a `User` object to `users`.
     - `find_user(cls, user_id)`: Finds a user by `user_id`.
     - `delete_user(cls, user_id)`: Deletes a user by `user_id`.
     - `update_user(cls, user_id, user_update)`: Updates user attributes using a `user_update` object.
     - `get_number(cls)`: Returns the number of users.

3. **UserUtil**
   - Static Methods:
     - `generate_user_id()`: Generates a unique 9-digit `user_id`, where the first 2 digits are from the current year.
     - `generate_password()`: Generates a strong password with a minimum length of 8 characters and includes uppercase, lowercase, digits, and special characters.
     - `is_strong_password(password)`: Validates if a given password is strong.
     - `generate_email(name, surname, domain)`: Generates an email address from `name`, `surname`, and `domain`.
     - `validate_email(email)`: Validates an email address format.

## Running the Code:
1. Clone the repository to your local machine.
   ```bash
   git clone https://github.com/your_username/User-Management-System.git
