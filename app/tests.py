from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('index/', views.index, name='index'),
    path('logout/', views.logout, name='logout'),
    path('signup/', views.signup, name='signup'),
    path('movie/<str:pk>/', views.movie, name='movie'),
    path('my_list/', views.my_list, name='my_list'),
    path('search/', views.search, name='search'),
    path('genre/<str:pk>/', views.genre, name='genre'),
    path('add_to_list/', views.add_to_list, name='add_to_list'),
]