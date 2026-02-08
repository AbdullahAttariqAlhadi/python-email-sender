# Email Automation with Python

This project provides a simple script to automate sending welcome emails using Python's built-in `smtplib` library and Gmail's SMTP server.

## How It Works

The script follows a specific sequence to ensure the email is delivered securely:

1. **User Input**: The script requests the recipient's name and email address.
2. **Message Construction**: It builds an email string containing a Subject and a personalized Body.
3. **Server Connection**: It establishes a connection to `smtp.gmail.com` on port 587.
4. **Security (TLS)**: It upgrades the connection to an encrypted Transport Layer Security (TLS) connection.
5. **Authentication**: It logs into the sender's account using an App Password.
6. **Transmission**: The email is sent, and the server connection is closed.

---

## Setup Instructions

### 1. Gmail Configuration

To allow the script to send emails, you must use an **App Password**. Your standard Gmail login password will not work for security reasons.

* Go to your Google Account settings.
* Ensure **2-Step Verification** is enabled.
* Search for **App Passwords**.
* Generate a new password for "Mail" on a "Windows/Mac Computer".
* Copy the 16-character code.

### 2. Script Customization

Open the script and update the following lines with your credentials:

```python
your_gmail = "yourname@gmail.com"
app_password = "xxxx xxxx xxxx xxxx"

```

### 3. Execution

Run the script using the following command in your terminal:

```bash
python filename.py

```

---
