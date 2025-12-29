
from rest_framework.test import APITestCase

from course.models import Course
from lesson.models import Lesson
from rest_framework import status

from users.models import User


class LessonTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(
            email='user@mail.ru',
            is_staff=False,
            is_active=True,
            is_superuser=False,
        )
        self.user.set_password('123')
        self.user.save()
        self.course = Course.objects.create(
            title='test',
            description='test',
            owner=self.user
        )
        self.lesson = Lesson.objects.create(
            title='test',
            description='test',
            owner=self.user,
            course=self.course,
        )

    def test_get_list(self):
        """ Тест на вывод списка уроков """
        response = self.client.get(
            path='/lessons/'
        )

        self.assertEqual(
            status.HTTP_200_OK,
            response.status_code
        )

    def test_post_lesson(self):
        """ Тест на создание урока """
        data = {
            'title': 'test_1',
            'description': 'test_1',
            'video_url_path': 'https://www.youtube.com/watch?v=ADYq1ce3DfY',
            'owner': self.user.pk,
            'course': self.course.pk
        }
        response = self.client.post(
            path='/lesson/create/',
            data=data
        )
        self.assertEqual(
            status.HTTP_201_CREATED,
            response.status_code
        )

    def test_get_lesson(self):
        """ Тест для получения урока по pk """
        response = self.client.get(
            path='/lesson/2/'
        )
        self.assertEqual(
            status.HTTP_200_OK,
            response.status_code
        )
    def test_patch_lesson(self):
        """ Тест для изменения урока """

        data = {
            'title': 'updated',
            'description': 'updated',
            'video_url_path': 'https://www.youtube.com/watch?v=ADYq1ce3DfY',
        }
        response = self.client.patch(
            path='/lesson/4/update/',
            data=data
        )
        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_destroy_lesson(self):
        """Test для удаления урока """

        response = self.client.delete(
            path='/lesson/1/delete/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )
