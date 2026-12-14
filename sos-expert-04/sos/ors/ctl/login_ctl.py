from django.shortcuts import render, redirect

from .base_ctl import BaseCtl
from ..service.user_service import UserService
from ..utility.data_validator import DataValidator


class LoginCtl(BaseCtl):


    def request_to_form(self, request):
        self.form['login_id'] = request.POST.get('loginId')
        self.form['password'] = request.POST.get('password')

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if (DataValidator.is_null(request.POST.get("loginId", ''))):
            input_error['login_id'] = 'Login ID is required'
            input_error['error'] = True
        elif not (DataValidator.is_email(request.POST.get("loginId", ''))):
            input_error['login_id'] = 'login ID must have @gmail.com'
            input_error['error'] = True

        if (DataValidator.is_null(request.POST.get("password", ''))):
            input_error['password'] = 'Password is required'
            input_error['error'] = True
        elif not (DataValidator.is_password(request.POST.get("password", ''))):
            input_error['password'] = 'Password must be 8+ characters with a letter, number, and symbol'
            input_error['error'] = True

        return input_error['error']

    def display(self, request, id = 0):
        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request):

        self.request_to_form(request)

        if self.input_validation(request):
            return render(request, self.get_template(), {'form': self.form})

        user = UserService().authenticate(self.form['login_id'], self.form['password'])

        if user:
            request.session['user'] = user.to_json()

            return redirect('/ors/Welcome/')

        else:
            self.form['error'] = True
            self.form['message'] = 'Login ID & Password Invalid'

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return UserService()

    def get_template(self):
        return 'login.html'