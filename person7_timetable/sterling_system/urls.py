from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Sterling Natural Sciences Admin"
admin.site.site_title = "Sterling Admin"
admin.site.index_title = "Timetable Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
