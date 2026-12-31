from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument("username", nargs="?")

    def handle(self, username, **kwargs):
        g, _ = Group.objects.get_or_create(name="Quản trị")
        if username:
            g.user_set.add(User.objects.get(username=username))
