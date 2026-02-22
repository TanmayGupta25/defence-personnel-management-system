from django import views
from django.urls import path
from .views import add_personnel, list_personnel, edit_personnel, delete_personnel,personnel_detail, update_status

urlpatterns = [
    path('', list_personnel, name='list_personnel'),
    path('add/', add_personnel, name='add_personnel'),
    path('edit/<int:id>/', edit_personnel, name='edit_personnel'),
    path('delete/<int:id>/', delete_personnel, name='delete_personnel'),
    path('<int:personnel_id>/', personnel_detail, name='personnel_detail'),
    path('update-status/<int:personnel_id>/', update_status, name='update_status'),
]

