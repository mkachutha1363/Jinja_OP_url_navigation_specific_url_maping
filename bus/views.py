from django.shortcuts import render

# Create your views here.
def buslist(requset):
    return render(requset,"buslist.html")