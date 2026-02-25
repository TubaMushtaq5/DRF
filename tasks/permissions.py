from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    """
    Object-level permission to only allow owners of a task to edit/delete it.
    """

    def has_object_permission(self, request, view, obj):
        print("Checking permissions for user:", request.user, "on object:", obj.user)
        # obj is the Task instance
        return obj.user == request.user