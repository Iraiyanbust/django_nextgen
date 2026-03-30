from django.urls import path
from . import views
urlpatterns = [
    path('test', views.index, name='index'),
    path('show', views.show,name='show'),
    path('add', views.form,name='index'),

]