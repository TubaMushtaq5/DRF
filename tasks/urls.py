from django.urls import path
from .views import TaskListCreateView, TaskMixinView, TaskRetrieveUpdateDestroyView, TaskViewSet,TaskListAPIView, login_view, logout_view, me_view, task_list
from rest_framework.routers import DefaultRouter
from django.shortcuts import render

def login_page(request):
    return render(request, "login.html")


urlpatterns = [
    path('login-page/', login_page, name='login-page'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('me/', me_view, name='me'),
    path('task-funcbase/', task_list),
    path('tasks-classbase/', TaskListAPIView.as_view(), name='task-list'),
    path('tasks-generic/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks-destroy/<int:pk>/', TaskRetrieveUpdateDestroyView.as_view(), name='task-retrieve-update-destroy'),
    path('tasks-mixin/', TaskMixinView.as_view(), name='task-mixin'),
]

#View set urls
router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')
urlpatterns += router.urls