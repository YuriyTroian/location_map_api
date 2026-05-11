
from rest_framework import viewsets, filters, generics, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from django.http import HttpResponse
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.contrib.auth.models import User
import pandas as pd

from .models import Location, Review
from .serializers import LocationSerializer, ReviewSerializer, RegisterSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer

class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['name', 'description']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    @action(detail=False, methods=['get'])
    def export_csv(self, request):
        locations = Location.objects.all().values('name', 'description', 'category__name', 'latitude', 'longitude')
        df = pd.DataFrame(list(locations))
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="locations.csv"'
        df.to_csv(path_or_buf=response, index=False)
        return response

    @method_decorator(cache_page(60 * 15))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        review = self.get_object()
        user = request.user
        if user in review.likes.all():
            review.likes.remove(user)
            return Response({'status': 'like removed'})
        else:
            review.likes.add(user)
            review.dislikes.remove(user)
            return Response({'status': 'liked'})

    @action(detail=True, methods=['post'])
    def dislike(self, request, pk=None):
        review = self.get_object()
        user = request.user
        if user in review.dislikes.all():
            review.dislikes.remove(user)
            return Response({'status': 'dislike removed'})
        else:
            review.dislikes.add(user)
            review.likes.remove(user)
            return Response({'status': 'disliked'})