from django.shortcuts import render
from blog.models import Article, New


def home(request):
    articles = Article.objects.all()
    recent_articles = Article.objects.all().order_by('-created', '-updated')
    return render(request, "home/index.html", {'articles': articles, 'recent_articles': recent_articles})

