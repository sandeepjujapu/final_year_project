from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pollsapp.urls')),
]
admin.site.site_header = 'Polling App'
admin.site.site_title = 'Polling App admin portal'
admin.site.index_title = "Welcome to Polling App Portal"