📘 IT Service Request Management System

A web-based IT Service Request Management System designed to streamline IT issue reporting, tracking, and resolution within an organization.
This system simplifies IT support workflows by allowing users to raise requests and IT teams to track, manage, and close tickets efficiently.

🚀 Features
🔹 User Features

Submit IT service requests/tickets

Track ticket status (Pending, In-Progress, Resolved, Closed)

Update or view request details

Simple, clean, and user-friendly interface

🔹 Admin/IT Team Features

View all incoming service requests

Change status (Pending → In-Progress → Resolved → Closed)

Assign priority levels

Manage user requests

Dashboard for monitoring total requests

🔹 System Features

Secure authentication

Database-driven ticket management

Clean UI with organized form layout

Scalable folder structure

🛠️ Tech Stack
Technology	Purpose
Python	Backend logic
Django	Web framework
HTML, CSS, Bootstrap	Frontend UI
SQLite / MySQL	Database
Git & GitHub	Version control

📂 Project Structure

it_service_request_management_system/
│── it_service_request_management_system/     # Main Django project
│── service_app/                              # App for ticket management
│   ├── models.py                             # Database models
│   ├── views.py                              # Request handling logic
│   ├── urls.py                               # App routes
│   ├── templates/                            # HTML templates
│── static/                                   # CSS, JS, images
│── db.sqlite3                                # Database file
│── manage.py



⚙️ Installation & Setup
1️⃣ Clone the repository:
git clone https://github.com/armanali786-ai/IT-Service-Management-System.git

2️⃣ Navigate into the project folder:
cd IT-Service-Management-System

3️⃣ Install required packages:
pip install -r requirements.txt

4️⃣ Run migrations:
python manage.py migrate

5️⃣ Start the server:
python manage.py runserver


Now open your browser:
👉 http://127.0.0.1:8000/

📝 How It Works

User submits a service request

Request gets saved in the database

Admin/IT team views and updates its status

User monitors request progress until closure

📄 License

This project is open-source and available under the MIT License.

👤 Author

Arman Ali
Python Developer | Django | MySQL | IT Support Solutions
GitHub: https://github.com/armanali786-ai
