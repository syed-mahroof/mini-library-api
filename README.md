# 📚 Mini Library Management API (Django REST Framework)

**Tech Used:** Django • Django REST Framework • SimpleJWT • SQLite  

---

## ⚙️ Setup Instructions

```bash
# 1️⃣ Clone or download project
cd mini_library_api

# 2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate   # For Windows
# OR
source venv/bin/activate   # For Mac/Linux

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Apply migrations
python manage.py migrate

# 5️⃣ Create admin user
python manage.py createsuperuser

# 6️⃣ Run the server
python manage.py runserver
🔑 Authentication APIs
Endpoint	Method	Description
/api/register/	POST	Register a new user
/api/login/	POST	Login and get JWT tokens
/api/token/refresh/	POST	Refresh expired access token

Authorization Header:

makefile
Copy code
Authorization: Bearer <your_access_token>
📗 Book & Borrow APIs
Endpoint	Method	Description
/api/books/	GET	View all books (authenticated users)
/api/books/	POST	Add a book (admin only)
/api/borrow/<book_id>/	POST	Borrow a book
/api/return/<book_id>/	POST	Return a borrowed book
/api/my-borrows/	GET	View borrow history

🧪 Testing Steps (Postman / Thunder Client)
Register → /api/register/

Login → /api/login/ → copy access token

Use Token → Add to Authorization header as:

php-template
Copy code
Bearer <access_token>
Add Book (admin only)

Borrow / Return Book

Check My Borrows

🧠 Admin Panel
Visit:

arduino
Copy code
http://127.0.0.1:8000/admin/
Login using your superuser credentials to manage users and books.

👨‍💻 Author

Name: Syed Mahroof
Project: Mini Library Management API
Tech: Django + Django REST Framework + JWT + SQLite
Purpose: Backend Task – Library Management API