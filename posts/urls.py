from django.urls import path
from . import views

urlpatterns = [
    # Homepage
    path('', views.homepage, name='homepage'),
    
    # Posts
    path('posts/', views.allposts, name='allposts'),
    path('post/<slug:slug>/', views.post, name='post'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    
    # Category
    path('category/<slug:slug>/', views.postlist, name='postlist'),
    
    # Tags
    path('tags/', views.tags_list, name='tags_list'),
    
    # About & Search
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
]