from django.urls import path
from .views import *
from .views import contact_view

urlpatterns = [
    path("", index, name="index"),
    path('api/contact/', contact_api, name='contact_api'),
    path('login/', login, name="login" ),
    path('signup/', signup, name="signup"),
    path('index/', index, name='index'),
    path('contact/', contact_view, name='contact'),
    path('test/', test, name='test'),
    # Add more URL patterns here as needed
]