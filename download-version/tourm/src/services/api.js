import axios from 'axios';

// Base API configuration
const API_BASE_URL = 'http://localhost:8001/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // Add any auth tokens here if needed
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error);
    return Promise.reject(error);
  }
);

// API Service Class
class ApiService {
  // Categories
  async getCategories() {
    const response = await api.get('/categories/');
    return response.data;
  }

  async getCategory(slug) {
    const response = await api.get(`/categories/${slug}/`);
    return response.data;
  }

  // Destinations
  async getDestinations(params = {}) {
    const response = await api.get('/destinations/', { params });
    return response.data;
  }

  async getDestination(slug) {
    const response = await api.get(`/destinations/${slug}/`);
    return response.data;
  }

  async getFeaturedDestinations() {
    const response = await api.get('/destinations/featured/');
    return response.data;
  }

  // Tours
  async getTours(params = {}) {
    const response = await api.get('/tours/', { params });
    return response.data;
  }

  async getTour(slug) {
    const response = await api.get(`/tours/${slug}/`);
    return response.data;
  }

  async getFeaturedTours() {
    const response = await api.get('/tours/featured/');
    return response.data;
  }

  // Activities
  async getActivities(params = {}) {
    const response = await api.get('/activities/', { params });
    return response.data;
  }

  async getActivity(slug) {
    const response = await api.get(`/activities/${slug}/`);
    return response.data;
  }

  async getFeaturedActivities() {
    const response = await api.get('/activities/featured/');
    return response.data;
  }

  // Resorts
  async getResorts(params = {}) {
    const response = await api.get('/resorts/', { params });
    return response.data;
  }

  async getResort(slug) {
    const response = await api.get(`/resorts/${slug}/`);
    return response.data;
  }

  async getFeaturedResorts() {
    const response = await api.get('/resorts/featured/');
    return response.data;
  }

  // Tour Guides
  async getTourGuides(params = {}) {
    const response = await api.get('/tour-guides/', { params });
    return response.data;
  }

  async getTourGuide(slug) {
    const response = await api.get(`/tour-guides/${slug}/`);
    return response.data;
  }

  // Services
  async getServices(params = {}) {
    const response = await api.get('/services/', { params });
    return response.data;
  }

  async getService(slug) {
    const response = await api.get(`/services/${slug}/`);
    return response.data;
  }

  async getFeaturedServices() {
    const response = await api.get('/services/featured/');
    return response.data;
  }

  // Shop
  async getShopItems(params = {}) {
    const response = await api.get('/shop/', { params });
    return response.data;
  }

  async getShopItem(slug) {
    const response = await api.get(`/shop/${slug}/`);
    return response.data;
  }

  async getFeaturedShopItems() {
    const response = await api.get('/shop/featured/');
    return response.data;
  }

  // Blog
  async getBlogPosts(params = {}) {
    const response = await api.get('/blog/', { params });
    return response.data;
  }

  async getBlogPost(slug) {
    const response = await api.get(`/blog/${slug}/`);
    return response.data;
  }

  async getFeaturedBlogPosts() {
    const response = await api.get('/blog/featured/');
    return response.data;
  }

  // Gallery
  async getGalleryImages(params = {}) {
    const response = await api.get('/gallery/', { params });
    return response.data;
  }

  async getFeaturedGalleryImages() {
    const response = await api.get('/gallery/featured/');
    return response.data;
  }

  // Pricing
  async getPricingPlans(params = {}) {
    const response = await api.get('/pricing/', { params });
    return response.data;
  }

  // FAQs
  async getFAQs(params = {}) {
    const response = await api.get('/faq/', { params });
    return response.data;
  }

  // Contact
  async submitContact(contactData) {
    const response = await api.post('/contact/', contactData);
    return response.data;
  }

  // Reviews
  async getReviews(params = {}) {
    const response = await api.get('/reviews/', { params });
    return response.data;
  }

  async submitReview(reviewData) {
    const response = await api.post('/reviews/create/', reviewData);
    return response.data;
  }

  // Search
  async searchAll(query) {
    const response = await api.get('/search/', { params: { q: query } });
    return response.data;
  }

  // Dashboard Stats
  async getDashboardStats() {
    const response = await api.get('/stats/');
    return response.data;
  }
}

// Create and export a single instance
const apiService = new ApiService();
export default apiService;

// Also export the axios instance for custom requests
export { api };

// Helper functions for common operations
export const formatPrice = (price) => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(price);
};

export const formatRating = (rating) => {
  return parseFloat(rating).toFixed(1);
};

export const getImageUrl = (imagePath) => {
  if (!imagePath) return null;
  if (imagePath.startsWith('http')) return imagePath;
  return `http://localhost:8001${imagePath}`;
};

export const handleApiError = (error) => {
  if (error.response) {
    // Server responded with error status
    console.error('API Error:', error.response.data);
    return error.response.data.message || 'Server error occurred';
  } else if (error.request) {
    // Request was made but no response received
    console.error('Network Error:', error.request);
    return 'Network error - please check your connection';
  } else {
    // Something else happened
    console.error('Error:', error.message);
    return 'An unexpected error occurred';
  }
};
