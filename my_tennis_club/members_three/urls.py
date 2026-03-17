from . import views
from django.urls import include,path
from django.template import loader
urlpatterns = [
    path('index_two',views.index_two),
]