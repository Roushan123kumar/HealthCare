from rest_framework.routers import SimpleRouter

from .views import PatientViewSet

router = SimpleRouter()
router.register("patients", PatientViewSet, basename="patients")
urlpatterns = router.urls
