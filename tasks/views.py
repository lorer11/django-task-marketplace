from django.shortcuts import render, get_object_or_404, redirect
from django.core.exceptions import PermissionDenied
from .models import ServiceTask, Bid
from .forms import BidForm, Create
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm


def index(request):
    tasks = ServiceTask.objects.all().order_by('-id')

    if request.method == 'POST':
        form = Create(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('index')
    else:
        form = Create()

    return render(request, 'tasks/index.html', {
        'tasks': tasks,
        'form': form
    })


def task_detail(request, pk):
    task = get_object_or_404(ServiceTask, pk=pk)
    if request.method == 'POST':
        form = BidForm(request.POST)
        if form.is_valid():
            bid = form.save(commit=False)
            bid.user = request.user
            bid.task = task
            bid.save()
            return redirect('task_detail', pk=task.pk)
    else:
        form = BidForm()
    return render(request, 'tasks/task_detail.html', {
        'form': form,
        'task': task,
    })

@login_required
def my_tasks(request):
    my_task = ServiceTask.objects.filter( user = request.user )
    return render(request, 'tasks/my_tasks.html', {
        'my_tasks': my_task,
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'tasks/register.html', {'form': form})

@login_required
def create_task(request):
    if request.method == 'POST':
        form = Create(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('index')
    else:
        form = Create()
    return render(request, "tasks/index.html", {
        'form': form,
    })


@login_required
def task_delete(request, pk):
    task = get_object_or_404(ServiceTask, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('my_tasks')


@login_required
def accept_bid(request, bid_id):
    bid = get_object_or_404(Bid, id=bid_id)
    task = bid.task
    if task.user != request.user:
        raise PermissionDenied
    task.executor = bid.user
    task.is_active = False
    task.save()

    return redirect('task_detail', pk=task.pk)

@login_required
def my_work(request):
    orders_task = ServiceTask.objects.filter( executor = request.user )
    return render(request, "tasks/my_work.html", {
        'orders_task': orders_task
    })


@login_required
def complete_task(request, task_id):
    task = get_object_or_404(ServiceTask, id=task_id)
    if task.executor != request.user:
        raise PermissionDenied

    task.is_completed = True
    task.save()
    return redirect('my_work')
