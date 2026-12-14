from rest_framework.routers import SimpleRouter

from .views import DoctorViewSet

router = SimpleRouter()
router.register("doctors", DoctorViewSet, basename="doctors")
urlpatterns = router.urls
