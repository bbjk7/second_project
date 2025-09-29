from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

# Create your models here.
class User(AbstractUser):
    # 自定义的用户模型类
    mobile = models.CharField(max_length=11, unique=True,verbose_name="手机号")

    class Meta:
        db_table = "tb_users"
        verbose_name = "用户"
        verbose_name_plural = verbose_name

    groups = models.ManyToManyField(
        Group,
        related_name='custom_user_set',  # 自定义 related_name
        blank=True,
        help_text='The groups this user belongs to.',
        related_query_name='user',
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='custom_user_permissions_set',  # 自定义 related_name
        blank=True,
        help_text='Specific permissions for this user.',
        related_query_name='user',
    )

# class User(models.Model):
#     username = models.CharField(max_length=20, unique=True,verbose_name="username")
#     password = models.CharField(max_length=20,verbose_name="password")
#     mobile = models.CharField(max_length=11, unique=True,verbose_name="mobile")





