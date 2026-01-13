import React, { createContext, useContext, useReducer, useCallback } from 'react';
import apiService, { handleApiError } from '../services/api';

// Initial state
const initialState = {
  categories: [],
  destinations: [],
  tours: [],
  activities: [],
  resorts: [],
  tourGuides: [],
  services: [],
  shopItems: [],
  blogPosts: [],
  galleryImages: [],
  pricingPlans: [],
  faqs: [],
  featuredContent: {
    destinations: [],
    tours: [],
    activities: [],
    resorts: [],
    services: [],
    shopItems: [],
    blogPosts: [],
    galleryImages: [],
  },
  loading: {
    categories: false,
    destinations: false,
    tours: false,
    activities: false,
    resorts: false,
    tourGuides: false,
    services: false,
    shopItems: false,
    blogPosts: false,
    galleryImages: false,
    pricingPlans: false,
    faqs: false,
  },
  errors: {},
  searchResults: null,
  dashboardStats: null,
};

// Action types
const actionTypes = {
  SET_LOADING: 'SET_LOADING',
  SET_ERROR: 'SET_ERROR',
  SET_CATEGORIES: 'SET_CATEGORIES',
  SET_DESTINATIONS: 'SET_DESTINATIONS',
  SET_TOURS: 'SET_TOURS',
  SET_ACTIVITIES: 'SET_ACTIVITIES',
  SET_RESORTS: 'SET_RESORTS',
  SET_TOUR_GUIDES: 'SET_TOUR_GUIDES',
  SET_SERVICES: 'SET_SERVICES',
  SET_SHOP_ITEMS: 'SET_SHOP_ITEMS',
  SET_BLOG_POSTS: 'SET_BLOG_POSTS',
  SET_GALLERY_IMAGES: 'SET_GALLERY_IMAGES',
  SET_PRICING_PLANS: 'SET_PRICING_PLANS',
  SET_FAQS: 'SET_FAQS',
  SET_FEATURED_CONTENT: 'SET_FEATURED_CONTENT',
  SET_SEARCH_RESULTS: 'SET_SEARCH_RESULTS',
  SET_DASHBOARD_STATS: 'SET_DASHBOARD_STATS',
  CLEAR_ERROR: 'CLEAR_ERROR',
};

// Reducer
const tourismReducer = (state, action) => {
  switch (action.type) {
    case actionTypes.SET_LOADING:
      return {
        ...state,
        loading: {
          ...state.loading,
          [action.payload.key]: action.payload.value,
        },
      };

    case actionTypes.SET_ERROR:
      return {
        ...state,
        errors: {
          ...state.errors,
          [action.payload.key]: action.payload.value,
        },
        loading: {
          ...state.loading,
          [action.payload.key]: false,
        },
      };

    case actionTypes.CLEAR_ERROR:
      const newErrors = { ...state.errors };
      delete newErrors[action.payload];
      return {
        ...state,
        errors: newErrors,
      };

    case actionTypes.SET_CATEGORIES:
      return {
        ...state,
        categories: action.payload,
        loading: { ...state.loading, categories: false },
      };

    case actionTypes.SET_DESTINATIONS:
      return {
        ...state,
        destinations: action.payload,
        loading: { ...state.loading, destinations: false },
      };

    case actionTypes.SET_TOURS:
      return {
        ...state,
        tours: action.payload,
        loading: { ...state.loading, tours: false },
      };

    case actionTypes.SET_ACTIVITIES:
      return {
        ...state,
        activities: action.payload,
        loading: { ...state.loading, activities: false },
      };

    case actionTypes.SET_RESORTS:
      return {
        ...state,
        resorts: action.payload,
        loading: { ...state.loading, resorts: false },
      };

    case actionTypes.SET_TOUR_GUIDES:
      return {
        ...state,
        tourGuides: action.payload,
        loading: { ...state.loading, tourGuides: false },
      };

    case actionTypes.SET_SERVICES:
      return {
        ...state,
        services: action.payload,
        loading: { ...state.loading, services: false },
      };

    case actionTypes.SET_SHOP_ITEMS:
      return {
        ...state,
        shopItems: action.payload,
        loading: { ...state.loading, shopItems: false },
      };

    case actionTypes.SET_BLOG_POSTS:
      return {
        ...state,
        blogPosts: action.payload,
        loading: { ...state.loading, blogPosts: false },
      };

    case actionTypes.SET_GALLERY_IMAGES:
      return {
        ...state,
        galleryImages: action.payload,
        loading: { ...state.loading, galleryImages: false },
      };

    case actionTypes.SET_PRICING_PLANS:
      return {
        ...state,
        pricingPlans: action.payload,
        loading: { ...state.loading, pricingPlans: false },
      };

    case actionTypes.SET_FAQS:
      return {
        ...state,
        faqs: action.payload,
        loading: { ...state.loading, faqs: false },
      };

    case actionTypes.SET_FEATURED_CONTENT:
      return {
        ...state,
        featuredContent: {
          ...state.featuredContent,
          [action.payload.key]: action.payload.value,
        },
      };

    case actionTypes.SET_SEARCH_RESULTS:
      return {
        ...state,
        searchResults: action.payload,
      };

    case actionTypes.SET_DASHBOARD_STATS:
      return {
        ...state,
        dashboardStats: action.payload,
      };

    default:
      return state;
  }
};

