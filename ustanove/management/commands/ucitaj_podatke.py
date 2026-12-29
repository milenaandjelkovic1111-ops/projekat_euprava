import csv
import re
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from ustanove.models import ZdravstvenaUstanova, SkolskaUstanova


def parse_wkt_point(wkt_str):
    match = re.search(r'POINT\s*\(\s*([-\d.]+)\s+([-\d.]+)\s*\)', wkt_str or '')
    if match:
        lon = float(match.group(1))
        lat = float(match.group(2))
        return lat, lon
    return None, None


class Command(BaseCommand):
    help = 'Учитава оба CSV скупа података у базу'

    def handle(self, *args, **kwargs):
        data_dir = Path(settings.BASE_DIR) / 'data'

        # 1. Здравствене установе
        ZdravstvenaUstanova.objects.all().delete()
        zdravstvo_path = data_dir / 'zrenjanin-zdravstveneustanove-tac.csv'
        with open(zdravstvo_path, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                lat, lon = parse_wkt_point(row.get('WKT'))
                if lat is not None and lon is not None:
                    ZdravstvenaUstanova.objects.create(
                        naziv=row.get('Naziv', '').strip(),
                        adresa=row.get('Adresa', '').strip(),
                        telefon=row.get('Telefon', '').strip(),
                        web_adresa=row.get('Web_adresa', '').strip(),
                        kategorija=row.get('layer', 'Остало').strip(),
                        lat=lat,
                        lon=lon,
                    )

        # 2. Школске установе
        SkolskaUstanova.objects.all().delete()
        skole_path = data_dir / 'zrenjanin-skolskeustanove-tac.csv'
        with open(skole_path, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                lat, lon = parse_wkt_point(row.get('WKT'))
                if lat is not None and lon is not None:
                    kat = row.get('layer', 'Остало').strip()
                    if kat == 'OS_14-05-2012':
                        kat = 'Osnovne skole (dodatni sloj)'
                    adresa = row.get('Adresa', '').strip() or row.get('Ulica', '').strip()
                    SkolskaUstanova.objects.create(
                        naziv=row.get('Naziv', '').strip(),
                        adresa=adresa,
                        telefon=row.get('Telefon', '').strip(),
                        email=row.get('E_mail', '').strip(),
                        web_adresa=row.get('Web_adresa', '').strip(),
                        kategorija=kat,
                        lat=lat,
                        lon=lon,
                    )

        self.stdout.write(self.style.SUCCESS(
            f'Успешно увезено: {ZdravstvenaUstanova.objects.count()} здравствених и '
            f'{SkolskaUstanova.objects.count()} школских установа.'
        ))