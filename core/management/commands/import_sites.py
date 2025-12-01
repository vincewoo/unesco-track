import csv
from django.core.management.base import BaseCommand
from core.models import WorldHeritageSite

class Command(BaseCommand):
    help = 'Imports UNESCO World Heritage Sites from a CSV file'

    def handle(self, *args, **kwargs):
        # The file is expected to be in the root directory
        csv_file_path = 'whc-sites-2021.csv'

        self.stdout.write(f"Importing data from {csv_file_path}...")

        try:
            with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)

                count = 0
                for row in reader:
                    # Map CSV fields to model fields
                    # CSV headers based on inspection:
                    # unique_number, name_en, short_description_en, longitude, latitude,
                    # category, states_name_en, region_en, date_inscribed, area_hectares, iso_code

                    try:
                        site, created = WorldHeritageSite.objects.update_or_create(
                            site_id=int(row['unique_number']),
                            defaults={
                                'name': row['name_en'],
                                'description': row['short_description_en'],
                                'longitude': float(row['longitude']) if row['longitude'] else 0.0,
                                'latitude': float(row['latitude']) if row['latitude'] else 0.0,
                                'category': row['category'],
                                'country': row['states_name_en'],
                                'region': row['region_en'],
                                'date_inscribed': int(row['date_inscribed']) if row['date_inscribed'] else None,
                                'area_hectares': float(row['area_hectares']) if row['area_hectares'] else None,
                                'iso_code': row['iso_code']
                            }
                        )
                        if created:
                            count += 1
                    except Exception as e:
                        self.stdout.write(self.style.ERROR(f"Error importing row {row.get('unique_number')}: {e}"))

                self.stdout.write(self.style.SUCCESS(f"Successfully imported {count} new sites."))

        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f"File {csv_file_path} not found."))
