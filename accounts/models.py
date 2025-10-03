from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(
        "users.CustomUser", 
        on_delete=models.CASCADE,
        related_name="profile"
    )
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username
