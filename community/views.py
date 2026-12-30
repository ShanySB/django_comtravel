from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import TravelTipForm, TravelTipEditForm
from .models import TravelTip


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


@login_required
def edit_travel_tip(request, tip_id):
    """
    Allow authenticated users to edit their own travel tips.
    """
    travel_tip = get_object_or_404(
        TravelTip,
        pk=tip_id,
        author=request.user
    )

    if request.method == 'POST':
        form = TravelTipEditForm(
            request.POST,
            instance=travel_tip
        )

        if form.is_valid():
            travel_tip = form.save(commit=False)
            travel_tip.approved = False
            travel_tip.save()

            messages.success(
                request,
                "Your travel tip has been updated successfully "
                "and is awaiting approval."
            )

            return redirect(
                'destinations:destination_detail',
                slug=travel_tip.destination.slug
            )
    else:
        form = TravelTipEditForm(instance=travel_tip)

    return render(
        request,
        'community/edit_travel_tip.html',
        {
            'form': form,
            'travel_tip': travel_tip
        }
    )
