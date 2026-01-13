# Tourism Backend API

A Django REST API backend for a tourism website with comprehensive admin interface for managing all tourism-related content.

## Features

- **Complete Tourism Models**: Destinations, Tours, Activities, Resorts, Tour Guides, Services, Shop Items, Blog, Gallery, Pricing, FAQs
- **Django Admin Interface**: Full admin portal for managing all content
- **REST API**: Comprehensive API endpoints for React frontend
- **PostgreSQL Database**: Production-ready database
- **Media File Management**: Support for images and file uploads
- **CORS Configuration**: Ready for React frontend integration

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- PostgreSQL
- Virtual environment

### 2. Database Setup
```bash
# Install PostgreSQL (Ubuntu/Debian)
sudo apt update
sudo apt install postgresql postgresql-contrib

# Start PostgreSQL service
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Create database and user
sudo -u postgres psql -c "CREATE DATABASE tourism_db;"
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'postgres';"
```

### 3. Backend Setup
```bash
# Navigate to backend directory
cd /home/said-ahmed/Desktop/tours/backend

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser for admin
python manage.py createsuperuser

# Populate sample data
python manage.py populate_sample_data

# Start development server
python manage.py runserver 8001
```

## API Endpoints

### Main Categories
- **Categories**: `/api/categories/`
- **Destinations**: `/api/destinations/`
- **Tours**: `/api/tours/`
- **Activities**: `/api/activities/`
- **Resorts**: `/api/resorts/`
- **Tour Guides**: `/api/tour-guides/`
- **Services**: `/api/services/`
- **Shop**: `/api/shop/`
- **Blog**: `/api/blog/`
- **Gallery**: `/api/gallery/`
- **Pricing**: `/api/pricing/`
- **FAQs**: `/api/faq/`

### Featured Content
- `/api/destinations/featured/`
- `/api/tours/featured/`
- `/api/activities/featured/`
- `/api/resorts/featured/`
- `/api/services/featured/`
- `/api/shop/featured/`
- `/api/blog/featured/`
- `/api/gallery/featured/`

### Utility Endpoints
- **Dashboard Stats**: `/api/stats/`
- **Global Search**: `/api/search/?q=query`
- **Contact Form**: `/api/contact/` (POST)
- **Reviews**: `/api/reviews/` (GET), `/api/reviews/create/` (POST)

## Admin Interface

Access the admin interface at: `http://localhost:8001/admin/`

**Default Admin Credentials:**
- Username: admin
- Email: admin@tourism.com
- Password: (set during superuser creation)

### Admin Features
- Manage all tourism categories
- Add/edit destinations with image galleries
- Create and manage tour packages
- Handle activities and resorts
- Manage tour guides and services
- Shop inventory management
- Blog content management
- Gallery and pricing management
- FAQ management
- Contact form submissions
- Review moderation

## Models Overview

### Core Models
1. **Category**: Organize all content types
2. **Destination**: Tourist destinations with details
3. **Tour**: Tour packages with itineraries
4. **Activity**: Activities available at destinations
5. **Resort**: Accommodation options
6. **TourGuide**: Professional tour guides
7. **Service**: Additional tourism services
8. **ShopItem**: Merchandise and souvenirs

### Content Models
9. **Blog**: Tourism blog posts
10. **Gallery**: Image galleries
11. **Pricing**: Pricing plans and packages
12. **FAQ**: Frequently asked questions
13. **Contact**: Contact form submissions
14. **Review**: User reviews and ratings

## React Frontend Integration

The API is configured with CORS to work with a React frontend running on:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

Update the CORS settings in `settings.py` if your React app runs on different ports.

## Sample API Usage

```javascript
// Fetch destinations
fetch('http://localhost:8001/api/destinations/')
  .then(response => response.json())
  .then(data => console.log(data));

// Fetch featured tours
fetch('http://localhost:8001/api/tours/featured/')
  .then(response => response.json())
  .then(data => console.log(data));

// Search across all content
fetch('http://localhost:8001/api/search/?q=safari')
  .then(response => response.json())
  .then(data => console.log(data));
```

## File Structure
```
backend/
├── tourism_backend/          # Django project settings
├── tourism/                  # Main tourism app
│   ├── models.py            # Database models
│   ├── admin.py             # Admin interface configuration
│   ├── serializers.py       # API serializers
│   ├── views.py             # API views
│   ├── urls.py              # URL patterns
│   └── management/
│       └── commands/
│           └── populate_sample_data.py
├── media/                   # Uploaded files
├── venv/                    # Virtual environment
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Next Steps

1. **Add Images**: Upload images through the admin interface for better visual content
2. **Customize Categories**: Add/modify categories to match your specific tourism focus
3. **Configure Email**: Set up email backend for contact form notifications
4. **Production Settings**: Configure production settings for deployment
5. **Custom Fields**: Add any additional fields specific to your requirements
6. **Authentication**: Add user authentication if needed for bookings
7. **Payment Integration**: Add payment processing for bookings and shop
8. **Booking System**: Extend models to include booking functionality

## Support

The backend is fully configured and ready to serve your React frontend. All tourism categories from your template are supported and manageable through the admin interface.
