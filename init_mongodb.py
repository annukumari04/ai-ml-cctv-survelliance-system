from pymongo import MongoClient
from datetime import datetime

# Connection setup
client = MongoClient("mongodb://localhost:27017/")
db = client['FAIAS_DATABASE']

def initialize_er_database():
    # 1. ADMIN Collection (Pink bubble in ER)
    # Attributes: admin_id (PK), name, email, password, contact
    admins = [
        {
            "admin_id": "ADM001", 
            "name": "Annu Kumari", 
            "email": "annu@banasthali.in", 
            "password": "hashed_password", 
            "contact": "9876543210"
        },
        {"admin_id": "ADM002", "name": "Anushka Srivastava", "email": "anushka@banasthali.in", "password": "...", "contact": "..."},
        {"admin_id": "ADM003", "name": "Ashmita Pandey", "email": "ashmita@banasthali.in", "password": "...", "contact": "..."},
        {"admin_id": "ADM004", "name": "Vishakha Teotia", "email": "vishakha@banasthali.in", "password": "...", "contact": "..."}
    ]
    db.admin.insert_many(admins)

    # 2. AUTHENTIC PERSONS Collection (Green bubble in ER)
    # Attributes: id (PK), name, date_added
    # Note: AI Encodings yahan add hongi matching ke liye
    db.authentic_persons.insert_one({
        "id": "AUTH_LAB_01",
        "name": "Authorized Lab Staff",
        "date_added": datetime.now(),
        "face_encoding": [] # Numerical data for AI
    })

    # 3. USER Collection (Yellow bubble in ER)
    # Attributes: user_id (PK), name, email, password
    db.users.insert_one({
        "user_id": "USR101",
        "name": "General User",
        "email": "user@example.com",
        "password": "hashed_password"
    })

    # 4. ALERTS Collection (Grey bubble in ER)
    # Attributes: alert_id (PK), user_id (FK), timestamp
    db.alerts.insert_one({
        "alert_id": "ALT_99",
        "user_id": "USR101",
        "timestamp": datetime.now(),
        "type": "Intrusion Detected"
    })

    # 5. REPORTS Collection (Magenta bubble in ER)
    # Attributes: report_id (PK), type, date
    db.reports.insert_one({
        "report_id": "REP_2024_01",
        "type": "Monthly Security Audit",
        "date": datetime.now()
    })

    # 6. FEEDBACK Collection (Light Green bubble in ER)
    # Attributes: feedback_id (PK), user_id (FK), message
    db.feedback.insert_one({
        "feedback_id": "FB_001",
        "user_id": "USR101",
        "message": "System works perfectly!"
    })

    print("✅ Database successfully generated based on ER Diagram!")

if __name__ == "__main__":
    initialize_er_database()