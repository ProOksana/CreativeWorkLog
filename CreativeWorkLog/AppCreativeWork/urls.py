from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name="home"),
    path('user_info/', views.userInfo, name="user_info"),
    path('tech/', views.tech, name="tech"),
    path('employee/<str:pk_test>/', views.employee, name="employee"),
    path('create_log/<str:pk>/', views.createLog, name="create_log"),
    path('update_log/<str:pk_em>/<str:pk>/', views.updateLog, name="update_log"),
    path('delete_log/<str:pk_em>/<str:pk>/', views.deleteLog, name="delete_log"),
    path('create_tech/', views.createTech, name="create_tech"),
    path('update_tech/<str:pk>/', views.updateTech, name="update_tech"),
    path('delete_tech/<str:pk>/', views.deleteTech, name="delete_tech"),
]