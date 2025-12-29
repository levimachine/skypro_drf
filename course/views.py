from django.core.mail import send_mass_mail, send_mail
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.generics import CreateAPIView, DestroyAPIView
from rest_framework import serializers
from course.models import Course, Subscription
from course.paginators import MyPaginator
from course.serializer import CourseSerializer, SubscriptionSerializer
from lesson.permissions import IsModeratorOrOwner
from skypro_drf import settings


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsModeratorOrOwner]
    pagination_class = MyPaginator

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['user'] = self.request.user
        return context

    def perform_update(self, serializer):
        course = serializer.instance
        subscribers = Subscription.objects.filter(course=course)
        emails = [sub.user.email for sub in subscribers]

        serializer.save()

        if emails:
            send_mail(subject='Обновление курса',
            message= f'Курс {course.title} обновился!',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=emails,
            fail_silently=False
            )




class SubscriptionCreateAPIView(CreateAPIView):
    serializer_class = SubscriptionSerializer

    def perform_create(self, serializer):
        course_id = self.kwargs.get('pk')
        course = get_object_or_404(Course, id=course_id)
        user = self.request.user

        if Subscription.objects.filter(user=user, course=course).exists():
            raise serializers.ValidationError('Подписка уже оформлена!')

        serializer.save(user=user, course=course)


class SubscriptionDestroyAPIView(DestroyAPIView):
    serializer_class = SubscriptionSerializer
    queryset = Subscription.objects.all()

