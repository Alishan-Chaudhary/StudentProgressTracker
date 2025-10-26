import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def sendemail(receiver_email,student_name):
    sender_email = "alishanc063@gmail.com"
    receiver_email = receiver_email
    password = "ycle kkei suoy qwqs"
    
    student_name = student_name
    progress = ()
    # Completed = []
    # incompleted = []

    subject = "test email"
    # body = f"Hello {student_name},\n Your progress is {progress}.\n Competed Exercise:{Completed}. \n Pending Exercises:{incompleted}. "

    body = f"hello{student_name}, \n this a test email"

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body,'plain'))


    smtp_server = "smtp.gmail.com"
    smtp_port = 587

    with smtplib.SMTP(smtp_server,smtp_port) as server:
        server.starttls()
        server.login(sender_email,password)
        text = msg.as_string()
        server.sendmail(sender_email,receiver_email,text)


