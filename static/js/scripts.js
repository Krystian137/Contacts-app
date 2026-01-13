// Generating and downloading a CSV template for user import
document.getElementById('downloadTemplate').addEventListener('click', function(e) {
    e.preventDefault();

    const headers = "first_name,last_name,phone_number,email,city,status";
    const example = "Jan,Kowalski,+48500123456,jan@test.pl,Warszawa,Nowy";

    const csvContent = headers + "\n" + example;

    const blob = new Blob(['\ufeff' + csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = 'szablon_importu.csv';
    link.click();
});


// Fetching and displaying weather data for multiple cities
document.addEventListener("DOMContentLoaded", function() {
    const containers = document.querySelectorAll('.weather-container');
    const uniqueCities = new Set();

    containers.forEach(container => {
        const city = container.getAttribute('data-city');
        if(city) uniqueCities.add(city);
    });

    uniqueCities.forEach(city => {
        fetch(`/api/weather/?city=${encodeURIComponent(city)}`)
            .then(response => {
                if (!response.ok) throw new Error('Brak danych');
                return response.json();
            })
            .then(data => {
                const cityContainers = document.querySelectorAll(`.weather-container[data-city="${city}"]`);

                cityContainers.forEach(container => {
                    if (data.error) {
                         container.innerHTML = '<small class="text-muted">Brak danych pogodowych</small>';
                    } else {
                        container.innerHTML = `
                            <p class="mb-0 small">
                                <strong>Pogoda:</strong></br>
                                <span class="me-2"><i class="fa-solid fa-temperature-half text-danger"></i> ${data.temperature}°C</span>
                                <span class="me-2"><i class="fa-solid fa-droplet text-primary"></i> ${data.humidity}%</span>
                                <span><i class="fa-solid fa-wind text-secondary"></i> ${data.wind_speed} km/h</span>
                            </p>
                        `;
                    }
                });
            })
            .catch(error => {
                console.error('Błąd pogody:', error);
                const cityContainers = document.querySelectorAll(`.weather-container[data-city="${city}"]`);
                cityContainers.forEach(c => c.innerHTML = '<small class="text-muted">Niedostępna</small>');
            });
    });
});