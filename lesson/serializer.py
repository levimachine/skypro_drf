from rest_framework import serializers
from lesson.models import Lesson
from lesson.validators import LessonCustomValidator


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'
        validators = [LessonCustomValidator(field='video_url_path')]
