from django.contrib import admin
from .models import Furniture, Order # <- добавили Order

admin.site.register(Furniture)
admin.site.register(Order) # <- добавили
