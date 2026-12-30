from django.shortcuts import render, get_object_or_404
from .models import Destination, Place
from django.db.models import Q


def destination_list(request):
    """
    Display a list of all available destinations.
    """
    destinations = Destination.objects.all()

    return render(
        request,
        "destinations/destination_list.html",
        {"destinations": destinations}
    )


def destination_detail(request, slug):
    """
    Display the details and approved travel tips 
    for a single destination.
    """
    destination = get_object_or_404(Destination, slug=slug)

    if request.user.is_authenticated:
        travel_tips = destination.travel_tips.filter(
            Q(approved=True) | Q(author=request.user)
         ).order_by('-created_on')
    else:
        travel_tips = destination.travel_tips.filter(
            approved=True
         ).order_by('-created_on')

    return render(
        request,
        "destinations/destination_detail.html",
        {
            "destination": destination,
            "travel_tips": travel_tips
        }
    )


def place_detail(request, destination_slug, place_slug):
    """
    Display the details and approved travel tips
    for a single place within a destination.
    """
    place = get_object_or_404(
        Place,
        destination__slug=destination_slug,
        slug=place_slug
    )

    if request.user.is_authenticated:
        travel_tips = place.travel_tips.filter(
            Q(approved=True) | Q(author=request.user)
        ).order_by('-created_on')
    else:
        travel_tips = place.travel_tips.filter(
            approved=True
        ).order_by('-created_on')

    return render(
        request,
        "destinations/place_detail.html",
        {
            "place": place,
            "travel_tips": travel_tips
        }
    )
