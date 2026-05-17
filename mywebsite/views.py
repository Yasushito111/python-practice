# mywebsite/views.py
from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>こんにちは！Djangoの世界へようこそ！</h1>")