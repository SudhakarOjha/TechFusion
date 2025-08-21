import streamlit as st
import psutil
from twilio.rest import Client
import smtplib
from email.message import EmailMessage
from googlesearch import search
from PIL import Image, ImageDraw
import requests
import cv2
import numpy as np
import paramiko
import boto3
import os
from botocore.exceptions import ClientError

# =============== Sidebar ===============
st.sidebar.title("Dashboard Menu")
category = st.sidebar.selectbox("Select Category", ["Home", "Python", "Linux", "AWS Cloud", "Case Study"])

# =============== HOME SECTION ===============
if category == "Home":
    st.title(" Multi-Task Automation Dashboard")
    st.markdown("""
    Welcome to your **All-in-One Automation Dashboard** 🎉  

    🔹 Perform **Python automations** (Email, WhatsApp, SMS, Instagram, Google Search, etc.)  
    🔹 Run **Linux commands** on remote servers via SSH  
    🔹 Deploy and manage **AWS Cloud resources** (EC2, S3, RDS, SNS)  
    🔹 Explore **Case Studies with AI models**  

    👉 Select a category from the **sidebar** to begin.
    """)

# =============== PYTHON SECTION ===============
elif category == "Python":
    task = st.sidebar.selectbox("Select Task", [
        "Read RAM",
        "Send WhatsApp Message via Twilio",
        "Send SMS via Twilio",
        "Send Email",
        "Make a Call via Twilio",
        "Google Search",
        "Post on Instagram",
        "Download Website Data",
        "Send Anonymous Email",
        "Send LinkedIn Message",
        "Create Digital Image"
    ])

    # 1. RAM read
    if task == "Read RAM":
        st.header("💻 Read RAM Information")
        ram = psutil.virtual_memory()
        st.write(f"**Total RAM:** {ram.total / (1024**3):.2f} GB")
        st.write(f"**Available RAM:** {ram.available / (1024**3):.2f} GB")
        st.write(f"**Used RAM:** {ram.used / (1024**3):.2f} GB")
        st.write(f"**RAM Usage:** {ram.percent}%")

    # 2. WhatsApp via Twilio
    elif task == "Send WhatsApp Message via Twilio":
        st.header("📱 Send WhatsApp Message (Twilio)")
        account_sid = st.text_input("Twilio Account SID")
        auth_token = st.text_input("Twilio Auth Token", type="password")
        from_whatsapp = st.text_input("From WhatsApp Number (e.g. whatsapp:+14155238886)")
        to_whatsapp = st.text_input("To WhatsApp Number (e.g. whatsapp:+91XXXXXXXXXX)")
        message_body = st.text_area("Message")
        if st.button("Send WhatsApp"):
            try:
                client = Client(account_sid, auth_token)
                message = client.messages.create(
                    body=message_body,
                    from_=from_whatsapp,
                    to=to_whatsapp
                )
                st.success(f"WhatsApp message sent! SID: {message.sid}")
            except Exception as e:
                st.error(f"Failed: {e}")

    # 3. Send SMS via Twilio
    elif task == "Send SMS via Twilio":
        st.header("📩 Send SMS")
        account_sid = st.text_input("Twilio Account SID")
        auth_token = st.text_input("Twilio Auth Token", type="password")
        from_number = st.text_input("From Number (e.g. +1XXXXXXXXXX)")
        to_number = st.text_input("To Number (e.g. +91XXXXXXXXXX)")
        sms_body = st.text_area("SMS Message")
        if st.button("Send SMS"):
            try:
                client = Client(account_sid, auth_token)
                message = client.messages.create(
                    from_=from_number,
                    to=to_number,
                    body=sms_body
                )
                st.success(f"SMS sent! SID: {message.sid}")
            except Exception as e:
                st.error(f"Failed: {e}")

    # 4. Send Email
    elif task == "Send Email":
        st.header("📧 Send Email via Gmail")
        sender_email = st.text_input("Sender Email")
        app_password = st.text_input("App Password (16-digit)", type="password")
        receiver_email = st.text_input("Receiver Email")
        subject = st.text_input("Subject")
        body = st.text_area("Email Body")
        if st.button("Send Email"):
            try:
                msg = EmailMessage()
                msg.set_content(body)
                msg['Subject'] = subject
                msg['From'] = sender_email
                msg['To'] = receiver_email
                with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                    server.login(sender_email, app_password)
                    server.send_message(msg)
                st.success("Email sent successfully!")
            except Exception as e:
                st.error(f"Failed: {e}")

    # 5. Make a Call via Twilio
    elif task == "Make a Call via Twilio":
        st.header("📞 Make a Call (Twilio)")
        account_sid = st.text_input("Twilio Account SID")
        auth_token = st.text_input("Twilio Auth Token", type="password")
        from_number = st.text_input("From Number (e.g. +1XXXXXXXXXX)")
        to_number = st.text_input("To Number (e.g. +91XXXXXXXXXX)")
        if st.button("Call"):
            try:
                client = Client(account_sid, auth_token)
                call = client.calls.create(
                    to=to_number,
                    from_=from_number,
                    url="http://demo.twilio.com/docs/voice.xml"
                )
                st.success(f"Call initiated! SID: {call.sid}")
            except Exception as e:
                st.error(f"Failed: {e}")

    # 6. Google Search
    elif task == "Google Search":
        st.header("🔍 Google Search")
        query = st.text_input("Search Query")
        if st.button("Search"):
            try:
                results = list(search(query, num=5, stop=5, pause=2))
                for i, link in enumerate(results, start=1):
                    st.write(f"{i}. {link}")
            except Exception as e:
                st.error(f"Failed: {e}")

    # 7. Instagram Post
    elif task == "Post on Instagram":
        st.header("📸 Post on Instagram (Instabot)")
        st.info("This will log in to your Instagram account and post an image.")
        username = st.text_input("Instagram Username")
        password = st.text_input("Instagram Password", type="password")
        image_path = st.text_input("Image Path")
        caption = st.text_area("Caption")
        if st.button("Post"):
            try:
                from instabot import Bot
                bot = Bot()
                bot.login(username=username, password=password)
                bot.upload_photo(image_path, caption=caption)
                st.success("Posted successfully!")
            except Exception as e:
                st.error(f"Failed: {e}")

    # 8. Download Website
    elif task == "Download Website Data":
        st.header("🌍 Download Website HTML")
        url = st.text_input("Website URL")
        if st.button("Download"):
            try:
                html = requests.get(url).text
                with open("website.html", "w", encoding="utf-8") as f:
                    f.write(html)
                st.success("Website saved as website.html")
            except Exception as e:
                st.error(f"Failed: {e}")

    # 9. Create Digital Image
    elif task == "Create Digital Image":
        st.header("🎨 Create Digital Image")
        if st.button("Generate"):
            img = Image.new("RGB", (300, 300), color=(255, 255, 255))
            draw = ImageDraw.Draw(img)
            draw.rectangle([50, 50, 250, 250], fill=(255, 0, 0))
            img.save("my_image.png")
            st.image(img, caption="Generated Image")
            st.success("Image saved as my_image.png")

