from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from locations.views import LocationViewSet, ReviewViewSet, RegisterView


router = DefaultRouter()
router.register(r'locations', LocationViewSet, basename='location')
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('api/register/', RegisterView.as_view(), name='auth_register'),
    path('api/password_reset/', include('django_rest_passwordreset.urls', namespace='password_reset'))
]
