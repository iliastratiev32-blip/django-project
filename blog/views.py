from django.http import HttpResponse

def index(request):
    return HttpResponse("Привет! Это моя первая страница блога 🚀")