from django.urls import path
from . views import *
urlpatterns = [
    path("", splash, name='splash'),
    path('home/', home, name='home'),
    path('navigation/', navigation, name='navigation'),
    path("detail_view/<int:id>/", detail_view, name="detail_view")
]