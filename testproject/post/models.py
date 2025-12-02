from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    titel = models.CharField(max_length=50)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    caption = models.TextField()
    date = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='post_images/')
    
    def like_count(self):
        return self.like_set.count()
    
    def comment_count(self):
        return self.comment_set.count()
    


from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    bio = models.TextField(max_length=300, null=True, blank=True)