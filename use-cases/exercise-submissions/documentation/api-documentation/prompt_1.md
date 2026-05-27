Comprehensive Endpoint Documentation
User Registration API
Endpoint
POST /api/users/register
Description

The User Registration endpoint allows new users to create an account in the application.
The endpoint validates user input, checks for duplicate usernames or email addresses, hashes the password securely, stores the user in the database, and sends a confirmation email.

Authentication

No authentication is required for this endpoint because it is intended for new user registration.

Request Body
Content Type
Content-Type: application/json
Required Fields
Field	Type	Required	Description
username	String	Yes	Unique username for the account
email	String	Yes	Valid email address
password	String	Yes	Password with minimum length of 8 characters
Example Request
{
  "username": "johndoe",
  "email": "johndoe@example.com",
  "password": "SecurePass123"
}
Successful Response
Status Code
201 Created
Response Example
{
  "message": "User registered successfully",
  "user": {
    "id": 101,
    "username": "johndoe",
    "email": "johndoe@example.com",
    "created_at": "2026-05-25T10:15:30",
    "role": "user"
  }
}
Error Responses
Missing Required Field
Status Code
400 Bad Request
Example Response
{
  "error": "Missing required field",
  "message": "email is required"
}
Invalid Email Format
Status Code
400 Bad Request
Example Response
{
  "error": "Invalid email",
  "message": "Please provide a valid email address"
}
Weak Password
Status Code
400 Bad Request
Example Response
{
  "error": "Weak password",
  "message": "Password must be at least 8 characters long"
}
Username Already Exists
Status Code
409 Conflict
Example Response
{
  "error": "Username taken",
  "message": "Username is already in use"
}
Email Already Exists
Status Code
409 Conflict
Example Response
{
  "error": "Email exists",
  "message": "An account with this email already exists"
}
Server Error
Status Code
500 Internal Server Error
Example Response
{
  "error": "Server error",
  "message": "Failed to register user"
}
Example Requests and Responses
Example 1 — Successful Registration
Request
POST /api/users/register
{
  "username": "alice123",
  "email": "alice@example.com",
  "password": "Password123"
}
Response
{
  "message": "User registered successfully",
  "user": {
    "id": 102,
    "username": "alice123",
    "email": "alice@example.com",
    "created_at": "2026-05-25T10:20:00",
    "role": "user"
  }
}
Example 2 — Duplicate Username
Request
{
  "username": "alice123",
  "email": "another@example.com",
  "password": "Password123"
}
Response
{
  "error": "Username taken",
  "message": "Username is already in use"
}
Special Considerations
Passwords are securely hashed before storage.
Email addresses are automatically converted to lowercase.
Confirmation emails are sent after successful registration.
The endpoint does not expose password hashes in responses.
Failed email delivery does not prevent successful registration.
Recommended rate limit: 5 registration attempts per minute per IP address.