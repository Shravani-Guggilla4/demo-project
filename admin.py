from django.contrib import admin
from .models import Question  # ✅ fixed import

# Register your models here.
admin.site.register(Question)
