from django.contrib import admin
from .models import Victim, VictimReport

@admin.register(VictimReport)
class VictimReportAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'injury', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('name', 'location', 'phone')

@admin.register(Victim)
class VictimAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'injury', 'status')
    list_filter = ('status',)