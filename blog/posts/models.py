from django.db import models

# Create your models here.
class Tag(models.Model):
    name = models.CharField(max_length=50)
    
class Post(models.Model):
    post_title = models.CharField(max_length=60)
    post_content = models.TextField()
    published_date = models.DateField(auto_now=True)
    tag = models.ManyToManyField(Tag)
    def __str__(self):
        return self.post_title
    
class Comment(models.Model):
    comment = models.TextField()
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    