# WarrantyWise – Product Warranty & Service Tracker

A Django-based web application for managing product warranties, tracking warranty expiration dates, and maintaining service history. WarrantyWise combines Django's server-rendered templates with Django REST Framework APIs to provide both a web interface and API-based access to application data.

## 🚀 Project Overview

WarrantyWise helps users organize their registered products, monitor warranty periods, and maintain records of product servicing.

The application includes a dashboard for warranty tracking, asset management functionality, service record management, and REST API endpoints.

This project was developed to demonstrate practical backend development using Python, Django, Django ORM, and Django REST Framework.

## ✨ Key Features

### 1. Product & Asset Management
- Add new products and maintain product information.
- View all registered assets.
- Update existing product details.
- View individual product information.
- Delete product records.

### 2. Warranty Tracking
- Automatically determine warranty status based on warranty expiration dates.
- Identify active warranties.
- Identify warranties expiring soon.
- Identify expired warranties.
- Display warranty information through the dashboard.

### 3. Service Record Management
- Maintain service records for registered products.
- Associate multiple service records with a single asset.
- View service history for individual products.
- Store service-related information.

### 4. Form Validation
- Validate product information before saving.
- Prevent warranty end dates from being earlier than purchase dates.
- Validate purchase price to prevent negative values.

### 5. Dashboard
- View registered asset information.
- Monitor warranty status.
- Track recently registered assets.
- Get an overview of warranty-related information.

### 6. REST API Integration
- Built REST APIs using Django REST Framework.
- Implemented serializers and ModelViewSets.
- Added API endpoints for asset and service-record management.
- Implemented a custom endpoint to retrieve assets with warranties expiring soon.

### 7. Django Templates
- Server-rendered frontend using Django Templates.
- Reusable base template through template inheritance.
- Dedicated pages for dashboard and asset management.
- Integrated Django forms with backend views.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| Django REST Framework | REST API development |
| Django ORM | Database operations |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling |
| Git & GitHub | Version control |
| Postman | API testing |

## 📂 Project Structure

```text
WarrantyWise/
│
├── manage.py
├── requirements.txt
│
├── warrantywise/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tracker/
│   ├── migrations/
│   ├── templates/
│   │   └── tracker/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── asset_list.html
│   │       ├── asset_form.html
│   │       ├── asset_detail.html
│   │       └── asset_confirm_delete.html
│   │
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── admin.py
│
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run WarrantyWise locally.

### Prerequisites

Make sure you have installed:

- Python 3.10 or above
- pip
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/Atharvkachare/WarrantyWise.git
```

### Step 2: Navigate to the project directory

```bash
cd WarrantyWise
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

**Git Bash:**

```bash
source venv/Scripts/activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create a superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to configure your administrator account.

### Step 8: Start the development server

```bash
python manage.py runserver
```

Open the application in your browser:

**http://127.0.0.1:8000/**

Django Admin:

**http://127.0.0.1:8000/admin/**

## 🔗 API Documentation

WarrantyWise provides REST API endpoints using Django REST Framework.

Base URL:

```text
http://127.0.0.1:8000/api/
```

### Asset API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/assets/` | Retrieve all assets |
| POST | `/api/assets/` | Create a new asset |
| GET | `/api/assets/{id}/` | Retrieve a specific asset |
| PUT | `/api/assets/{id}/` | Update an asset |
| PATCH | `/api/assets/{id}/` | Partially update an asset |
| DELETE | `/api/assets/{id}/` | Delete an asset |
| GET | `/api/assets/expiring-soon/` | Retrieve assets with warranties expiring soon |

### Service Record API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/service-records/` | Retrieve service records |
| POST | `/api/service-records/` | Create a service record |
| GET | `/api/service-records/{id}/` | Retrieve a specific service record |
| PUT | `/api/service-records/{id}/` | Update a service record |
| PATCH | `/api/service-records/{id}/` | Partially update a service record |
| DELETE | `/api/service-records/{id}/` | Delete a service record |

*Replace the base URL if you run the application on a different host or port.*

## 🧪 API Testing

API endpoints can be tested using Postman.

Suggested testing workflow:

1. Start the Django development server.
2. Open Postman.
3. Send GET requests to retrieve assets and service records.
4. Send POST requests to create records.
5. Test PUT and PATCH requests for updates.
6. Test DELETE requests.
7. Test the custom `expiring-soon` endpoint.

## 🧠 Backend Concepts Demonstrated

This project demonstrates practical implementation of:

- Django MVT architecture.
- Django models and ORM.
- One-to-many database relationships.
- Django forms and custom validation.
- Function-based views.
- URL routing.
- Django template inheritance.
- Django REST Framework serializers.
- ModelViewSets and API routing.
- Custom REST API actions.
- CRUD operations.
- Database migrations.
- Git version control and repository synchronization.

## 🖼️ Screenshots

Add your actual project screenshots in a folder named `screenshots` inside the repository.

Once uploaded, update the image paths below to match your actual filenames.

### Dashboard

![WarrantyWise Dashboard](screenshots/dashboard.png)

### Asset Management

![Asset Management](screenshots/asset-management.png)

### Asset Details

![Asset Details](screenshots/asset-details.png)

### API Testing

![Postman API Testing](screenshots/api-testing.png)

## 🔮 Future Improvements

- User registration and authentication.
- User-specific asset management.
- Email notifications for upcoming warranty expiration.
- Advanced search and filtering.
- Pagination for large datasets.
- Improved API permissions and access control.
- Automated test coverage.
- Deployment to a production hosting platform.

## 👨‍💻 Developer

**Atharva Kachare**

Python | Django | Django REST Framework | Backend Development

- GitHub: [Atharvkachare](https://github.com/Atharvkachare)
- LinkedIn: [Atharv Kachare](https://linkedin.com/in/atharv-kachare-106325224/)
- Portfolio: [View Portfolio](https://akportfolio-peach.vercel.app/)

---

If you find this project useful or have suggestions for improvement, feel free to connect.

**Built with Python and Django as part of my practical backend development journey.**
