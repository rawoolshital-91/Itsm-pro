from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrReadOnly(BasePermission):
    """
    Read access for authenticated users.
    Write access only for staff users.
    """

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return request.user and request.user.is_authenticated

        return request.user and request.user.is_authenticated and request.user.is_staff
