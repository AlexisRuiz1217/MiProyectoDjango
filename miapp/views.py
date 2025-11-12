from django.http import HttpResponse

def inicio(request):
    return HttpResponse("<h1>¡Hola desde mi primera app Django!</h1>")
