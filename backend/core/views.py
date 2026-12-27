from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Entry
@require_GET
def entries(request):
    qs=Entry.objects.order_by("date","name")
    q,kind=request.GET.get("q","").strip()[:80],request.GET.get("kind")
    if q: qs=qs.filter(Q(name__icontains=q)|Q(summary__icontains=q))
    if kind: qs=qs.filter(kind__in=kind.split(","))
    return JsonResponse({"results":list(qs.values("name","kind","date","summary","source"))})
