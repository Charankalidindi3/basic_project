from django.urls import path
from . import views
urlpatterns=[
    path('<int:pk>/',views.family_details, name="family_details"),

]