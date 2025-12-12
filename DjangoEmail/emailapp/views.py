from django.shortcuts import redirect, render

from django.core.mail import EmailMultiAlternatives

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from django.conf import settings

# Create your views here.
def index(request):
    return render(request,"index.html")

def sendmail(request):
    if request.method=='POST':
        print("Starting to send mail")
        sender = settings.EMAIL_HOST_USER
        to = request.POST.get('to')
        subject = request.POST.get('subject')
        mailmsg = request.POST.get('mailmsg')




        sendername = sender.split('@')[0]
        print(sendername,"sender")
        receivername= to.split('@')[0]
        print(receivername,"rcvr")


        frommail= sender
        tomail = to
        password = settings.EMAIL_HOST_PASSWORD 

        message = MIMEMultipart("alternative")

        message['Subject'] = subject
        message['FROM'] = frommail
        message['TO'] = tomail

        text = "Hi, This is a test mail send using django admin"
        text = f"Hi {receivername},\n\n{mailmsg}\n\nBest regards,\n{sendername}"

        html = f"""\
        <html>
            <body style="font-family: Arial, sans-serif;">
                <div style="padding: 10px;">
                    <h3 style="color: #007bff;">Hi {receivername},</h3>
                    <p>{mailmsg}</p>
                    <p>Hope you’re doing great!<br>
                    Click below to explore:</p>
                    <a href="#" style="display:inline-block;padding:8px 12px;background:#007bff;color:white;text-decoration:none;border-radius:4px;">Click Me</a>
                    <br><br>
                    <p>Thanks & regards,<br><strong>{sendername}</strong></p>
                </div>
            </body>
        </html>
        """

        try:
            msg = EmailMultiAlternatives(
                subject=subject,
                body=text,
                from_email=sender,
                to=[to]
            )
            msg.attach_alternative(html, "text/html")
            msg.send()

            print("Email sent successfully!")

        except Exception as e:
            print("Error while sending mail:", e)

        return redirect("index")

    return redirect("index")