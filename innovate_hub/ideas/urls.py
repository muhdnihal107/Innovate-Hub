from django.urls import path
from . import views
urlpatterns = [
    path('categories/', views.CategoryListCreateView.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', views.CategoryDetailView.as_view(), name='category-detail'),
    path('tags/', views.TagListCreateView.as_view(), name='tag-list-create'),
    path('tags/<int:pk>/', views.TagDetailView.as_view(), name='tag-detail'),
    path('ideas/', views.IdeaListCreateView.as_view(), name='idea-list-create'),
    path('ideas/<int:pk>/', views.IdeaDetailView.as_view(), name='idea-detail'),

]