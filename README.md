# Daily Task Tracker

A Django web app for planning and tracking daily tasks. I'm building it step by step while learning Django views, starting with function-based views and moving to class-based and generic views.

## Features

- View all tasks, newest first
- See the details of a single task
- Create a new task
- Edit an existing task
- Manage tasks from the Django admin panel (search, filter by completion)

## Tech Stack

- Python 3
- Django
- SQLite (Django's default database)
- HTML templates

## Project Structure

```
DailyTracker/
├── DailyTracker/        # project settings and root urls.py
├── tasks/               # the main app
│   ├── models.py        # Task model
│   ├── forms.py         # TaskForm (ModelForm)
│   ├── views.py         # FBVs and CBVs
│   ├── urls.py          # app routes
│   ├── admin.py         # admin configuration
│   └── templates/tasks/ # HTML templates
└── manage.py
```

## Getting Started

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd DailyTracker
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```
3. Install Django
   ```bash
   pip install django
   ```
4. Set up the database
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Create an admin user
   ```bash
   python manage.py createsuperuser
   ```
6. Run the server
   ```bash
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/

## URLs

| URL | View | Purpose |
|---|---|---|
| `/` | `home` | Home page |
| `/tasks/` | `TaskListView` | List all tasks |
| `/tasks/new/` | `task_create` | Create a task |
| `/tasks/<id>/` | `TaskDetailView` | Task details |
| `/tasks/<id>/edit/` | `TaskUpdateView` | Edit a task |
| `/admin/` | Django admin | Manage data |

## What I'm Learning From This Project

- **Function-based views:** `render`, `redirect`, `get_object_or_404`, and the GET/POST form pattern
- **Class-based views:** `View`, `get()` and `post()` methods, `as_view()`, and helper methods
- **OOP in Django:** inheritance, method overriding, and class variables

## Planned

- [ ] Delete task view
- [ ] Mark task as complete
- [ ] Refactor to generic class-based views (`ListView`, `CreateView`, and so on)
- [ ] User login so each person sees only their own tasks
- [ ] REST API with Django REST Framework

## Author

SHRAVAN| First-year student
