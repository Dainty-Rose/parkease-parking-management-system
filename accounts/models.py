from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'System Admin'
        ATTENDANT = 'ATTENDANT', 'Parking Attendant'
    
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.ATTENDANT)
    groups = models.ManyToManyField(
        'auth.Group', 
        related_name='accounts_user_set', 
        blank=True, 
        help_text="The groups this user belongs to.", 
        verbose_name="groups",
        )
    
    user_permissions = models.ManyToManyField(
        'auth.permission',
        related_name='accounts_user_set',
        blank=True,
        help_text="Specific permissions for this user.",
        verbose_name="user permissions",
    )
    def is_admin(self):
        return self.role == self.Role.ADMIN
    
    def is_attendant(self):
        return self.role == self.Role.ATTENDANT
