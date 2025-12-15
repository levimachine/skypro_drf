from rest_framework.permissions import BasePermission


class IsModeratorOrOwner(BasePermission):
    moderator_perms = ['course.view_course', 'course.change_course', 'lesson.view_lesson', 'lesson.change_lesson']

    def has_permission(self, request, view):
        if request.user.has_perms(self.moderator_perms):
            return request.method not in ['POST', 'DELETE']
        return True

    def has_object_permission(self, request, view, obj):
        if request.user.has_perms(self.moderator_perms):
            return request.method != 'DELETE'
        return obj.owner == request.user