// Create contexts
const TourismContext = createContext();
const TourismDispatchContext = createContext();

// Provider component
export const TourismProvider = ({ children }) => {
  const [state, dispatch] = useReducer(tourismReducer, initialState);

  // Helper function to handle API calls
  const handleApiCall = useCallback(async (apiCall, actionType, key) => {
    dispatch({ type: actionTypes.SET_LOADING, payload: { key, value: true } });
    dispatch({ type: actionTypes.CLEAR_ERROR, payload: key });

    try {
      const data = await apiCall();
      dispatch({ type: actionType, payload: data });
      return data;
    } catch (error) {
      const errorMessage = handleApiError(error);
      dispatch({ 
        type: actionTypes.SET_ERROR, 
        payload: { key, value: errorMessage } 
      });
      throw error;
    }
  }, []);

  // Action creators
  const actions = {
    // Categories
    fetchCategories: useCallback(() => {
      return handleApiCall(
        () => apiService.getCategories(),
        actionTypes.SET_CATEGORIES,
        'categories'
      );
    }, [handleApiCall]),

    // Destinations
    fetchDestinations: useCallback((params) => {
      return handleApiCall(
        () => apiService.getDestinations(params),
        actionTypes.SET_DESTINATIONS,
        'destinations'
      );
    }, [handleApiCall]),

    fetchFeaturedDestinations: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedDestinations(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'destinations', value: data },
        }),
        'destinations'
      );
    }, [handleApiCall]),

    // Tours
    fetchTours: useCallback((params) => {
      return handleApiCall(
        () => apiService.getTours(params),
        actionTypes.SET_TOURS,
        'tours'
      );
    }, [handleApiCall]),

    fetchFeaturedTours: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedTours(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'tours', value: data },
        }),
        'tours'
      );
    }, [handleApiCall]),

    // Activities
    fetchActivities: useCallback((params) => {
      return handleApiCall(
        () => apiService.getActivities(params),
        actionTypes.SET_ACTIVITIES,
        'activities'
      );
    }, [handleApiCall]),

    fetchFeaturedActivities: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedActivities(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'activities', value: data },
        }),
        'activities'
      );
    }, [handleApiCall]),

    // Resorts
    fetchResorts: useCallback((params) => {
      return handleApiCall(
        () => apiService.getResorts(params),
        actionTypes.SET_RESORTS,
        'resorts'
      );
    }, [handleApiCall]),

    fetchFeaturedResorts: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedResorts(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'resorts', value: data },
        }),
        'resorts'
      );
    }, [handleApiCall]),

    // Tour Guides
    fetchTourGuides: useCallback((params) => {
      return handleApiCall(
        () => apiService.getTourGuides(params),
        actionTypes.SET_TOUR_GUIDES,
        'tourGuides'
      );
    }, [handleApiCall]),

    // Services
    fetchServices: useCallback((params) => {
      return handleApiCall(
        () => apiService.getServices(params),
        actionTypes.SET_SERVICES,
        'services'
      );
    }, [handleApiCall]),

    fetchFeaturedServices: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedServices(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'services', value: data },
        }),
        'services'
      );
    }, [handleApiCall]),

    // Shop
    fetchShopItems: useCallback((params) => {
      return handleApiCall(
        () => apiService.getShopItems(params),
        actionTypes.SET_SHOP_ITEMS,
        'shopItems'
      );
    }, [handleApiCall]),

    fetchFeaturedShopItems: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedShopItems(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'shopItems', value: data },
        }),
        'shopItems'
      );
    }, [handleApiCall]),

    // Blog
    fetchBlogPosts: useCallback((params) => {
      return handleApiCall(
        () => apiService.getBlogPosts(params),
        actionTypes.SET_BLOG_POSTS,
        'blogPosts'
      );
    }, [handleApiCall]),

    fetchFeaturedBlogPosts: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedBlogPosts(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'blogPosts', value: data },
        }),
        'blogPosts'
      );
    }, [handleApiCall]),

    // Gallery
    fetchGalleryImages: useCallback((params) => {
      return handleApiCall(
        () => apiService.getGalleryImages(params),
        actionTypes.SET_GALLERY_IMAGES,
        'galleryImages'
      );
    }, [handleApiCall]),

    fetchFeaturedGalleryImages: useCallback(() => {
      return handleApiCall(
        () => apiService.getFeaturedGalleryImages(),
        (data) => ({
          type: actionTypes.SET_FEATURED_CONTENT,
          payload: { key: 'galleryImages', value: data },
        }),
        'galleryImages'
      );
    }, [handleApiCall]),

    // Pricing
    fetchPricingPlans: useCallback((params) => {
      return handleApiCall(
        () => apiService.getPricingPlans(params),
        actionTypes.SET_PRICING_PLANS,
        'pricingPlans'
      );
    }, [handleApiCall]),

    // FAQs
    fetchFAQs: useCallback((params) => {
      return handleApiCall(
        () => apiService.getFAQs(params),
        actionTypes.SET_FAQS,
        'faqs'
      );
    }, [handleApiCall]),

    // Search
    searchAll: useCallback(async (query) => {
      try {
        const results = await apiService.searchAll(query);
        dispatch({ type: actionTypes.SET_SEARCH_RESULTS, payload: results });
        return results;
      } catch (error) {
        console.error('Search error:', error);
        throw error;
      }
    }, []),

    // Dashboard Stats
    fetchDashboardStats: useCallback(async () => {
      try {
        const stats = await apiService.getDashboardStats();
        dispatch({ type: actionTypes.SET_DASHBOARD_STATS, payload: stats });
        return stats;
      } catch (error) {
        console.error('Dashboard stats error:', error);
        throw error;
      }
    }, []),

    // Contact
    submitContact: useCallback(async (contactData) => {
      try {
        return await apiService.submitContact(contactData);
      } catch (error) {
        console.error('Contact submission error:', error);
        throw error;
      }
    }, []),

    // Reviews
    submitReview: useCallback(async (reviewData) => {
      try {
        return await apiService.submitReview(reviewData);
      } catch (error) {
        console.error('Review submission error:', error);
        throw error;
      }
    }, []),

    // Clear specific error
    clearError: useCallback((key) => {
      dispatch({ type: actionTypes.CLEAR_ERROR, payload: key });
    }, []),
  };

  return (
    <TourismContext.Provider value={state}>
      <TourismDispatchContext.Provider value={actions}>
        {children}
      </TourismDispatchContext.Provider>
    </TourismContext.Provider>
  );
};

// Custom hooks
export const useTourism = () => {
  const context = useContext(TourismContext);
  if (!context) {
    throw new Error('useTourism must be used within a TourismProvider');
  }
  return context;
};

export const useTourismActions = () => {
  const context = useContext(TourismDispatchContext);
  if (!context) {
    throw new Error('useTourismActions must be used within a TourismProvider');
  }
  return context;
};

// Combined hook for convenience
export const useTourismData = () => {
  const state = useTourism();
  const actions = useTourismActions();
  return { ...state, ...actions };
};

export default TourismContext;
