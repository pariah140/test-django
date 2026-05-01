from django.http import JsonResponse


def root(request):
    return JsonResponse({"message": "Hello from Django"})


def health(request):
    return JsonResponse({"status": "ok"})
