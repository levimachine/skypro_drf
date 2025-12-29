from rest_framework import serializers


class LessonCustomValidator:
    def __init__(self, field):
        self.field = field


    def __call__(self, value):
        if 'youtube.com' not in value['video_url_path']:
            raise serializers.ValidationError('Неверный или запрещенный ресурс! Данное поле может хранить только ссылки на youtube.com !')

