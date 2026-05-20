from rest_framework.routers import SimpleRouter
from .views import CountryViewSet

router = SimpleRouter(trailing_slash=False)
router.register('', CountryViewSet, basename='country')
urlpatterns = router.urls
