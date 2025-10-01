from rest_framework import viewsets
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer
# from .serializers import ReviewSerializer, Review (Add these if you plan to expose Review API later)

class ListingViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Listings to be viewed, created, updated, or deleted.
    Provides full CRUD functionality for the Listing model.
    """
    queryset = Listing.objects.all().order_by('-created_at')
    serializer_class = ListingSerializer

class BookingViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Bookings to be viewed, created, updated, or deleted.
    Provides full CRUD functionality for the Booking model.
    """
    queryset = Booking.objects.all().order_by('-created_at')
    serializer_class = BookingSerializer