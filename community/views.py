from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import TravelTipForm


@login_required
def create_travel_tip(request):
    """Allow authenticated users to create travel tips."""

    if request.method == 'POST':
        form = TravelTipForm(request.POST)

        if form.is_valid():
            travel_tip = form.save(commit=False)
            travel_tip.author = request.user
            travel_tip.save()

            messages.success(
                request,
                "Your travel tip has been submitted "
                "successfully and is awaiting approval."
            )

            return redirect(
                'destinations:destination_detail',
                slug=travel_tip.destination.slug
            )
    else:
        initial_data = {
            'destination': request.GET.get('destination'),
            'place': request.GET.get('place'),
        }

        form = TravelTipForm(initial=initial_data)

    return render(
        request,
        'community/create_travel_tip.html',
        {'form': form}
    )
