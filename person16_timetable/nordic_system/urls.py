from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Nordic Polytechnic Timetable Admin"
admin.site.site_title = "Nordic Admin"
admin.site.index_title = "Timetable Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
