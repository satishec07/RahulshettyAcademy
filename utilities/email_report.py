import smtplib
import ssl
from email.message import EmailMessage


def send_email_report(report_path, sender_email, sender_password, receiver_email):
    # Create Email
    msg = EmailMessage()
    msg["Subject"] = "Pytest Automation Test Report"
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg.set_content("Hi,\n\nPlease find attached the latest Pytest Automation Report.\n\nRegards,\nAutomation Team")

    # Attach report.html file
    with open(report_path, "rb") as f:
        file_data = f.read()
        file_name = f.name
    msg.add_attachment(file_data, maintype="text", subtype="html", filename=file_name)

    # Send Email via Gmail SMTP (or your SMTP server)
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)
        print("✅ Report sent successfully!")


# Usage python Copy Edit
if __name__ == "__main__":
    report_file = "C:\\Users\\SATISH\\PycharmProjectOne\\HerokuappImple\\report.html"  # path of pytest-html report
    send_email_report(
        report_path=report_file,
        sender_email="satishec2017@gmail.com",
        sender_password="Satish008#",  # use App Password if Gmail
        receiver_email="satishec2017@gmail.com"
    )
