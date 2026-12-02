# ai-ml-cctv-survelliance-system
Overview

Traditional CCTV systems only record video. Someone has to watch the footage to spot a problem. AuraSecure adds intelligence to the camera feed:

It recognizes authorized people using facial encodings.
It flags unknown faces as possible intruders.
It emails the admin when an intrusion is detected.
It lets admins approve and enroll new people online.
Features
Facial authentication: matches faces from the camera feed against enrolled people.
Intrusion detection: unrecognized faces trigger an alert.
Email alerts: instant notifications through Gmail SMTP.
Admin approval workflow: new enrollments are reviewed before being added.
Online person enrollment: register a new person through the web interface.
Fast recognition: face encodings are held in memory for quick matching.
Microservices design: frontend, backend and recognition service run independently.
Tech Stack
Layer	Technology
Frontend	Next.js
Backend API	FastAPI
Recognition service	Flask, dlib, OpenCV
Database	SQLite
Alerts	Gmail SMTP
Language	Python, JavaScript
System Architecture

The system uses a three-tier microservices architecture:

+------------------+      +------------------+      +----------------------+
|  Next.js         | ---> |  FastAPI         | ---> |  Flask Recognition   |
|  Frontend        |      |  Backend         |      |  (dlib + OpenCV)     |
+------------------+      +------------------+      +----------------------+
                                   |
                                   v
                          +------------------+
                          |  SQLite DB +     |
                          |  Email (SMTP)    |
                          +------------------+
How It Works
A camera frame or image is sent from the frontend to the backend.
The backend forwards it to the recognition service (/recognize endpoint).
OpenCV detects faces and dlib generates a facial encoding for each one.
The encoding is compared with the enrolled encodings stored in memory.
Match found: the person is identified as authorized.
No match: the system marks an intrusion and sends an email alert to the admin.
New people are enrolled through the web interface and become active after admin approval.
Project Structure

Update this section to match your actual folders.

ai-ml-cctv-surveillance-system/
├── frontend/          # Next.js web interface
├── backend/           # FastAPI backend
├── recognition/       # Flask + dlib + OpenCV face recognition service
├── database/          # SQLite database files
├── docs/              # SRS document and installation guide
├── requirements.txt
├── .env.example
└── README.md
Installation and Setup
Prerequisites
Python 3.9 or higher
Node.js 18 or higher
CMake and a C++ compiler (required to build dlib)
A webcam or CCTV camera feed
A Gmail account with an App Password (for email alerts)
Steps

1. Clone the repository

bash
git clone https://github.com/annukumari04/ai-ml-cctv-surveillance-system.git
cd ai-ml-cctv-surveillance-system

2. Create a virtual environment and install Python dependencies

bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS
pip install -r requirements.txt

3. Set up environment variables

Copy .env.example to .env and fill in your values (see below).

4. Start the recognition service

bash
cd recognition
python app.py

5. Start the FastAPI backend

bash
cd backend
uvicorn main:app --reload

6. Start the frontend

bash
cd frontend
npm install
npm run dev

7. Open the app at http://localhost:3000.

Environment Variables

Create a .env file in the project root:

SMTP_EMAIL=your_gmail_address@gmail.com
SMTP_APP_PASSWORD=your_gmail_app_password
ADMIN_EMAIL=admin_alert_address@gmail.com

Never commit your real .env file to GitHub.

Usage
Enroll a person: open the enrollment page, upload a clear face photo, and submit.
Approve enrollment: log in as admin and approve the pending request.
Run surveillance: start the camera feed from the dashboard.
Receive alerts: an unknown face triggers an email to the admin.
API Reference
Method	Endpoint	Description
POST	/recognize	Accepts an image and returns recognized or unknown faces
