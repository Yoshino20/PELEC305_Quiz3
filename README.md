# Task Management System

Simple quiz project using Django REST Framework for the backend API and React for the frontend.

## Backend

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

API endpoint:

```text
GET/POST http://127.0.0.1:8000/api/tasks/
```

POST body:

```json
{
  "title": "Example task",
  "is_completed": false
}
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

For local development, requests to `/api` are proxied to Django at `http://127.0.0.1:8000`.

Set `VITE_API_URL` in Vercel to your PythonAnywhere backend API URL, for example:

```text
https://yourusername.pythonanywhere.com/api/tasks/
```

## PythonAnywhere backend deployment

1. Upload or clone this project to PythonAnywhere.
2. Create a virtualenv and install the backend dependencies. Use a Python
   version supported by your installed Django version:

```bash
pip install -r requirements.txt
```

3. In the PythonAnywhere WSGI file, paste the contents of
   `pythonanywhere_wsgi.py`, then replace:

```text
yourusername
your-vercel-app.vercel.app
```

You can also set the same values manually:

```python
import os
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_ALLOWED_HOSTS"] = "yourusername.pythonanywhere.com"
os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = "https://yourusername.pythonanywhere.com"
os.environ["CORS_ALLOWED_ORIGINS"] = "https://pelec-305-quiz3-six.vercel.app"
```

4. In the PythonAnywhere Web tab, set:

```text
Source code: /home/yourusername/PELEC305_Quiz3-main
Working directory: /home/yourusername/PELEC305_Quiz3-main
WSGI configuration file: paste the edited pythonanywhere_wsgi.py contents
Static files URL: /static/
Static files directory: /home/yourusername/PELEC305_Quiz3-main/staticfiles
```

5. Run migrations and collect static files:

```bash
python manage.py migrate
python manage.py collectstatic
```

6. Reload the web app from the PythonAnywhere Web tab.

## Vercel frontend deployment

Use these settings in Vercel:

```text
Root Directory: frontend
Build Command: npm run build
Output Directory: dist
Environment Variable: VITE_API_URL=https://yourusername.pythonanywhere.com/api/tasks/
```

After both deploys are live, update `CORS_ALLOWED_ORIGINS` in the
PythonAnywhere WSGI file to:

```text
https://pelec-305-quiz3-six.vercel.app
```

Then reload the PythonAnywhere web app.
