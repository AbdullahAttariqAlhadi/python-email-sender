import smtplib

def automatic_email():
    user = input("Enter Your Name >>: ")
    email = input("Enter Your Email >>: ")
    
    # Create the email message
    subject = "Welcome!"
    body = f"Dear {user}, Welcome!"
    message = f"Subject: {subject}\n\n{body}"
    
    # Your Gmail credentials
    your_gmail = "yourgmail@gmail.com"  # Replace with YOUR Gmail
    app_password = "abcd efgh ijkl mnop"  # Replace with your 16-char app password
    
    # Connect to Gmail's SMTP server
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()  # Encrypt the connection
    s.login(your_gmail, app_password)
    
    # Send the email
    s.sendmail(your_gmail, email, message)
    s.quit()  # Close the connection
    
    print("Email Sent!")

automatic_email()