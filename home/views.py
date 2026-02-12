from django.shortcuts import render
from blog.models import Article


def home(request):
    articles = Article.objects.all()
    return render(request, "home/index.html", {'articles': articles})



# from django.shortcuts import render
# from blog.models import Article

# def home(request):
#     # فقط مقالاتی که myfile دارند
#     articles = Article.objects.exclude(myfile__isnull=True).exclude(myfile__exact='')

#     context = {
#         'articles': articles
#     }
#     return render(request, 'home/index.html', context)
