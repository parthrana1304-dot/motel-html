from django import views
from django.urls import path
from .views import  index_view, login_view, logout_view, monthly_view, profile_view, signup_view, weekly_view

urlpatterns = [
    path("",index_view, name="index"),
    path("login/", login_view, name="login"),
    path("signup/", signup_view, name="signup"),
    path("weekly/", weekly_view, name="weekly"),
    path("monthly/", monthly_view, name="monthly"),
    path("profile/", profile_view, name="profile"),
    path("logout/", logout_view, name="logout"),

]
