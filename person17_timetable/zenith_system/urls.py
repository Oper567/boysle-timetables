from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Zenith Institute Timetable Admin"
admin.site.site_title = "Zenith Admin"
admin.site.index_title = "Timetable Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
