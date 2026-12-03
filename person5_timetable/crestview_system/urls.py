from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Crestview Law & Humanities Admin"
admin.site.site_title = "Crestview Admin"
admin.site.index_title = "Class Timetable Administration"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('timetable.urls')),
]
