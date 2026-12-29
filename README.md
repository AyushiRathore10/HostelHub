# 🏢 HostelHub — Hostel Management System

HostelHub is a full-stack web application for managing hostel operations including student registration, room allocation, fee management, and complaint tracking.

---

## 📌 Features

### Admin Portal
- 📊 Dashboard with real-time stats (students, rooms, fees, complaints)
- 👥 Student Management — Add and delete students
- 🛏️ Room Management — Add rooms, allocate students to rooms
- 💳 Fee Management — Add fees, mark payments as paid
- 📝 Complaint Management — View and update complaint status

### Student Portal
- 📊 Dashboard — View room, fee status, and complaints overview
- 🛏️ My Room — View assigned room details and hostel rules
- 💳 Fee Status — View fee records and payment history
- 📝 My Complaints — Submit complaints and track status in real time
- 📧 Welcome Email — Automatic email sent on registration

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | FastAPI (Python) |
| Database | MySQL |
| ORM | SQLAlchemy |
| Authentication | JWT (JSON Web Token) |
| Email | Python smtplib + Gmail SMTP |

---

## 📁 Project Structure

```
HostelHub/
├── backend/
│   ├── routers/
│   │   ├── auth.py         # Login & Register endpoints
│   │   ├── students.py     # Student CRUD
│   │   ├── rooms.py        # Room CRUD + Allocation
│   │   ├── fees.py         # Fee CRUD + Payment
│   │   └── complaints.py   # Complaint CRUD + Status
│   ├── models.py           # Database table models
│   ├── schemas.py          # Pydantic validation schemas
│   ├── database.py         # Database connection
│   ├── auth.py             # Password hashing + JWT
│   ├── email_service.py    # Email sending service
│   └── main.py             # FastAPI app entry point
│
├── frontend/
│   ├── admin/
│   │   ├── dashboard.html
│   │   ├── students.html
│   │   ├── rooms.html
│   │   ├── fees.html
│   │   └── complaints.html
│   ├── student/
│   │   ├── dashboard.html
│   │   ├── my-room.html
│   │   ├── fee-status.html
│   │   └── complaints.html
│   ├── css/
│   │   ├── style.css       # Login page
│   │   ├── admin.css       # Admin portal
│   │   └── student.css     # Student portal
│   ├── js/
│   │   └── login.js
│   ├── index.html          # Login page
│   └── register.html       # Student registration
│
├── .env                    # Environment variables (not committed)
├── .env.example            # Environment variables template
├── requirements.txt        # Python dependencies
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.8+
- MySQL 8.0+
- A Gmail account with App Password enabled

### Step 1 — Clone the repository
```bash
git clone https://github.com/yourusername/HostelHub.git
cd HostelHub
```

### Step 2 — Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Setup environment variables
Create a `.env` file in the root folder:
```
DB_PASSWORD=your_mysql_password
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

### Step 5 — Setup MySQL Database
```sql
CREATE DATABASE hosteldata;
```

### Step 6 — Run the backend
```bash
cd backend
python -m uvicorn main:app --reload
```

### Step 7 — Open the frontend
Open `frontend/index.html` in your browser.

---

## 🔐 Default Credentials

| Role | Username | Password |
|---|---|---|
| Admin | admin | admin123 |
| Student | Register via register.html | Your chosen password |

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /auth/login | Login |
| POST | /auth/register | Student registration |
| GET | /students/ | Get all students |
| POST | /students/ | Add new student |
| DELETE | /students/{id} | Delete student |
| GET | /rooms/ | Get all rooms |
| POST | /rooms/ | Add new room |
| POST | /rooms/{id}/allocate | Allocate room to student |
| GET | /fees/ | Get all fees |
| POST | /fees/ | Add new fee |
| PUT | /fees/{id} | Update fee / mark paid |
| GET | /complaints/ | Get all complaints |
| POST | /complaints/ | Submit complaint |
| PUT | /complaints/{id} | Update complaint status |

> Full API documentation available at: `http://127.0.0.1:8000/docs`

---

## 👩‍💻 Developed By

**Ayushi Rathore**
Full Stack Web Development Project 