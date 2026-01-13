# Missing URL patterns to add to tourism/urls.py

# Core tourism endpoints that frontend expects
path('categories/', views.CategoryListView.as_view(), name='categories'),
path('categories/<slug:slug>/', views.CategoryDetailView.as_view(), name='category-detail'),
path('destinations/', views.DestinationListView.as_view(), name='destinations'),
path('destinations/featured/', views.FeaturedDestinationsView.as_view(), name='featured-destinations'),
path('destinations/<slug:slug>/', views.DestinationDetailView.as_view(), name='destination-detail'),
path('tours/', views.TourListView.as_view(), name='tours'),
path('tours/featured/', views.FeaturedToursView.as_view(), name='featured-tours'),
path('tours/<slug:slug>/', views.TourDetailView.as_view(), name='tour-detail'),
path('hero-slides/', views.HeroSlideView.as_view(), name='hero-slides'),
path('about-section/', views.AboutSectionView.as_view(), name='about-section'),
path('gallery/', views.GalleryListView.as_view(), name='gallery'),
path('gallery/featured/', views.FeaturedGalleryView.as_view(), name='featured-gallery'),
path('social-media/posts/featured/', views.FeaturedSocialMediaPostsView.as_view(), name='featured-social-media-posts'),
path('accommodation-locations/', views.AccommodationLocationListView.as_view(), name='accommodation-locations'),
