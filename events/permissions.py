from rest_framework import permissions

class IsOrganizerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return getattr(obj, 'organizer', None) == request.user

class IsInvitedOrPublic(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.is_public:
            return True
        if request.user.is_authenticated:
            return (request.user == obj.organizer) or (request.user in obj.invited.all())
        return False

    def has_permission(self, request, view):
        return True
