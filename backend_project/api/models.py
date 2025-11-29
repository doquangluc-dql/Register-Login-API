from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    # Các trường username, password đã có sẵn trong AbstractUser rồi
    # Chúng ta chỉ cần thêm các trường mới theo yêu cầu
    fullname = models.CharField(max_length=255, verbose_name="Họ và tên")
    gender = models.CharField(max_length=10, choices=[('Nam', 'Nam'), ('Nu', 'Nữ'), ('Khac', 'Khác')], null=True, blank=True)
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.username