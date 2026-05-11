from django.contrib import admin
from .models import Category, Location, Review


admin.site.register(Category)
admin.site.register(Location)
admin.site.register(Review)