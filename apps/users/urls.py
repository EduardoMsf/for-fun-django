from django.urls import path
from rest_framework.routers import SimpleRouter
from .views import RegisterView, LoginView, ProfileView, UserViewSet

auth_urlpatterns = [
    path('register', RegisterView.as_view(), name='auth-register'),
    path('login', LoginView.as_view(), name='auth-login'),
    path('profile', ProfileView.as_view(), name='auth-profile'),
]

router = SimpleRouter(trailing_slash=False)
router.register('', UserViewSet, basename='user')
user_urlpatterns = router.urls
