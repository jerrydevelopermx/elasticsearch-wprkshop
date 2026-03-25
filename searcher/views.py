from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def search(request) : 
    return render(request, 'search.html', {'name': 'Jerry'})
    
    #HttpResponse("Hello world")