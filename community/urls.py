from django.urls import path
from . import views

app_name = 'community'

urlpatterns = [
    path(
        'travel-tips/create/',
        views.create_travel_tip,
        name='create_travel_tip'
    ),
]
