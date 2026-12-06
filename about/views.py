from django.shortcuts import render


def about(request):
    """
    Display information about ComTravel and its purpose.
    """
    return render(request, "about/about.html")