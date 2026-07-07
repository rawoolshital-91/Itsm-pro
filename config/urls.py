from django.contrib import admin
from django.urls import include, path

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # ----------------------------------
    # Django Admin
    # ----------------------------------
    path(
        "admin/",
        admin.site.urls,
    ),
    # ----------------------------------
    # HTML Applications
    # ----------------------------------
    path(
        "",
        include("assets.urls"),
    ),
    path(
        "accounts/",
        include("accounts.urls"),
    ),
    path(
        "incidents/",
        include("incidents.urls"),
    ),
    path(
        "changes/",
        include("changes.urls"),
    ),
    path(
        "dashboard/",
        include("dashboard.urls"),
    ),
    # ----------------------------------
    # JWT Authentication
    # ----------------------------------
    path(
        "api/token/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),
    path(
        "api/token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),
    # ----------------------------------
    # OpenAPI Schema
    # ----------------------------------
    path(
        "api/schema/",
        SpectacularAPIView.as_view(),
        name="schema",
    ),
    # ----------------------------------
    # Swagger UI
    # ----------------------------------
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(
            url_name="schema",
        ),
        name="swagger-ui",
    ),
]
