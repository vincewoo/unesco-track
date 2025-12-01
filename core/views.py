from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import WorldHeritageSite, UserSiteEntry
import json
from django.db.models import Count, Q

def index(request):
    # Pass distinct countries for filter dropdown
    countries = WorldHeritageSite.objects.values_list('country', flat=True).distinct().order_by('country')
    return render(request, 'core/index.html', {'countries': countries})

def site_list_api(request):
    """API to get sites for the map and list"""
    sites = WorldHeritageSite.objects.all()

    # If user is logged in, annotate with their status
    user_status = {}
    if request.user.is_authenticated:
        entries = UserSiteEntry.objects.filter(user=request.user)
        for entry in entries:
            user_status[entry.site_id] = entry.status

    data = []
    for site in sites:
        data.append({
            'id': site.site_id,
            'name': site.name,
            'lat': site.latitude,
            'lng': site.longitude,
            'category': site.category,
            'country': site.country,
            'region': site.region,
            'status': user_status.get(site.id, None)
        })

    return JsonResponse({'sites': data})

@login_required
@require_POST
def update_site_status(request, site_id):
    try:
        data = json.loads(request.body)
        status = data.get('status') # 'visited', 'want_to_visit', or None (to remove)

        site = get_object_or_404(WorldHeritageSite, site_id=site_id)

        if status in ['visited', 'want_to_visit']:
            UserSiteEntry.objects.update_or_create(
                user=request.user,
                site=site,
                defaults={'status': status}
            )
            return JsonResponse({'success': True, 'status': status})
        elif status is None or status == '':
             # Remove entry
             UserSiteEntry.objects.filter(user=request.user, site=site).delete()
             return JsonResponse({'success': True, 'status': None})
        else:
             return JsonResponse({'success': False, 'error': 'Invalid status'}, status=400)

    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)

@login_required
def metrics_api(request):
    user = request.user
    entries = UserSiteEntry.objects.filter(user=user, status='visited')

    total_visited = entries.count()

    # By Country
    by_country = entries.values('site__country').annotate(count=Count('site__country')).order_by('-count')

    # By Region (Continent/Region)
    by_region = entries.values('site__region').annotate(count=Count('site__region')).order_by('-count')

    return JsonResponse({
        'total_visited': total_visited,
        'by_country': list(by_country),
        'by_region': list(by_region)
    })
