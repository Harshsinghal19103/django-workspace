from django.shortcuts import render, redirect

from .base_ctl import BaseCtl
from ..service.user_service import UserService
from ..utility.data_validator import DataValidator


class ForgotPasswordCtl(BaseCtl):


    def request_to_form(self, request):
        self.form['login_id'] = request.POST.get('loginId')

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if (DataValidator.is_null(request.POST.get("loginId", ''))):
            input_error['login_id'] = 'Login ID is required'
            input_error['error'] = True
        elif not (DataValidator.is_email(request.POST.get("loginId", ''))):
            input_error['login_id'] = 'login ID must have @gmail.com'
            input_error['error'] = True

        return input_error['error']

    def display(self, request, id = 0):
        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request):


        user = self.get_service().forgot_password(self.form["login_id"])

        if user:
            self.form['error'] = False
            # self.form['message'] = 'Your Password Is:' +user.password

        else:
            self.form['error'] = True
            self.form['message'] = 'Login ID Does Not Exists'

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return UserService()

    def get_template(self):
        return 'forgot_password.html'