# =============== LINUX SECTION ===============
elif category == "Linux":
    st.header("💻 Run Linux Commands via SSH")
    hostname = st.text_input("Hostname/IP")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    command = st.text_area("Enter Linux command")
    if st.button("Run Command"):
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(hostname, username=username, password=password)
            stdin, stdout, stderr = ssh.exec_command(command)
            st.text(stdout.read().decode())
            ssh.close()
        except Exception as e:
            st.error(e)

# =============== AWS CLOUD SECTION ===============
elif category == "AWS Cloud":
    st.header("☁️ AWS Cloud Automation")

    st.subheader("🔑 Enter AWS Credentials")
    aws_access = st.text_input("AWS Access Key")
    aws_secret = st.text_input("AWS Secret Key", type="password")
    aws_region = st.text_input("AWS Region", value="us-east-1")

    if aws_access and aws_secret and aws_region:
        session = boto3.Session(
            aws_access_key_id=aws_access,
            aws_secret_access_key=aws_secret,
            region_name=aws_region
        )

        aws_task = st.sidebar.selectbox("Select AWS Task", [
            "Upload File to S3",
            "Launch EC2 Instance",
            "Create RDS Instance",
            "Setup SNS Alert"
        ])

        # Upload File to S3
        if aws_task == "Upload File to S3":
            st.subheader("📂 Upload File to S3")
            bucket_name = st.text_input("S3 Bucket Name")
            uploaded_file = st.file_uploader("Choose a file")
            if uploaded_file and st.button("Upload"):
                try:
                    s3 = session.client("s3")
                    s3.upload_fileobj(uploaded_file, bucket_name, uploaded_file.name)
                    st.success(f"File uploaded to S3://{bucket_name}/{uploaded_file.name}")
                except Exception as e:
                    st.error(e)

        # Launch EC2 Instance
        elif aws_task == "Launch EC2 Instance":
            st.subheader("💻 Launch EC2")
            ami = st.text_input("AMI ID", value="ami-0c55b159cbfafe1f0")
            instance_type = st.text_input("Instance Type", value="t2.micro")
            key_name = st.text_input("Key Pair Name")
            if st.button("Launch Instance"):
                try:
                    ec2 = session.client("ec2")
                    instance = ec2.run_instances(
                        ImageId=ami,
                        InstanceType=instance_type,
                        MinCount=1,
                        MaxCount=1,
                        KeyName=key_name
                    )
                    st.success(f"EC2 Instance Launched: {instance['Instances'][0]['InstanceId']}")
                except Exception as e:
                    st.error(e)

        # Create RDS
        elif aws_task == "Create RDS Instance":
            st.subheader("🗄️ Create RDS MySQL")
            db_id = st.text_input("DB Identifier", value="streamlitdb")
            db_user = st.text_input("Master Username")
            db_pass = st.text_input("Master Password", type="password")
            if st.button("Create RDS"):
                try:
                    rds = session.client("rds")
                    rds.create_db_instance(
                        DBInstanceIdentifier=db_id,
                        AllocatedStorage=20,
                        DBInstanceClass="db.t2.micro",
                        Engine="mysql",
                        MasterUsername=db_user,
                        MasterUserPassword=db_pass
                    )
                    st.success(f"RDS Instance creation started: {db_id}")
                except Exception as e:
                    st.error(e)

        # SNS Alerts
        elif aws_task == "Setup SNS Alert":
            st.subheader("🔔 Setup SNS Topic")
            topic_name = st.text_input("Topic Name", value="my-alerts")
            if st.button("Create SNS Topic"):
                try:
                    sns = session.client("sns")
                    topic = sns.create_topic(Name=topic_name)
                    st.success(f"SNS Topic Created: {topic['TopicArn']}")
                    st.info("⚠️ Add subscriptions manually in AWS Console for email/SMS delivery.")
                except Exception as e:
                    st.error(e)

# =============== CASE STUDY SECTION ===============
#elif category == "Case Study":
#    st.title("📊 LLM Model Comparison Guide")
 #   st.info("Deploy LLaMA and DeepSeek models on a cloud server, run prompts, compare, and log performance.")
