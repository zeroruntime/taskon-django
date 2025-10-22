from django.urls import path
from rest_framework.routers import DefaultRouter
from tasks import views

# from .views import TaskViewSet
# router = DefaultRouter()
# router.register(r'tasks', TaskViewSet, basename='task')

# urlpatterns = router.urls
urlpatterns = [
    path('tasks/', views.task_list ),
    path('tasks/<int:id>', views.task_detail),
    path('tasks/<int:id>/toggle/', views.mark_complete, name='toggle-task'),

]
