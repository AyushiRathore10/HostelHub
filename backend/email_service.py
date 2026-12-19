import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL_ADDRESS  = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_welcome_email(to_email: str, full_name: str, username: str, password: str):
    """
    Naye student ko welcome email bhejta hai
    Registration ke baad call hota hai yeh function
    """
    try:
        subject = "Welcome to HostelHub! Your account has been created."

        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; background:#f1f5f9; padding: 30px;">
            <div style="max-width:520px; margin:auto; background:#fff;
                        border-radius:12px; padding:32px; box-shadow:0 4px 20px rgba(0,0,0,0.08);">

                <h2 style="color:#0f172a;">🏢 Welcome to HostelHub!</h2>
                <p style="color:#475569; font-size:15px;">Hi <strong>{full_name}</strong>,</p>
                <p style="color:#475569; font-size:14px;">
                    Your hostel account has been created successfully. Here are your login details:
                </p>

                <div style="background:#f8fafc; border:1px solid #e2e8f0;
                            border-radius:8px; padding:16px; margin:20px 0;">
                    <p style="margin:0 0 8px; font-size:14px; color:#334155;">
                        <strong>Username:</strong> {username}
                    </p>
                    <p style="margin:0; font-size:14px; color:#334155;">
                        <strong>Password:</strong> {password}
                    </p>
                </div>

                <p style="color:#475569; font-size:13px;">
                    Please login and change your password as soon as possible.
                </p>

                <p style="margin-top:28px; font-size:12px; color:#94a3b8;">
                    This is an automated email from HostelHub. Please do not reply.
                </p>
            </div>
        </body>
        </html>
        """

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"]    = f"HostelHub <{EMAIL_ADDRESS}>"
        msg["To"]      = to_email

        msg.attach(MIMEText(body, "html"))

        # Gmail SMTP server se connect karke email bhejo
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.sendmail(EMAIL_ADDRESS, to_email, msg.as_string())

        print(f"Email sent successfully to {to_email}")
        return True

    except Exception as e:
        # Email fail hone pe bhi registration nahi rukegi
        print(f"Email sending failed: {e}")
        return False
