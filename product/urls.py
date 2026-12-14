from django.urls import path
from . import views


urlpatterns = [
    path ('', views.product_list_view, name='product-list'),
    path ('<int:id>/', views.product_detail_view, name='product-detail'),
    path ('', views.category_list_view, name='category-list'),
    path ('<int:id>/', views.category_detail_view, name='category-detail'),
    path ('', views.review_list_view, name='review-list'),
    path ('<int:id>/', views.review_detail_view, name='review-detail'),

    path('categories/', views.CategoryListAPIView.as_view()),
    path('categories/<int:id>/', views.CategoryDetailAPIView.as_view()),
    path('products/', views.ProductListAPIView.as_view()),
    path('products/<int:id>/', views.ProductDetailAPIView.as_view()),
    path('reviews/', views.ReviewListAPIView.as_view()),
    path('reviews/<int:id>/', views.ReviewDetailAPIView.as_view()),
]