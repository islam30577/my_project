from django.shortcuts import redirect, render, get_object_or_404
from .models import Timer
from tasks.models import Task
from django.utils import timezone
from django.contrib.auth.decorators import login_required

@login_required
def timer_start(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    Timer.objects.create(task=task, start_time=timezone.now())
    return redirect('task_list')

@login_required
def timer_stop(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    timer = Timer.objects.filter(task=task, end_time__isnull=True).last()
    if timer:
        timer.end_time = timezone.now()
        timer.save()
    return redirect('task_list')

@login_required
def timer_history(request):
    timers = Timer.objects.filter(task__user=request.user).order_by('-start_time')
    return render(request, 'timers/timer.html', {'timers': timers})
