from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_page_view(request):
    return HttpResponse("<h1>Homepage</h1>")

def about_page_view(request):
    context = {
        "name": "Sylvester Ekene Oguikpu",
        "credentials": "C.itp, MCPN, AMNCS",
        "title": "Senior Software Developer & Technology Leader",
        }
    return render(request, "pages/about.html", context)