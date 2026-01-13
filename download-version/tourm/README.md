# Tourism Management System 🏖️

A fully integrated Django REST API backend with React frontend for managing tourism-related data. This system provides a complete solution for tourism businesses to manage destinations, tours, activities, resorts, and more through an admin interface while displaying the data beautifully on a React-powered website.

## 🌟 Features

### Backend (Django)
- **Django REST Framework** API with PostgreSQL database
- **Comprehensive Admin Interface** for managing all tourism data
- **Model Coverage**: Destinations, Tours, Activities, Resorts, Tour Guides, Services, Shop Items, Blog, Gallery, Pricing, FAQs, Contact, Reviews
- **API Features**: Filtering, searching, pagination, CORS support
- **Sample Data**: Management command to populate database with demo content

### Frontend (React)
- **React Router** for navigation
- **Context API** for global state management
- **Axios** for API communication
- **Bootstrap** styling with responsive design
- **Live Data Integration** with backend APIs
- **Demo Dashboard** showing real-time integration

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- PostgreSQL
- npm or yarn

### Backend Setup

1. **Navigate to the Django project directory:**
   ```bash
   cd ../tourism_backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv tourism_env
   source tourism_env/bin/activate  # On Windows: tourism_env\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure PostgreSQL:**
   ```bash
   # Create database and user
   sudo -u postgres psql
   CREATE DATABASE tourism_db;
   CREATE USER tourism_user WITH PASSWORD 'tourism_password123';
   GRANT ALL PRIVILEGES ON DATABASE tourism_db TO tourism_user;
   \q
   ```

5. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```

7. **Load sample data:**
   ```bash
   python manage.py populate_sample_data
   ```

8. **Start Django server:**
   ```bash
   python manage.py runserver 8001
   ```

### Frontend Setup

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Start React development server:**
   ```bash
   npm start
   ```

## 🎯 Usage

### Accessing the Application

- **React Frontend**: http://localhost:3007
- **Demo Integration Page**: http://localhost:3007/demo
- **Django Admin**: http://localhost:8001/admin
- **API Documentation**: http://localhost:8001/api

### Managing Content

1. **Add Content**: Use the Django admin interface at http://localhost:8001/admin
2. **View Changes**: Visit the demo page at http://localhost:3007/demo to see live data
3. **Navigate Site**: Use the main navigation to explore different sections

### Key Pages

- `/demo` - Integration demonstration with live backend data
- `/destination` - Browse destinations with backend integration
- `/tour` - Tour listings (updated to use backend data)
- `/activities` - Activities catalog
- `/resort` - Resort listings
- `/admin` - Django admin interface (external link)

## 🔧 API Endpoints

### Core Endpoints
- `GET /api/destinations/` - List destinations with filtering and search
- `GET /api/tours/` - List tours
- `GET /api/activities/` - List activities
- `GET /api/resorts/` - List resorts
- `GET /api/tour-guides/` - List tour guides
- `GET /api/services/` - List services
- `GET /api/shop/` - Shop items
- `GET /api/blog/` - Blog posts
- `GET /api/gallery/` - Gallery items
- `GET /api/pricing/` - Pricing plans

### Filtering & Search
- **Search**: `?search=keyword`
- **Category**: `?category=beach-tourism`
- **Country**: `?country=Tanzania`
- **City**: `?city=Zanzibar`
- **Featured**: `?featured=true`
- **Difficulty**: `?difficulty=easy`
- **Price Range**: `?min_price=100&max_price=1000`
- **Ordering**: `?ordering=price` or `?ordering=-created_at`

### Example API Calls
```bash
# Get all destinations
curl http://localhost:8001/api/destinations/

# Search destinations
curl http://localhost:8001/api/destinations/?search=beach

# Filter by category
curl http://localhost:8001/api/destinations/?category=beach-tourism

# Featured items only
curl http://localhost:8001/api/destinations/?featured=true

# Combined filters
curl "http://localhost:8001/api/destinations/?country=Tanzania&difficulty=easy&featured=true"
```

## 🏗️ Architecture

### Backend Structure
```
tourism_backend/
├── tourism_backend/
│   ├── settings.py          # Django settings with PostgreSQL config
│   ├── urls.py              # Main URL routing
│   └── wsgi.py
├── tourism/
│   ├── models.py            # All tourism data models
│   ├── admin.py             # Admin interface configuration
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API viewsets
│   ├── urls.py              # Tourism app URLs
│   └── management/commands/
│       └── populate_sample_data.py  # Sample data command
└── manage.py
```

### Frontend Structure
```
src/
├── context/
│   └── TourismContext.jsx   # Global state management
├── services/
│   └── api.js               # API service layer
├── Components/
│   ├── Destination/
│   │   └── DestinationInner.jsx  # Updated to use backend
│   ├── Tour/
│   │   └── TourInner.jsx         # Updated to use backend
│   └── Demo/
│       └── DemoHomepage.jsx      # Integration demo page
└── Pages/
    └── RouterPage.jsx       # Main routing configuration
```

