from django.urls import path
from instamart.views import *
app_name='instamart'

urlpatterns=[
    path('isview/',isview,name='isview'),
    path('ihview/',ihview,name='ihview'),
]
