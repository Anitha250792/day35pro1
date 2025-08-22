from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrReadUpdateCreate(BasePermission):
    def has_permission(self, request, view):
        if request.method == "DELETE":
            return request.user and request.user.is_staff
        return True
