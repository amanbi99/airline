from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django import forms


class LoginForm(forms.Form):
    username = forms.CharField(label='Username', max_length=100)
    password = forms.CharField(label='Password', max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control'}))


@login_required(login_url='users:login')
def index(request):
    # if not request.user.is_authenticated:
    #     return HttpResponseRedirect(reverse('users:login'))

    return render(request, 'users/user.html', {
        'user': request.user,
    })


def login_view(request):
    if request.method == 'POST':
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])

        if user:
            login(request, user)
            return HttpResponseRedirect(request.GET.get('next') if request.GET.get('next') else reverse('users:index'))
        else:
            return render(request, "users/login.html", {
                "message": "Invalid Credentials",
                'login_form': LoginForm(),
                'next': request.GET.get('next')
            })

    else:
        return render(request, 'users/login.html', {
            'login_form': LoginForm(),
            'next': request.GET.get('next')

        })


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse('users:index'))


@login_required(login_url="users:login")
def test_view(request):
    return render(request, 'users/test.html', {
        'user': request.user,
    })
