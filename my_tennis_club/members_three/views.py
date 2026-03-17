from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from django.template import loader
from django.template.loader import get_template


def index_two(request):
    # return HttpResponse("Hello,Programmer Mashrafi is here.")
    template=loader.get_template("index_two.html")
    return HttpResponse(template.render())