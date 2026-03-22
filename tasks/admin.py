from django.contrib import admin
from .models import Category, ServiceTask, Bid # Импортируем всё, что создали

admin.site.register(Category)
admin.site.register(ServiceTask)
admin.site.register(Bid)