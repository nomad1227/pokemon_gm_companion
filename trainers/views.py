from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from accounts.views import gm_required
from .forms import TrainerForm
from .models import Trainer


@login_required
def trainer_list(request):
    trainers = Trainer.objects.select_related("owner").order_by("name", "pk")
    if not request.user.is_gm:
        trainers = trainers.filter(owner=request.user, archived=False)
    return render(request, "trainers/list.html", {"trainers": trainers})


@login_required
def trainer_detail(request, pk):
    trainers = Trainer.objects.select_related("owner")
    if not request.user.is_gm:
        trainers = trainers.filter(owner=request.user, archived=False)
    return render(request, "trainers/detail.html", {"trainer": get_object_or_404(trainers, pk=pk)})


@gm_required
def trainer_edit(request, pk=None):
    trainer = get_object_or_404(Trainer, pk=pk, archived=False) if pk is not None else None
    form = TrainerForm(request.POST or None, instance=trainer)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("trainer_list")
    return render(request, "accounts/form.html", {"form": form, "title": "Edit trainer" if trainer else "Create trainer"})


@gm_required
@require_POST
def trainer_archive(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk, archived=False)
    trainer.archived = True
    trainer.save(update_fields=["archived"])
    return redirect("trainer_list")
