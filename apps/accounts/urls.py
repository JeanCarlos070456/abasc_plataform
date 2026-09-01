from django.urls import path

from . import views


app_name = "accounts"

urlpatterns = [
    path("entrar/", views.login_view, name="login"),
    path(
        "esqueci-minha-senha/",
        views.forgot_password,
        name="forgot_password",
    ),
    path(
        "redefinir-senha/",
        views.reset_password,
        name="reset_password",
    ),
    path("primeiro-acesso/", views.first_access, name="first_access"),
    path("sair/", views.logout_view, name="logout"),
    path("direcionar/", views.post_login, name="post_login"),
    path("meus-dados/", views.profile, name="profile"),
    path("onboarding/", views.onboarding, name="onboarding"),
    path(
        "criar-senha/",
        views.create_password,
        name="create_password",
    ),
]
