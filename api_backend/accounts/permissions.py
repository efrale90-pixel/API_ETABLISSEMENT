from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and hasattr(request.user, 'role') and request.user.role and request.user.role.roleName == 'ADMIN')

class IsEnseignant(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and hasattr(request.user, 'role') and request.user.role and request.user.role.roleName == 'ENSEIGNANT')

class IsApprenant(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and hasattr(request.user, 'role') and request.user.role and request.user.role.roleName == 'APPRENANT')

class IsCoordinateur(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and hasattr(request.user, 'role') and request.user.role and request.user.role.roleName == 'COORDINATEUR')