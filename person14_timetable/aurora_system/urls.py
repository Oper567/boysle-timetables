from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Aurora Aviation Timetable Administration"
admin.site.site_title = "Aurora Admin"
admin.site.index_title = "Timetable Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
