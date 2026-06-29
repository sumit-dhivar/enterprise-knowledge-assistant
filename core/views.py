from django.http import JsonResponse, HttpResponse

def home(request):
    return HttpResponse("<h1>Hello, Welcome to Enterprise AI Assistant Project.</h1>")

def health(request):
    return JsonResponse({
        "status": "OK",
        "message": "Backend is running"
    })