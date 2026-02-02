# 🏨 Hotel Booking & Room Management API

A modern **Hotel Reservation Backend API** built with **FastAPI**, **Async SQLAlchemy**, and **PostgreSQL**.

This system manages:

✅ Users  
✅ Rooms  
✅ Bookings  
✅ Check-in / Check-out  
✅ Availability tracking  
✅ Date-range conflict detection  

Built with a clean **service-layer architecture** and fully **asynchronous database operations** for high performance.

---

## 🚀 Features

### 👤 Users
- Add new users
- Unique hotel ID generation
- Validate users before booking

### 🛏 Rooms
- Add rooms
- Fetch all rooms
- Filter available rooms
- Update availability status

### 📅 Bookings
- Book a room
- Prevent double bookings (date overlap detection)
- Duration-based stay calculation
- Automatic checkout date
- Check-in & Check-out tracking
- Timezone-aware timestamps

---

## 🛠 Tech Stack

- FastAPI
- SQLAlchemy (Async ORM)
- PostgreSQL
- Pydantic
- Uvicorn
- Python 3.10+

---

## 📂 Project Structure

project/
│
├── router/ # API routes
├── service/ # Business logic (CRUD classes)
├── model/ # SQLAlchemy models
├── schema/ # Pydantic schemas
├── database/ # DB connection & sessions
├── utils/ # Helpers (ID generators, etc.)
└── main.py # App entry point


---

## ⚙️ Installation

### 1. Clone repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create virtual environment

```bash
python -m venv venv
```

#### Activate:

##### Windows:

```bash
venv\Scripts\activate
```

##### Linux/Mac:

```bash
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

#### Create a .env file:

```bash
DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname
```

### 5. Run server

```bash
uvicorn main:app --reload
```

## 📖 API Docs

### Swagger:

```bash
http://127.0.0.1:8000/docs
```

### ReDoc:

```bash
http://127.0.0.1:8000/redoc
```

## Routes

### Users

```bash
POST /user/add_user
POST /user/get_all_users
```

### Rooms

```bash
POST /rooms/add_room
GET  /rooms/fetch_room
GET  /rooms/available_rooms
```

### Bookings

```bash
POST  /bookings/book_room
POST  /bookings/get_room
PATCH /bookings/update_booking
```

## Learning Goals

This project demonstrates:

Async backend development

SQLAlchemy 2.0 patterns

Dependency Injection

Service-layer architecture

Date range validation

Clean project structure

Production-ready API design

## 📜 License

MIT License