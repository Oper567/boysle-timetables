from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Summit Architecture & Design Admin"
admin.site.site_title = "Summit Admin"
admin.site.index_title = "Timetable Management Console"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
