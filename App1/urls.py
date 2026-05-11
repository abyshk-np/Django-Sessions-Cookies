from django.urls import path
from . import views

urlpatterns = [
    path('set-session/',views.set_session,name='set_session'),
    path('get-session/',views.get_session,name='get-session'),
    path('delete-session/',views.delete_session,name='delete-session'),


    # cookies

    path('set_cookies',views.set_cookies,name='set_cookies'),
    path('get_cookies',views.get_cookies,name='get_cookies'),
    path('delete_cookies',views.delete_cookies,name='delete_cookies'),
]
