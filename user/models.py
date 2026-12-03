from django.contrib.auth.models import AbstractUser
from django.contrib.auth.base_user import BaseUserManager, AbstractBaseUser
from django.db import models
# Módelo de usuario a medida
# usamos email en lugar de username


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra):
        if not email:
            raise ValueError("Email is required")
        user = self.model(email=self.normalize_email(email), **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra):
        extra.setdefault("is_staff", True)
        extra.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra)

class User(AbstractUser):
    USERNAME_FIELD = 'email'
    username = None
    email = models.EmailField(unique=True)
    objects = UserManager()
    REQUIRED_FIELDS = []
    USER_TYPE = [
        ("TC", "Teacher"),
        ("ST", "Student"),
        ("AD", "Administration"),
    ]
    user_type = models.CharField(max_length=2, choices=USER_TYPE,default="ST")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Administration:
    pass

class Teacher:
    TURN = [
        ("M", "Morning"),
        ("E", "Evening"),
        ("B", "Both")
    ]

    turn = models.CharField(max_length=1, choices=TURN,default="B")

class Student:
    pass
