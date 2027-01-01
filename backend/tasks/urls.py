from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import TaskViewSet, UserRegistrationView, SubtaskViewSet

router = DefaultRouter()
router.register("tasks", TaskViewSet, basename="task")
router.register("subtasks", SubtaskViewSet, basename="subtask")

urlpatterns = [
    path("auth/register/", UserRegistrationView.as_view(), name="register"),
]

urlpatterns += router.urls