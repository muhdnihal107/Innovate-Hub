from django.db import models
from users.models import CustomUser
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    
class Tag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Idea(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    )
    VISIBILITY_CHOICES = (
        ('public', 'Public'),
        ('private', 'Private'),
        ('invitation', 'Invitation Only'),
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    tags = models.ManyToManyField(Tag)
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    visibility = models.CharField(max_length=20, choices=VISIBILITY_CHOICES, default='public')
    attachments = models.FileField(upload_to='idea_attachments/', blank=True)

    def __str__(self):
        return self.title
    



# # ratings/models.py
# from django.db import models
# from ideas.models import Idea
# from users.models import UserProfile

# class Rating(models.Model):
#     user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
#     idea = models.ForeignKey(Idea, on_delete=models.CASCADE)
#     rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
#     comment = models.TextField(blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.user.user.username} rated {self.idea.title}"

# class Comment(models.Model):
#     user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
#     idea = models.ForeignKey(Idea, on_delete=models.CASCADE)
#     comment = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Comment by {self.user.user.username} on {self.idea.title}"

# # partnerships/models.py
# from django.db import models
# from ideas.models import Idea
# from users.models import UserProfile

# class Interest(models.Model):
#     user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
#     idea = models.ForeignKey(Idea, on_delete=models.CASCADE)
#     message = models.TextField(blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.user.user.username} interested in {self.idea.title}"

# class Partnership(models.Model):
#     STATUS_CHOICES = (
#         ('proposed', 'Proposed'),
#         ('accepted', 'Accepted'),
#         ('rejected', 'Rejected'),
#     )
#     idea = models.ForeignKey(Idea, on_delete=models.CASCADE)
#     partners = models.ManyToManyField(UserProfile)
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='proposed')
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Partnership for {self.idea.title}"

# # notifications/models.py
# from django.db import models
# from users.models import UserProfile

# class Notification(models.Model):
#     user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
#     message = models.TextField()
#     is_read = models.BooleanField(default=False)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Notification for {self.user.user.username}"