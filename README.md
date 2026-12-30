
# TaskFlow – Smart Task Management Application

## 1. Project Overview – What Was Built

TaskFlow is a web-based task management application developed to help users organise, manage and track their daily activities efficiently.

The application allows users to create personal accounts, log in securely and manage their tasks through a simple and user-friendly dashboard.

### Main Features

- User registration and login.
- Secure authentication.
- Create new tasks.
- Edit existing tasks.
- Delete tasks.
- Mark tasks as completed or pending.
- View total, completed and pending tasks.
- Track task completion percentage through dashboard statistics.
- Responsive and user-friendly interface.
- Dark and light mode options.

Each registered user can manage their own tasks independently.

## 2. Technology Stack and Hosting

The following technologies were used in developing TaskFlow:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Backend web framework |
| SQLite | Database during development |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive features |
| Git | Version control |
| GitHub | Source code repository |
| Render | Planned web hosting platform |

## 3. How to Run the Application Locally

Follow these steps to run TaskFlow on your computer.

### Requirements

- Python installed.
- Git installed (if cloning from GitHub).
- A code editor such as Visual Studio Code.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Enter the Project Folder

```bash
cd todo_project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

### Step 8: Open the Application

Open your browser and visit:

http://127.0.0.1:8000/

You can now register an account and start using TaskFlow.

## 4. Hosting and Deployment

TaskFlow is being prepared for deployment using Render.

The source code will be maintained on GitHub, and Render will be used to host the live web application.

The production hosting configuration, including database and static-file settings, will be completed during deployment.

**Live Application URL:** To be added after successful deployment.

**GitHub Repository:** To be added after repository creation.

## 5. Known Issues and Limitations

The following limitations are currently known:

- SQLite is used for local development. A production database will be configured during deployment.
- The application requires an internet connection when accessing the hosted version.
- The application has been tested locally, but production deployment testing is still pending.
- Password recovery and email verification are not currently implemented.

No outstanding Django system-check errors were identified during the latest local check.

## 6. Project Status

The main application features have been implemented and tested locally.

Registration, login, task management, dashboard statistics and theme switching are working as expected.

The next stage is GitHub repository setup and deployment.

---

**Project Name:** TaskFlow

**Project Type:** Web-Based Task Management Application

**Backend:** Python / Django

**Frontend:** HTML, CSS and JavaScript

**Developer:** Teamnaija001
