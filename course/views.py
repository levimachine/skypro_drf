from rest_framework import viewsets

from course.models import Course
from course.serializer import CourseSerializer
from lesson.permissions import IsModeratorOrOwner


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsModeratorOrOwner]
