from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

app_name = 'school'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile-setup/', views.profile_setup, name='profile_setup'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    
    # Photos
    path('photos/', views.photo_list, name='photo_list'),
    path('photos/<int:pk>/', views.photo_detail, name='photo_detail'),
    path('photos/upload/', views.photo_upload, name='photo_upload'),
    
    # Discussions
    path('discussions/', views.discussion_list, name='discussion_list'),
    path('discussions/create/', views.discussion_create, name='discussion_create'),
    path('discussions/<int:pk>/', views.discussion_detail, name='discussion_detail'),
    
    # Canaux
    path('channels/', views.channel_list, name='channel_list'),
    path('channels/create/', views.channel_create, name='channel_create'),
    path('channels/<int:pk>/', views.channel_detail, name='channel_detail'),
    path('channel/<int:channel_id>/add_member/', views.add_channel_member, name='add_channel_member'),
    path('channel/<int:channel_id>/remove_member/<int:user_id>', views.remove_channel_member, name='remove_channel_member'),
    
    # API
    path('api/get-students/', views.get_students_for_class, name='get_students_for_class'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

