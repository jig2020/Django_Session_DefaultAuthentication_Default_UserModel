from django.urls import path
from . import views
app_name='posts'

urlpatterns = [
    path('posts/', views.post_list, name='list'),
    path('new-posts/', views.posts_new, name='new-posts'),
    path('<slug:slug>', views.post_page, name='page'),
    path('', views.homepage, name='home'), 
    path('about/',views.about, name='about'), 
]
