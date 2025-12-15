from django.core.management import BaseCommand

from users.models import User


class Command(BaseCommand):

    def handle(self, *args, **options):
        user = User.objects.create(
            email=f'test_user3@mail.ru',
            is_staff=False,
            is_active=True,
            is_superuser=False,
            phone=f'89830001213',
            city='Москва'

        )
        user.set_password('123')
        user.save()
