from rest_framework import serializers

from course.models import Course
from lesson.models import Lesson
from lesson.serializer import LessonSerializer


class CourseSerializer(serializers.ModelSerializer):
    course_lessons_count = serializers.SerializerMethodField(read_only=True)
    course_lessons_list = LessonSerializer(source='lesson_set', many=True, read_only=True)

    def get_course_lessons_count(self, course):
        return Lesson.objects.filter(course=course).count()

    class Meta:
        model = Course
        fields = ('id', 'title', 'preview', 'description', 'course_lessons_count', 'course_lessons_list')
