from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet,register_user, login_user

router = DefaultRouter()
router.register(r'students', StudentViewSet)

urlpatterns = [
    path('register/', register_user, name='register'),
    path('login/', login_user, name='login'),
    path('', include(router.urls)),
]
