from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Apex Academic Portal - Admin Console"
admin.site.site_title = "Apex Admin"
admin.site.index_title = "Timetable System Management"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
