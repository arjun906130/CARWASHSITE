Car Washing Management System - Run Guide
========================================

Follow these steps to set up and run the Car Washing management project locally.

1. Prerequisites
----------------
- Python 3.12 or later installed.
- Basic knowledge of Django.

2. Setup Virtual Environment
----------------------------
The project already includes a `.venv` directory. To activate it:

Windows (PowerShell):
    .\.venv\Scripts\Activate.ps1

Windows (CMD):
    .\.venv\Scripts\activate

3. Install Dependencies
-----------------------
Install the required Python packages:

    pip install django


4. Database Migrations
-----------------------
Prepare the database by running migrations:

    python manage.py makemigrations
    python manage.py migrate

5. Create Admin (Superuser)
---------------------------
To access the Django admin panel (`/admin/`), create a superuser:

    python manage.py createsuperuser

Follow the prompts to set a username, email, and password.

6. Run the Project
------------------
Start the development server:

    python manage.py runserver

Once started, open your browser and go to:
    http://127.0.0.1:8000/

7. App Features & Access
------------------------
- Homepage: /
- Login: /lg/
- User Registration: /r/
- Admin Panel: /sap/ (Requires login with an account having 'rights' set to 'A')
- Django Admin: /admin/

8. Creating an Admin Account
----------------------------
To access the custom admin panel (`/sap/`), you need a user with `rights` set to `'A'`. You can create one via the Django shell:

    python manage.py shell

Then run:
    from myapp.models import userreg
    userreg.objects.create(fname="Admin", uname="admin", pword="admin123", rights="A", phone=1234567890)
    exit()

Now you can login at `/lg/` with username `admin` and password `admin123`.

Troubleshooting
---------------
If you get an error like "No Python at 'C:\Users\...\python.exe'", it's because the virtual environment was created on a different machine. To fix it:

1. Delete the existing `.venv` folder.
2. Run `python -m venv .venv` to create a new one.
3. Run `.\.venv\Scripts\python.exe -m pip install django pyttsx3` to reinstall dependencies.
