from django.contrib.auth.views import LogoutView
from django.urls import path
from core import views
from accounts import views as account_views
from trainers import views as trainer_views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", account_views.SignInView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("accounts/", account_views.account_list, name="account_list"),
    path("accounts/new/", account_views.account_create, name="account_create"),
    path("accounts/<int:pk>/password/", account_views.password_reset, name="password_reset"),
    path("accounts/<int:pk>/<str:action>/", account_views.account_action, name="account_action"),
    path("trainers/", trainer_views.trainer_list, name="trainer_list"),
    path("trainers/new/", trainer_views.trainer_edit, name="trainer_create"),
    path("trainers/<int:pk>/", trainer_views.trainer_detail, name="trainer_detail"),
    path("trainers/<int:pk>/edit/", trainer_views.trainer_edit, name="trainer_edit"),
    path("trainers/<int:pk>/archive/", trainer_views.trainer_archive, name="trainer_archive"),
]
