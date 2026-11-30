from django.shortcuts import render, redirect
from .ctl.welcome_ctl import WelcomeCtl
from .ctl.login_ctl import LoginCtl
from .ctl.registration_ctl import RegistrationCtl
from .ctl.user_ctl import UserCtl
from .ctl.user_list_ctl import UserListCtl


def welcome(request):
    return render(request, 'welcome.html')


def user_logout(request):
    request.session['first_name'] = None
    request.session.flush()
    return redirect('/ors/Login/')


def action(request, page):  # page = Welcome
    ctl_name = page + "Ctl()"  # ctl_name = "WelcomeCtl()"
    ctl_obj = eval(ctl_name)  # ctl_obj = WelcomeCtl()

    if request.method == "GET":
        return ctl_obj.display(request)

    if request.method == "POST":
        return ctl_obj.submit(request)
