# System Zarządzania Kontaktami

Aplikacja webowa do zarządzania kontaktami - Krystian Puch
## Funkcje
- **CRUD kontaktów** - Tworzenie, odczyt, edycja i usuwanie kontaktów
- **Integracja z API pogodowym** - Wyświetlanie pogody dla miasta kontaktu
- **Import/Eksport CSV** - Masowe zarządzanie kontaktami
- **REST API** - Pełne API JSON do zarządzania kontaktami
- **Sortowanie** - Sortowanie kontaktów po różnych polach
- **Walidacja danych** - Sprawdzanie poprawności numerów telefonu i emaili

## 🔧 Wymagania

- Python 3.8 lub nowszy

## 📥 Instalacja

### 1. Sklonuj repozytorium
```bash
git clone https://github.com/Krystian137/Contacts-app.git
```

### 2. Utwórz wirtualne środowisko

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Zainstaluj zależności
```bash
pip install -r requirements.txt
```

## ⚙️ Konfiguracja

### 1. Ustawienia bazy danych

Domyślnie projekt używa SQLite (nie wymaga dodatkowej konfiguracji).

### 2. Migracje bazy danych
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Utwórz superużytkownika (do panelu admina)
```bash
python manage.py createsuperuser
```

Postępuj zgodnie z instrukcjami 

## 🚀 Uruchomienie

### Uruchom serwer deweloperski
```bash
python manage.py runserver
```

Aplikacja będzie dostępna pod adresem: **http://127.0.0.1:8000/**

Panel administracyjny: **http://127.0.0.1:8000/admin/**

## 📖 Użytkowanie

### Dodawanie kontaktu

1. Przejdź do strony głównej
2. Kliknij przycisk **"Dodaj"**
3. Wypełnij formularz:
   - Imię
   - Nazwisko
   - Email
   - Numer telefonu
   - Miasto
   - Status
4. Kliknij **"Zapisz"**

### Import kontaktów z CSV

1. Przygotuj plik CSV z następującymi kolumnami:
```
   first_name,last_name,email,phone_number,city,status
   Jan,Kowalski,jan@example.com,+48123456789,Warszawa,Aktywny
```

2. Na stronie głównej przewiń do sekcji **"Import CSV"**
3. Wybierz swój plik CSV
4. Kliknij **"Importuj"**

### Eksport kontaktów do CSV

1. Na stronie głównej przewiń do sekcji **"Eksport CSV"**
2. Kliknij przycisk **"Eksportuj"**
3. Plik zostanie automatycznie pobrany

## 🔌 API Endpoints

### HTML Views (interfejs użytkownika)
```
GET  /api/contacts/              - Zwraca listę wszystkich kontaktów w formacie JSON
POST /api/contacts/              - Dodawanie nowego kontaktu
PUT  /api/contacts/{id}/         - Edycja kontaktu
POST /api/contacts/{id}/         - Usuwanie kontaktu
```

### REST API (JSON)
Aplikacja używa Django REST Framework do udostępnienia API.

## 🌐 Integracja API Pogodowego

Aplikacja używa dwóch darmowych API:

1. **OpenStreetMap Nominatim** - do geokodowania (miasto → współrzędne)
   - Endpoint: `https://nominatim.openstreetmap.org/search`
   - Nie wymaga klucza API

2. **Open-Meteo** - do pobierania pogody
   - Endpoint: `https://api.open-meteo.com/v1/forecast`
   - Nie wymaga klucza API

**Cache:**
- Dane pogodowe są cache'owane na 30 minut
- Zmniejsza to liczbę zapytań do API
- Poprawia wydajność aplikacji

## 📝 Format CSV

### Import CSV
```csv
first_name,last_name,email,phone_number,city,status
Jan,Kowalski,jan@example.com,+48123456789,Warszawa,Aktywny
Anna,Nowak,anna@example.com,+48987654321,Kraków,Nowy
```

### Eksport CSV

Zawiera dodatkową kolumnę `created_at`:
```csv
first_name,last_name,email,phone_number,city,status,created_at
Jan,Kowalski,jan@example.com,+48123456789,Warszawa,Aktywny,2024-01-15 10:30:00
```

## 👤 Autor

**Krystian Puch**