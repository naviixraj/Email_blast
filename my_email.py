import smtplib
from email.message import EmailMessage
count=int(input('how many times you want to sent: '))
email=input('enter you email: ')
try:
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login("your_email@gmail.com", "app_password")
        print('login successfully')
        for i in range(count):
            msg = EmailMessage()
            msg['Subject'] = "Subject shown on the cover of the email"
            msg['From'] = 'your_email'
            msg['To'] = email
            msg.set_content('content')
            smtp.send_message(msg)
            print("Success: Email sent!")
except smtplib.SMTPAuthenticationError:
    print("Error: The App Password was rejected. Check 2-Step Verification.")
except Exception as e:
    print(f"An error occurred: {e}")


