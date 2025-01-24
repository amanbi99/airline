from http import HTTPStatus

from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from flights.models import Flight, Airport, Passenger
from django import forms


class BookingForm(forms.Form):
    passenger = forms.ModelChoiceField(queryset=Passenger.objects.all())


# Create your views here.
def index(request):
    return render(request, 'flights/index.html', {
        'flights': Flight.objects.all(),
    })


def flight(request, flight_id):
    if Flight.objects.filter(pk=flight_id).exists():
        booking_form = BookingForm()
        booking_form.fields['passenger'].queryset = Passenger.objects.exclude(
            flights=Flight.objects.get(id=flight_id)).all()
        return render(request, 'flights/flight.html', {
            'flight': Flight.objects.get(id=flight_id),
            'passengers': Flight.objects.get(id=flight_id).passengers.all(),
            'form': booking_form,
            'non_passengers': Passenger.objects.exclude(
                flights=Flight.objects.get(id=flight_id)).all()

        }, status=200)
    else:
        return HttpResponse(status=404)


def book(request, flight_id):
    if request.method == 'POST':
        passenger_id = int(request.POST['passenger'])
        passenger = Passenger.objects.get(id=passenger_id)
        flight_ = Flight.objects.get(id=flight_id)
        passenger.flights.add(flight_)

        return HttpResponseRedirect(reverse('flight', args=(flight_id,)))

    else:
        return HttpResponse('Bad Request')
