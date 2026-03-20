from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from web.views import home, temple_places,historical_places,contact_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),     
    path('historical',historical_places, name='historical'),
    path('temple',temple_places , name='temple'),
    path("contact", contact_view, name="contact"),
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)





