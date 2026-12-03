from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Horizon Central Timetable Management"
admin.site.site_title = "Horizon Admin"
admin.site.index_title = "Timetable System Management"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
