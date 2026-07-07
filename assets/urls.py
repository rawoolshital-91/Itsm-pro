from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views
from .api_views import DeviceViewSet

app_name = "assets"

router = DefaultRouter()

router.register(
    "devices",
    DeviceViewSet,
    basename="device",
)

urlpatterns = [
    # ------------------------------------
    # HTML Pages
    # ------------------------------------
    path(
        "",
        views.device_list,
        name="device_list",
    ),
    path(
        "add/",
        views.device_create,
        name="device_create",
    ),
    path(
        "<int:pk>/edit/",
        views.device_update,
        name="device_update",
    ),
    path(
        "<int:pk>/delete/",
        views.device_delete,
        name="device_delete",
    ),
    # ------------------------------------
    # Production API
    # ------------------------------------
    path(
        "v2/",
        include(router.urls),
    ),
]
