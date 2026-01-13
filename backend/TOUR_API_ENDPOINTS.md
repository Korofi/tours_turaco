# Tour API Endpoints Documentation

This document outlines the available API endpoints for the Tour page (home-tour) functionality.

## Base URL
All tour endpoints are prefixed with: `http://localhost:8001/api/tour/`

## Available Endpoints

### Combined Page Data
- **GET** `/api/tour/page-data/` 
  - Returns all tour page data in a single request (recommended for initial page load)
  - Includes: hero slides, about section, featured destinations, categories, gallery, guides, services, testimonials, popular tours, and statistics

### Hero Slides
- **GET** `/api/tour/hero-slides/` - List all hero slides
- **GET** `/api/tour/hero/` - Get active hero slides only
- **GET** `/api/tour/hero-slides/{id}/` - Get specific hero slide

### Tour Destinations
- **GET** `/api/tour/destinations/` - List all tour destinations
- **GET** `/api/tour/destinations/featured/` - Get featured destinations
- **GET** `/api/tour/destinations/popular/` - Get popular destinations (by tour count)
- **GET** `/api/tour/destinations/{id}/` - Get specific destination

Query parameters for destinations:
- `country` - Filter by country
- `city` - Filter by city
- `featured` - Filter by featured status
- `search` - Search in name, description, city, country
- `ordering` - Order by: name, starting_price, tour_count, created_at, order

### Tour Categories
- **GET** `/api/tour/categories/` - List all tour categories
- **GET** `/api/tour/categories/with-tours/` - Get categories that have active tours
- **GET** `/api/tour/categories/{id}/` - Get specific category

### About Section
- **GET** `/api/tour/about/` - Get tour about section content (singleton)

### Tour Gallery
- **GET** `/api/tour/gallery/` - List all gallery images
- **GET** `/api/tour/gallery/featured/` - Get featured gallery images
- **GET** `/api/tour/gallery/by-destination/?destination_id={id}` - Get gallery by destination
- **GET** `/api/tour/gallery/{id}/` - Get specific gallery item

### Tour Guides
- **GET** `/api/tour/guides/` - List all tour guide profiles
- **GET** `/api/tour/guides/featured/` - Get featured tour guides
- **GET** `/api/tour/guides/by-experience/` - Get guides ordered by experience
- **GET** `/api/tour/guides/{id}/` - Get specific guide profile

### Tour Services
- **GET** `/api/tour/services/` - List all tour services
- **GET** `/api/tour/services/by-price/?min_price={min}&max_price={max}` - Filter by price range
- **GET** `/api/tour/services/{id}/` - Get specific service

### Tour Testimonials
- **GET** `/api/tour/testimonials/` - List all testimonials
- **GET** `/api/tour/testimonials/featured/` - Get featured testimonials
- **GET** `/api/tour/testimonials/high-rated/` - Get testimonials with 4+ stars
- **GET** `/api/tour/testimonials/recent/` - Get recent testimonials (last 30 days)
- **GET** `/api/tour/testimonials/{id}/` - Get specific testimonial

### Tour Search
- **GET** `/api/tour/search/` - Advanced tour search with filters

Query parameters for search:
- `search` - Text search in name, description, destinations
- `tour_type` - Filter by tour type
- `difficulty_level` - Filter by difficulty
- `featured` - Filter featured tours
- `min_price` / `max_price` - Price range
- `min_days` / `max_days` - Duration range
- `group_size` - Minimum group size
- `destination` - Filter by destination ID
- `ordering` - Order by: name, price, duration_days, rating, created_at

## Response Format

All endpoints return JSON responses. List endpoints include pagination:

```json
{
  "count": 10,
  "next": "http://localhost:8001/api/tour/destinations/?page=2",
  "previous": null,
  "results": [...]
}
```

Single endpoints return the object directly.

## Error Responses

- `400 Bad Request` - Invalid parameters
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Notes

1. All image fields include both relative path and absolute URL (with `_url` suffix)
2. All endpoints support CORS for frontend integration
3. The `/page-data/` endpoint is optimized for initial page load to reduce API calls
4. All list endpoints support filtering, searching, and ordering where applicable
5. Featured items are typically limited to reasonable numbers for UI display

## Example Usage

```javascript
// Get all tour page data in one request
const response = await fetch('http://localhost:8001/api/tour/page-data/');
const tourData = await response.json();

// Search for tours
const searchResponse = await fetch('http://localhost:8001/api/tour/search/?search=safari&min_price=1000');
const searchResults = await searchResponse.json();

// Get featured destinations
const destResponse = await fetch('http://localhost:8001/api/tour/destinations/featured/');
const featuredDestinations = await destResponse.json();
```
