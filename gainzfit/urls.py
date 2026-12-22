from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
    path('members/', include('members.urls')),
    path('trainers/', include('trainers.urls')),
    path('programs/', include('fitness_programs.urls')),
    path('enquiries/', include('membership_enquiries.urls')),
    path('tours/', include('gym_tours.urls')),
    path('personal-training/', include('personal_training.urls')),
    path('staff/', include('administration.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
