from django.shortcuts import render

def index(request):
    return render(request, "index.html")

def page(request, page_name):
    return render(request, page_name)



    