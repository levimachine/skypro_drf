from django.core.management import BaseCommand

from users.models import User


class Command(BaseCommand):

    def handle(self, *args, **options):
        for i in range(1, 3):
            user = User.objects.create(
                email=f'test_user{i}@mail.ru',
                is_staff=False,
                is_active=True,
                is_superuser=False,
                phone=f'898{i}000121{i}',
                city='Москва'

            )
            user.set_password('123')
            user.save()
