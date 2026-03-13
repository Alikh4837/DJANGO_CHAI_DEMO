from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_django, name='all_django'),
    path('<int:chai_id>/', views.detail, name='detail'),
    path('chai_stores/', views.stores, name='chai_stores'),
] 