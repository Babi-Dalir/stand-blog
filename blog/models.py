from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.text import slugify



class Category(models.Model):
    title = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    
    
    
class ArticleManager(models.Manager):
    def get_queryset(self):
        return super(ArticleManager, self).get_queryset().filter(status=True)


class Article(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ManyToManyField(Category)
    title = models.CharField(max_length=70)
    body = models.TextField()
    image = models.ImageField(upload_to="image/articles", blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    floatfield = models.FloatField(default=1)
    myfile = models.FileField(upload_to='test', blank=True, null=True)
    status = models.BooleanField(default=True)
    published = models.BooleanField(default=True)
    slug = models.SlugField(null=True, blank=True, unique=True)
    objects = models.Manager()
    custom_manager = ArticleManager()
    


    def save(self, force_insert =False, force_update =False, using =None, update_fields =None):
        self.slug = slugify(self.title)
        super(Article, self).save()



    def get_absolute_url(self):
        return reverse("blog:article_detail", kwargs={"slug": self.slug})
    


    def __str__(self):
        return f"{self.title} - {self.body[:30]}"
    



class New(models.Model):
    title = models.CharField(max_length=30)
    des = models.TextField()
    
    
    def __str__(self):
        return self.title
    
    
    def save(self, *args, **kwargs):
        self.title = self.title.replace(' ', '-')
        super().save(*args, **kwargs)