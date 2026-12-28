# 🔐 Secure Login System

A secure web-based authentication system developed using Python,
Flask, SQLite, and bcrypt. The project demonstrates user registration,
secure password storage, login authentication, session management,
and protected dashboard access.

---

## 📌 Project Overview

The Secure Login System is a web application designed to
implement essential authentication and security concepts.

It allows users to create an account, securely log in, access a
protected dashboard, and log out of their account.

The application focuses on password security, input validation,
database management, and session-based authentication.

---

## ✨ Features

- User Registration
- Secure User Login
- Bcrypt Password Hashing
- Password Strength Validation
- Confirm Password Validation
- Duplicate Email Detection
- Email and Password Validation
- Session-Based Authentication
- Protected User Dashboard
- Secure Logout and Session Clearing
- HTTP-Only Session Cookies
- SameSite Cookie Configuration
- Responsive User Interface
- Client-Side and Server-Side Validation
- Automated Unit Testing

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Framework |
| SQLite | Database |
| Flask-Bcrypt | Password Hashing |
| HTML5 | Web Page Structure |
| CSS3 | User Interface Styling |
| JavaScript | Client-Side Validation |
| Python-dotenv | Environment Configuration |
| Unittest | Automated Testing |
| Git | Version Control |
| GitHub | Project Hosting |

---

## 📂 Project Structure

    Secure-Login-System/
    │
    ├── app.py
    ├── database.py
    ├── test_app.py
    ├── README.md
    ├── .gitignore
    │
    ├── static/
    │   ├── home.css
    │   ├── style.css
    │   └── script.js
    │
    └── templates/
        ├── home.html
        ├── login.html
        ├── register.html
        └── dashboard.html

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

    git clone https://github.com/Akshali03/Secure-Login-System.git

### Step 2: Navigate to the Project Directory

    cd Secure-Login-System

### Step 3: Create a Virtual Environment

    python -m venv venv

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

    .\venv\Scripts\Activate.ps1

For Linux or macOS:

    source venv/bin/activate

### Step 5: Install Dependencies

    pip install Flask Flask-Bcrypt python-dotenv

### Step 6: Configure Environment Variables

Create a `.env` file in the main project directory.

Add the following configuration:

    SECRET_KEY=your_secret_key_here

For local development, generate a random secret key using:

    python -c "import secrets; print(secrets.token_hex(32))"

Replace the placeholder with your generated secret key.

Do not upload your `.env` file to GitHub.

### Step 7: Run the Application

    python app.py

### Step 8: Open in Browser

    http://127.0.0.1:5000

---

## 🔐 Security Features

### 1. Password Hashing

Passwords are stored as bcrypt hashes instead of plain text.
During login, the entered password is verified against the
stored hash.

### 2. Password Validation

The registration system checks password requirements such as:

- Minimum 8 characters
- Maximum 72 UTF-8 bytes
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character

### 3. Session Management

The application uses Flask sessions to maintain the
authentication state of logged-in users.

### 4. Dashboard Protection

Unauthenticated users are redirected to the login page
when attempting to access the protected dashboard.

### 5. Database Security

Parameterized SQL queries are used to help prevent SQL
injection.

### 6. Cookie Security

The application uses HTTP-only cookies and SameSite
configuration. The local development setup does not
enable the Secure cookie flag because it uses HTTP.

---

## 🧪 Automated Testing

The project uses Python's built-in `unittest` framework.

Run all tests using:

    python -m unittest test_app -v

### Test Results

| Test Case | Status |
|---|---|
| Home Page | Passed |
| Login Page | Passed |
| Registration Page | Passed |
| Unauthorized Dashboard Access | Passed |
| Invalid Login | Passed |
| Successful Registration | Passed |
| Duplicate Email Detection | Passed |
| Password Hashing | Passed |
| Successful Login | Passed |
| Authorized Dashboard Access | Passed |
| Logout and Session Protection | Passed |

**Latest Local Test Summary:**

- Total Tests: 11
- Passed: 11
- Failed: 0
- Errors: 0
- Execution Time: 4.128 seconds
- Success Rate: 100%

The tests use a temporary SQLite database to isolate
test data from the application database.

---

## 🚀 Future Improvements

- CSRF Protection
- Login Rate Limiting
- Account Lockout Mechanism
- Email Verification
- Forgot Password and Password Reset
- Two-Factor Authentication
- HTTPS Configuration
- Production Deployment
- Automated GitHub Actions Testing

---

## 🎯 Learning Outcomes

Through this project, the following concepts were practiced:

- Web application development using Flask
- Secure password storage
- Authentication and authorization
- SQLite database operations
- Server-side and client-side validation
- Session and cookie management
- Automated software testing
- Git and GitHub version control

---

## 👨‍💻 Developer

Developed as a cybersecurity and web application
development learning project.

---

## ⚠️ Disclaimer

This project is developed for educational and internship
purposes. Additional security measures and configuration
are required before using it in a production environment.