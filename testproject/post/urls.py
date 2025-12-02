from django.urls import path
from .views import *

urlpatterns = [
    path('', post_page, name='post_page'),
    path('post/', post, name='post'),
    path('delet/<int:post_id>/', delet, name='delet'),
    path('update/<int:post_id>/', update, name='update'),
    path('profile/', profile, name='profile'),
    path('profile_view/<post_author>/', profile_view, name='profile_view'),
    path('update_profile/', update_profile, name='create_profile')
]