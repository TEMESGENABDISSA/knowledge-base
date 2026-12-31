from rest_framework.routers import DefaultRouter

from .views import (
    DocumentViewSet,
    CategoryViewSet,
    TagViewSet,
)


router = DefaultRouter()

router.register("documents", DocumentViewSet, basename="document")
router.register("categories", CategoryViewSet, basename="category")
router.register("tags", TagViewSet, basename="tag")

urlpatterns = router.urls
