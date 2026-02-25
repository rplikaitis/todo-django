from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('tasks', views.TaskListView.as_view(), name='tasks'),
    path('tasks/<int:task_id>', views.task, name='task'),
    path('search/', views.search, name='search'),
    path('profile/', views.ProfileUpdateView.as_view(), name='profile'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('tasks/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/edit/', views.TaskUpdateView.as_view(), name='task_edit'),
    path('tasks/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),
]
