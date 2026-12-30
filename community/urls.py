from django.urls import path
from . import views

app_name = 'community'

urlpatterns = [
    path(
        'travel-tips/create/',
        views.create_travel_tip,
        name='create_travel_tip'
    ),
    path(
        'travel-tips/<int:tip_id>/edit/',
        views.edit_travel_tip,
        name='edit_travel_tip'
    ),
]
