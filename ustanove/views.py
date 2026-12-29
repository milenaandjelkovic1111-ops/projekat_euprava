import json
from django.db.models import Count
from django.shortcuts import render
from .models import ZdravstvenaUstanova, SkolskaUstanova


def index(request):
    zdravstvo = ZdravstvenaUstanova.objects.all()
    skole = SkolskaUstanova.objects.all()

    zdravstvo_po_kat = list(
        zdravstvo.values('kategorija').annotate(broj=Count('id')).order_by('-broj')
    )
    skole_po_kat = list(
        skole.values('kategorija').annotate(broj=Count('id')).order_by('-broj')
    )

    zdravstvo_mapa = [
        {
            'naziv': z.naziv,
            'adresa': z.adresa or 'Нема податка',
            'telefon': z.telefon or 'Нема податка',
            'kategorija': z.kategorija,
            'lat': z.lat,
            'lon': z.lon,
        }
        for z in zdravstvo
    ]

    skole_mapa = [
        {
            'naziv': s.naziv,
            'adresa': s.adresa or 'Нема податка',
            'telefon': s.telefon or 'Нема податка',
            'kategorija': s.kategorija,
            'lat': s.lat,
            'lon': s.lon,
        }
        for s in skole
    ]

    context = {
        'ukupno_zdravstvo': zdravstvo.count(),
        'ukupno_skole': skole.count(),
        'zdravstvo_mapa_json': json.dumps(zdravstvo_mapa, ensure_ascii=False),
        'skole_mapa_json': json.dumps(skole_mapa, ensure_ascii=False),
        'zdravstvo_chart_json': json.dumps(zdravstvo_po_kat, ensure_ascii=False),
        'skole_chart_json': json.dumps(skole_po_kat, ensure_ascii=False),
    }
    return render(request, 'ustanove/index.html', context)