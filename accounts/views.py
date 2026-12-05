from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import CreatePlayerForm, ResetPasswordForm, SignInForm

User = get_user_model()


def gm_required(view):
    @login_required
    def wrapped(request, *args, **kwargs):
        if not request.user.is_gm:
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapped


class SignInView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = SignInForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        response = super().form_valid(form)
        self.request.session["session_version"] = self.request.user.session_version
        self.request.session.set_expiry(None)
        return response


@gm_required
def account_list(request):
    return render(request, "accounts/list.html", {"accounts": User.objects.order_by("username")})


@gm_required
def account_create(request):
    form = CreatePlayerForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("account_list")
    return render(request, "accounts/form.html", {"form": form, "title": "Create player account"})


@gm_required
def password_reset(request, pk):
    user = get_object_or_404(User, pk=pk, role=User.Role.PLAYER)
    form = ResetPasswordForm(request.POST or None, user=user)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            user.set_password(form.cleaned_data["password"])
            user.save(update_fields=["password"])
            User.objects.filter(pk=user.pk).update(session_version=F("session_version") + 1)
        return redirect("account_list")
    return render(request, "accounts/form.html", {"form": form, "title": "Reset player password"})


@gm_required
@require_POST
def account_action(request, pk, action):
    # Ordinary management acts on players only: GM accounts cannot be disabled
    # or demoted here, including the last active GM.
    with transaction.atomic():
        user = get_object_or_404(User, pk=pk, role=User.Role.PLAYER)
        if action == "disable":
            user.is_active = False
        elif action == "enable":
            user.is_active = True
        elif action != "revoke":
            raise PermissionDenied
        # Bump even on disable/enable to prevent an old session reviving.
        user.save(update_fields=["is_active"])
        User.objects.filter(pk=user.pk).update(session_version=F("session_version") + 1)
    return redirect("account_list")
