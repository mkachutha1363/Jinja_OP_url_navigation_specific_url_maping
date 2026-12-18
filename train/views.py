from django.shortcuts import render

# Create your views here.
def trainlist(requset):
    return render(requset,"trainlist.html")