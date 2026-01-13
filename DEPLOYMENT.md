# 🚀 Deployment Guide - Tourism Management System

This guide provides comprehensive instructions for deploying the Tourism Management System in different environments.

## 📋 Prerequisites

- Python 3.8+
- Node.js 14+
- PostgreSQL 12+
- Git

## 🎯 Quick Start (Recommended)

### Option 1: Automated Deployment Script

```bash
# Clone the repository
git clone git@github.com:Korofi/tours.git
cd tours

# Run the deployment script
./deploy.sh
```

The script will automatically:
- Set up virtual environment
- Install all dependencies
- Create and migrate database
- Load initial data
- Start both frontend and backend servers

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Database Setup:**
```bash
# Create PostgreSQL database
createdb tourism_db

# Run migrations
python manage.py migrate

# Load initial data (includes sample tours, users, etc.)
python manage.py loaddata fixtures/initial_data.json

# Create superuser (optional)
python manage.py createsuperuser
```

5. **Start Django server:**
```bash
python manage.py runserver 0.0.0.0:8001
```

#### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd tourm
```

2. **Install dependencies:**
```bash
npm install
```

3. **Start React server:**
```bash
npm start
```

## 📁 Database Backup & Restore

### Included Database Files

- `backend/database_backup.json` - Complete database dump
- `backend/fixtures/initial_data.json` - Initial data fixtures
- `backend/fixtures/tourism_data.json` - Tourism-specific data

### To Restore Database

```bash
# Load complete database
python manage.py loaddata database_backup.json

# Or load specific fixtures
python manage.py loaddata fixtures/initial_data.json
python manage.py loaddata fixtures/tourism_data.json
```

### To Create New Backup

```bash
# Full database backup
python manage.py dumpdata --indent 4 > new_backup.json

# Specific app backup
python manage.py dumpdata tourism --indent 4 > tourism_backup.json
```

## 🌐 Production Deployment

### Environment Variables

Create a `.env` file in the backend directory:

```env
DEBUG=False
SECRET_KEY=your-secret-key-here
DATABASE_NAME=tourism_db
DATABASE_USER=your-db-user
DATABASE_PASSWORD=your-db-password
DATABASE_HOST=localhost
DATABASE_PORT=5432
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
```

### Database Configuration for Production

Update `backend/tourism_backend/settings.py` for production:

```python
import os
from decouple import config

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DATABASE_NAME'),
        'USER': config('DATABASE_USER'),
        'PASSWORD': config('DATABASE_PASSWORD'),
        'HOST': config('DATABASE_HOST'),
        'PORT': config('DATABASE_PORT'),
    }
}
```

### Web Server Configuration (Nginx + Gunicorn)

1. **Install Gunicorn:**
```bash
pip install gunicorn
```

2. **Start with Gunicorn:**
```bash
gunicorn tourism_backend.wsgi:application --bind 0.0.0.0:8001
```

3. **Nginx Configuration:**
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:3008;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api/ {
        proxy_pass http://localhost:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /admin/ {
        proxy_pass http://localhost:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /path/to/tours/backend/staticfiles/;
    }

    location /media/ {
        alias /path/to/tours/backend/media/;
    }
}
```

## ☁️ Cloud Deployment Options

### Heroku

1. **Create Procfile:**
```
web: gunicorn tourism_backend.wsgi
release: python manage.py migrate && python manage.py loaddata fixtures/initial_data.json
```

2. **Deploy:**
```bash
heroku create your-app-name
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
```

### DigitalOcean/AWS/GCP

1. Set up a virtual machine
2. Install prerequisites (Python, Node.js, PostgreSQL)
3. Clone repository and run deployment script
4. Configure web server (Nginx/Apache)
5. Set up SSL certificate

## 🔧 Configuration

### Default Settings

- **Backend Port:** 8001
- **Frontend Port:** 3008
- **Database:** PostgreSQL
- **API Base URL:** http://localhost:8001/api/
- **Admin Panel:** http://localhost:8001/admin/

### API Endpoints

- `GET /api/tours/` - List all tours
- `GET /api/tours/{id}/` - Get tour details
- `POST /api/tours/` - Create tour (admin)
- `PUT /api/tours/{id}/` - Update tour (admin)
- `DELETE /api/tours/{id}/` - Delete tour (admin)
- `GET /api/destinations/` - List destinations
- `GET /api/categories/` - List tour categories

## 📊 Database Schema

The database includes the following main models:
- **Tours** - Tour packages and details
- **Destinations** - Travel destinations
- **Categories** - Tour categories
- **Accommodations** - Accommodation options
- **Testimonials** - Customer reviews
- **Gallery** - Image galleries
- **Blog Posts** - Travel blog content

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error:**
   - Check PostgreSQL is running
   - Verify database credentials
   - Ensure database exists

2. **Module Import Error:**
   - Activate virtual environment
   - Install requirements: `pip install -r requirements.txt`

3. **Frontend Build Errors:**
   - Clear npm cache: `npm cache clean --force`
   - Delete node_modules and reinstall: `rm -rf node_modules && npm install`

4. **CORS Errors:**
   - Check CORS_ALLOWED_ORIGINS in Django settings
   - Ensure frontend URL is included

### Support

For issues or questions:
1. Check the logs in `backend.log` and `frontend.log`
2. Review Django admin panel for data issues
3. Create an issue in the GitHub repository

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.
