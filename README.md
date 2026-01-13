# Tours - Tourism Management System

A full-stack tourism management application built with Django REST Framework backend and React frontend.

## 🌟 Features

- Browse and search tour packages
- View detailed tour information
- Gallery and image management
- Admin panel for tour management
- Responsive web design
- RESTful API architecture

## 🚀 Tech Stack

### Backend
- Django 5.2.5
- Django REST Framework
- PostgreSQL
- CORS Headers
- Django Filters

### Frontend
- React 18
- Modern JavaScript (ES6+)
- Responsive CSS

## 📋 Prerequisites

- Python 3.8+
- Node.js 14+
- PostgreSQL
- Git

## 🛠️ Installation & Setup

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure database settings in `tourism_backend/settings.py`

5. Run migrations:
```bash
python manage.py migrate
```

6. Create superuser (optional):
```bash
python manage.py createsuperuser
```

7. Start the Django server:
```bash
python manage.py runserver 0.0.0.0:8001
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd tourm
```

2. Install dependencies:
```bash
npm install
```

3. Start the React development server:
```bash
npm start
```

The frontend will run on port 3008 and the backend API on port 8001.

## 🌐 API Endpoints

- `GET /api/tours/` - List all tours
- `GET /api/tours/{id}/` - Get tour details
- `POST /api/tours/` - Create new tour (admin)
- `PUT /api/tours/{id}/` - Update tour (admin)
- `DELETE /api/tours/{id}/` - Delete tour (admin)

## 🔧 Configuration

### Backend Configuration
- Database: PostgreSQL (configured in `settings.py`)
- CORS: Enabled for frontend communication
- Media files: Stored in `backend/media/`
- Static files: Collected in `backend/staticfiles/`

### Frontend Configuration
- Development server runs on port 3008
- API calls configured to backend at port 8001

## 🚀 Deployment

The application is configured for development. For production:

1. Set `DEBUG = False` in Django settings
2. Configure proper database settings
3. Set up static file serving
4. Use production WSGI server (gunicorn, uwsgi)
5. Configure web server (nginx, apache)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🐛 Issues

If you encounter any issues or have suggestions, please create an issue in the GitHub repository.

## 📧 Contact

For questions or support, please contact the development team.
