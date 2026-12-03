from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Nova Medical Timetable Administration"
admin.site.site_title = "Nova Admin"
admin.site.index_title = "Health Sciences Timetable Console"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
