

# Helpdesk and Support Ticket Management Portal

A web-based application developed using Python and Django to manage IT support requests efficiently.

## Project Overview

The portal allows users to raise support tickets, administrators to assign and monitor tickets, and support staff to manage assigned requests.

## Features

- User registration and login
- Create and track support tickets
- Ticket categories and priority levels
- Administrator dashboard with ticket statistics
- Assign tickets to support staff
- Staff dashboard for assigned tickets
- Ticket status management
- Role-based access control

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Chart.js
- Visual Studio Code

## User Roles

- **Normal User:** Create tickets and view submitted requests.
- **Support Staff:** View assigned tickets and update their status.
- **Administrator:** View all tickets, assign staff and monitor ticket progress.

## Installation and Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Create a `.env` file in the project root and add:

   `SECRET_KEY=your-secret-key`

5. Run database migrations:

   `python manage.py migrate`

6. Start the development server:

   `python manage.py runserver`

7. Open `http://127.0.0.1:8000/` in your browser.

## Author

Developed as part of the MCA6214 Capstone Project.
