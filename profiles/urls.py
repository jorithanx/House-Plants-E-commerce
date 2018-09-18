from django.urls import path
from . import views

urlpatterns = [
    path('', views.profile, name='profile'),
]

# hobby-session-138
