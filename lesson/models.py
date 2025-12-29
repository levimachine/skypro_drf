from django.db import models

from course.models import Course, NULLABLE
from skypro_drf import settings
from users.models import User


# Create your models here.
class Lesson(models.Model):
    title = models.CharField(max_length=200, verbose_name='название')
    description = models.TextField(verbose_name='описание')
    preview = models.ImageField(upload_to='lesson/', verbose_name='превью', **NULLABLE)
    video_url_path = models.URLField(max_length=300, verbose_name='ссылка на видео', **NULLABLE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, to_field='id', verbose_name='курс')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, default=1,  on_delete=models.CASCADE, to_field='id',
                              verbose_name='создатель')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'урок'
        verbose_name_plural = 'уроки'
        ordering = ['id']
