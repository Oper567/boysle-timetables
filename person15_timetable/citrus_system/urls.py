from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Media College Timetable Administration"
admin.site.site_title = "Media Admin"
admin.site.index_title = "Timetable Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
