from django.db import models
from django.contrib.auth.models import User

class WorldHeritageSite(models.Model):
    CATEGORY_CHOICES = [
        ('Natural', 'Natural'),
        ('Cultural', 'Cultural'),
        ('Mixed', 'Mixed'),
    ]

    site_id = models.IntegerField(unique=True, help_text="Unique number from UNESCO")
    name = models.CharField(max_length=255)
    description = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    country = models.CharField(max_length=255, help_text="States Name En")
    region = models.CharField(max_length=255, help_text="Region En")
    date_inscribed = models.IntegerField(null=True, blank=True)
    area_hectares = models.FloatField(null=True, blank=True)
    iso_code = models.CharField(max_length=10, null=True, blank=True)
    image_url = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.name

class UserSiteEntry(models.Model):
    STATUS_CHOICES = [
        ('visited', 'Visited'),
        ('want_to_visit', 'Want to Visit'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='site_entries')
    site = models.ForeignKey(WorldHeritageSite, on_delete=models.CASCADE, related_name='user_entries')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'site')
        verbose_name_plural = "User Site Entries"

    def __str__(self):
        return f"{self.user.username} - {self.site.name} ({self.status})"
