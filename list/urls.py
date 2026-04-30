from django.urls import path
from . import views

urlpatterns = [
    path('', views.List_view, name='list'),
    path('add', views.add_task, name='add'),
    path('edit/<int:id>/', views.update, name='edit'),
    path('delete/<int:id>/', views.delete, name='delete')
]