### Data Flow
1. **Content Creation**: Admin creates content via Django admin
2. **API Exposure**: Django REST Framework exposes data as JSON APIs
3. **Frontend Fetching**: React components fetch data using context/hooks
4. **Real-time Display**: Content appears immediately on frontend

## 🎨 Customization

### Adding New Content Types

1. **Backend**: Add new models in `tourism/models.py`
2. **Admin**: Register in `tourism/admin.py`
3. **API**: Create serializers and viewsets
4. **Frontend**: Add new context methods and components

### Styling
- Bootstrap 5 classes are used throughout
- Custom CSS can be added to component files
- Image handling includes fallbacks for missing images

### Configuration
- **Django Settings**: `tourism_backend/settings.py`
- **API Base URL**: `src/services/api.js`
- **Database**: PostgreSQL connection in settings

## 🔍 Testing the Integration

### Demo Page Features
The `/demo` route showcases:
- Live statistics from the database
- Real-time data fetching
- Interactive tabs for different content types
- Direct links to admin interface
- Error handling and loading states

### Verification Steps
1. Start both servers (Django on :8001, React on :3007)
2. Visit http://localhost:3007/demo
3. Add content via admin interface
4. Refresh demo page to see new content
5. Test filtering and search on destination/tour pages

## 🛠️ Development

### Available Scripts

**Frontend:**
```bash
npm start        # Start development server
npm run build    # Build for production
npm test         # Run tests
npm run eject    # Eject from Create React App (one-way operation)
```

**Backend:**
```bash
python manage.py runserver 8001     # Start Django server
python manage.py makemigrations     # Create migrations
python manage.py migrate            # Apply migrations
python manage.py populate_sample_data  # Load sample data
python manage.py createsuperuser    # Create admin user
```

### Database Management
- **Admin Interface**: Full CRUD operations for all models
- **API Access**: RESTful endpoints for programmatic access
- **Sample Data**: Use the management command to populate test data

## 📱 Frontend Integration Details

### Context Provider
The `TourismProvider` wraps the entire app and provides:
- Global state management for all tourism data
- Centralized API calling functions
- Loading and error state management
- Caching of fetched data

### API Service Layer
The `api.js` service provides:
- Centralized axios configuration
- Utility functions for formatting data
- Image URL handling
- Error handling

### Updated Components
- **DestinationInner**: Now fetches from backend with search/filter
- **TourInner**: Integrated with tours API
- **DemoHomepage**: Comprehensive integration showcase

## 🚀 Deployment

### Backend Deployment
1. Configure production database settings
2. Set up static file serving
3. Configure CORS for production domain
4. Set DEBUG=False in production

### Frontend Deployment
1. Update API base URL for production
2. Build the React app: `npm run build`
3. Serve the build folder with a static server

## 🆘 Troubleshooting

### Common Issues

**API Connection Issues:**
- Verify Django server is running on port 8001
- Check CORS configuration in Django settings
- Ensure API_BASE_URL in React matches Django server

**Database Issues:**
- Verify PostgreSQL is running
- Check database credentials in Django settings
- Run migrations if database schema is outdated

**Frontend Issues:**
- Clear browser cache
- Check browser console for JavaScript errors
- Verify all dependencies are installed

### Development Tips
- Use the demo page to quickly verify integration
- Check Django admin for data management
- Monitor browser network tab for API calls
- Use Django's built-in error logging

## 📝 License

This project combines a Django backend with a React frontend template for tourism management.

---

## 🎉 Success!

Your tourism template is now fully integrated with a Django backend! 

- ✅ Django REST API with PostgreSQL
- ✅ Complete admin interface
- ✅ React frontend integration
- ✅ Sample data populated
- ✅ Real-time data flow
- ✅ Responsive design
- ✅ Search and filtering
- ✅ Error handling

Visit http://localhost:3007/demo to see your integration in action!

### Code Splitting

This section has moved here: [https://facebook.github.io/create-react-app/docs/code-splitting](https://facebook.github.io/create-react-app/docs/code-splitting)

### Analyzing the Bundle Size

This section has moved here: [https://facebook.github.io/create-react-app/docs/analyzing-the-bundle-size](https://facebook.github.io/create-react-app/docs/analyzing-the-bundle-size)

### Making a Progressive Web App

This section has moved here: [https://facebook.github.io/create-react-app/docs/making-a-progressive-web-app](https://facebook.github.io/create-react-app/docs/making-a-progressive-web-app)

### Advanced Configuration

This section has moved here: [https://facebook.github.io/create-react-app/docs/advanced-configuration](https://facebook.github.io/create-react-app/docs/advanced-configuration)

### Deployment

This section has moved here: [https://facebook.github.io/create-react-app/docs/deployment](https://facebook.github.io/create-react-app/docs/deployment)

### `npm run build` fails to minify

This section has moved here: [https://facebook.github.io/create-react-app/docs/troubleshooting#npm-run-build-fails-to-minify](https://facebook.github.io/create-react-app/docs/troubleshooting#npm-run-build-fails-to-minify)
