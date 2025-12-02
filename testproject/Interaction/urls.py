from django.urls import path
from .views import *

urlpatterns = [
    path('comment/<int:post_id>/', new_comment, name='new_comment'),
    path('like/<int:post_id>/', post_like, name='like')
]