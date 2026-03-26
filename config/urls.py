from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('users.urls')),

    path('', include('blog.urls')),

]

handler403 = 'config.views.custom_403'