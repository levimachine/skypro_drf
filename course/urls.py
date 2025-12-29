from django.urls import path
from rest_framework.routers import DefaultRouter

from course.apps import CourseConfig
from course.views import CourseViewSet, SubscriptionCreateAPIView, SubscriptionDestroyAPIView

app_name = CourseConfig.name

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='courses')

urlpatterns = [
    path('courses/<int:pk>/subscribe/', SubscriptionCreateAPIView.as_view(), name='subscribe'),
    path('courses/unsubscribe/<int:pk>/',SubscriptionDestroyAPIView.as_view(), name='unsubscribe' )

] + router.urls