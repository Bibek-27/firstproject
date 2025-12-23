from django.urls import path
from food.views import *
app_name='food'

urlpatterns=[
    path('fsview/',fsview,name='fsview'),
    path('fhview/',fhview,name='fhview'),
]
