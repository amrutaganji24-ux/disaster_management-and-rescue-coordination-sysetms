from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home),

    path('api/victims/', views.get_victims),
    
    path('api/update/<int:id>/', views.update_victim),
    path('api/delete/<int:id>/', views.delete_victim),
    
    path("api/rescue-victim/<int:id>/", views.rescue_victim),
    path("api/report-victim/", views.add_victim_report),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)