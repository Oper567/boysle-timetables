from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Beacon Timetable Administration Portal"
admin.site.site_title = "Beacon Admin"
admin.site.index_title = "Timetable System Management"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
