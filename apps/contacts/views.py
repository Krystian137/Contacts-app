from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Contact, ContactStatus
from .forms import ContactForm, CSVUploadForm, ContactSearchForm
from django.contrib import messages
from django.urls import reverse_lazy
from .services.weather import get_weather_for_city
from django.core.cache import cache
import csv
import io


CSV_COLUMN_MAP = {
    'first_name': 'first_name',
    'last_name': 'last_name',
    'phone_number': 'phone_number',
    'email': 'email',
    'city': 'city',
    'status': 'status',
}


class ContactsView(ListView):
    model = Contact
    template_name = 'contacts/contacts.html'
    context_object_name = 'contacts'

    def get_queryset(self):
        queryset = super().get_queryset()

        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(phone_number__icontains=search_query) |
                Q(city__icontains=search_query)
            )

        sort = self.request.GET.get('sort', 'last_name')
        order = self.request.GET.get('order', 'asc')
        allowed_sorts = {'last_name', 'created_at'}

        if sort in allowed_sorts:
            if order == 'desc':
                sort = f'-{sort}'
            queryset = queryset.order_by(sort)

        queryset = queryset.select_related('status')
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_sort'] = self.request.GET.get('sort', 'last_name')
        context['current_order'] = self.request.GET.get('order', 'asc')
        context['search_form'] = ContactSearchForm(self.request.GET)
        context['current_search'] = self.request.GET.get('search', '')
        return context


class ContactCreateView(CreateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/contact-form.html'
    success_url = reverse_lazy('contacts')

    def form_valid(self, form):
        messages.success(self.request, "Kontakt został dodany.")
        return super().form_valid(form)


class ContactUpdateView(UpdateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/contact-form.html'
    success_url = reverse_lazy('contacts')

    def form_valid(self, form):
        messages.success(self.request, "Kontakt został zaktualizowany.")
        return super().form_valid(form)


class ContactDeleteView(DeleteView):
    model = Contact
    template_name = 'contacts/contact-delete.html'
    success_url = reverse_lazy('contacts')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Kontakt został usunięty.")
        return super().delete(request, *args, **kwargs)


def import_contact_csv(request):
    if request.method == 'POST':
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = form.cleaned_data['csv_file']
            decoded_file = csv_file.read().decode('utf-8-sig')
            io_string = io.StringIO(decoded_file)
            reader = csv.DictReader(io_string)
            imported_count = 0
            errors = []

            for row in reader:
                try:
                    with transaction.atomic():
                        data = {}
                        row = {k.strip(): v.strip() for k, v in row.items() if k}

                        for csv_col, model_field in CSV_COLUMN_MAP.items():
                            if csv_col not in row:
                                raise ValueError(f"Brak kolumny '{csv_col}'")

                            value = row[csv_col]
                            if not value:
                                raise ValueError(f"Puste pole '{csv_col}'")
                            data[model_field] = value

                        status_name = data.pop('status')
                        status_obj, _ = ContactStatus.objects.get_or_create(name=status_name)

                        Contact.objects.create(**data, status=status_obj)
                        imported_count += 1

                except Exception as e:
                    person = row.get('first_name', 'Nieznany')
                    errors.append(f"{person}: {e}")
                    continue

            if imported_count > 0:
                messages.success(request, f"Zaimportowano pomyślnie {imported_count} kontaktów.")

            if errors:
                messages.warning(request,
                                 f"Nie udało się zaimportować {len(errors)} wierszy. Pierwszy błąd: {errors[0]}")

            return redirect('contacts')

    return redirect('contacts')


class ContactExportView(View):
    def get(self, request):
        contacts = Contact.objects.all().select_related('status')

        response = HttpResponse(content_type='text/csv; charset=utf-8')
        response['Content-Disposition'] = 'attachment; filename="kontakty.csv"'

        response.write('\ufeff')

        writer = csv.writer(response)

        headers = list(CSV_COLUMN_MAP.keys())
        writer.writerow(headers)

        for contact in contacts:
            writer.writerow([
                contact.first_name,
                contact.last_name,
                contact.phone_number,
                contact.email,
                contact.city,
                contact.status.name
            ])

        return response


def get_weather_api(request):
    city = request.GET.get('city')
    if not city:
        return JsonResponse({'error': 'No city provided'}, status=400)

    # Sprawdzamy cache (tak jak robiłeś to wcześniej)
    cache_key = f'weather_api_{city}'
    weather_data = cache.get(cache_key)

    if not weather_data:
        try:
            weather_data = get_weather_for_city(city)
            if weather_data:
                cache.set(cache_key, weather_data, 1800) # 30 min cache
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    if weather_data:
        return JsonResponse(weather_data)
    else:
        return JsonResponse({'error': 'Weather data not found'}, status=404)