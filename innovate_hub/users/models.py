from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('innovator','Innovator'),
        ('collaborator','Collaborator'),
        ('investor','Investor')
    )
    profile_pic = models.ImageField(upload_to='user_images',null=True,blank=True)
    role = models.CharField(max_length=50,choices=ROLE_CHOICES,default='collaborator',blank=True)
    bio = models.TextField(null=True,blank=True)
    location = models.CharField(max_length=70, blank=True,null=True)

    def __str__(self):
        return self.email
    
class StartupProfile(models.Model):
    STAGE_CHOICES = (
        ('idea', 'Idea'),
        ('seed', 'Seed'),
        ('series_a', 'Series A'),
    )
    user = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    company_name = models.CharField(max_length=100)
    description = models.TextField(blank=True,null=True)
    stage = models.CharField(max_length=20,choices=STAGE_CHOICES)
    location = models.CharField(max_length=100)
    funding_goal = models.DecimalField(max_digits=12, decimal_places=2, null=True)
    pitch_deck = models.FileField(upload_to='pitch_decks/', blank=True)
    website = models.URLField(blank=True)
    social_links = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return self.company_name
    
# class InvestorProfile(models.Model):
#     user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
#     firm_name = models.CharField(max_length=100, blank=True)
#     contact_preferences = models.CharField(max_length=200, blank=True)

#     def __str__(self):
#         return f"{self.user.username} - Investor" 