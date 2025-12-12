from django.db import models

from lesson.models import Lesson
from users.models import User
from course.models import NULLABLE, Course


class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, to_field='id', verbose_name='пользователь')
    paid_date = models.DateTimeField(auto_now_add=True, verbose_name='дата оплаты')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, to_field='id', verbose_name='курс', **NULLABLE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, to_field='id', verbose_name='урок', **NULLABLE)
    payment_amount = models.PositiveIntegerField(verbose_name='сумма оплаты')
    payment_method = models.CharField(choices=[('cash', 'наличные'), ('card', 'карта')], verbose_name='способ оплаты')

    def __str__(self):
        return f'Оплата пользователя {self.user} за {self.course if self.course else self.lesson}'

    class Meta:
        verbose_name = 'платеж'
        verbose_name_plural = 'платежи'
        ordering = ('paid_date',)
