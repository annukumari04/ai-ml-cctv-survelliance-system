from flask import Flask, render_template, Response, request, redirect, url_for
from pymongo import MongoClient
import cv2

# YEH LINE SABSE ZAROORI HAI (Iske bina @app.route kaam nahi karega)
app = Flask(__name__)

# 1. MongoDB Setup
client = MongoClient("mongodb://localhost:27017/")
db = client['FAIAS_DATABASE']

# 2. Camera Setup
camera = cv2.VideoCapture(0)

def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:
            cv2.putText(frame, "LIVE MONITORING", (20, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

# 3. ROUTES
@app.route('/')
def login_page():
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    count = db.admin.count_documents({})
    return render_template('dashboard.html', admin_count=count)

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    app.run(debug=True)