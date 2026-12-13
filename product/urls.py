from django.urls import path
from . import views

urlpatterns = [
    path ('', views.product_list_view, name='product-list'),
    path ('<int:id>/', views.product_detail_view, name='product-detail'),
    path ('', views.category_list_view, name='category-list'),
    path ('<int:id>/', views.category_detail_view, name='category-detail'),
    path ('', views.review_list_view, name='review-list'),
    path ('<int:id>/', views.review_detail_view, name='review-detail'),
]