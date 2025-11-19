from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Analytics

@login_required
def analytics_view(request):
    analytics_data = Analytics.objects.filter(user=request.user).order_by('-date')
    return render(request, 'analytics/analytics.html', {'analytics': analytics_data})
