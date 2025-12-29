from rest_framework.generics import DestroyAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, CreateAPIView
from rest_framework.permissions import AllowAny

from course.paginators import MyPaginator
from lesson.models import Lesson
from lesson.serializer import LessonSerializer
from lesson.permissions import IsModeratorOrOwner


class LessonCreateAPIView(CreateAPIView):
    serializer_class = LessonSerializer
    permission_classes = [AllowAny]



class LessonRetrieveAPIView(RetrieveAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    permission_classes = [AllowAny]


class LessonListAPIView(ListAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    permission_classes = [IsModeratorOrOwner]
    pagination_class = MyPaginator




class LessonUpdateAPIView(UpdateAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    permission_classes = [AllowAny]


class LessonDestroyAPIView(DestroyAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    permission_classes = [AllowAny]
