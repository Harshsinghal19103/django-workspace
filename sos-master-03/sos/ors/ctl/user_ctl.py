from django.shortcuts import render, redirect
from ..models import User
from ..service.role_service import RoleService
from ..service.user_service import UserService
from ..utility.data_validator import DataValidator


class UserCtl:

    def __init__(self):
        self.form = {}
        self.form['id'] = 0
        self.form['message'] = ''
        self.form['error'] = False
        self.form['input_error'] = {}

    def preload(self, request):
        return RoleService().search({})

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if DataValidator.is_null(request.POST.get('firstName', '')):
            input_error['first_name'] = 'First Name is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('lastName', '')):
            input_error['last_name'] = 'Last Name is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('loginId', '')):
            input_error['login_id'] = 'Login ID is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('password', '')):
            input_error['password'] = 'Password is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('dob', '')):
            input_error['dob'] = 'DOB is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('address', '')):
            input_error['address'] = 'Address is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('gender','')):
            input_error['gender'] = 'Gender is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('role_id','')):
            input_error['role_id'] = 'Role is required'
            input_error['error'] = True

        return input_error['error']

    def request_to_form(self, request):
        self.form['id'] = int(request.POST.get('id', 0))
        self.form['first_name'] = request.POST.get('firstName')
        self.form['last_name'] = request.POST.get('lastName')
        self.form['login_id'] = request.POST.get('loginId')
        self.form['password'] = request.POST.get('password')
        self.form['dob'] = request.POST.get('dob')
        self.form['address'] = request.POST.get('address')
        self.form['gender'] = request.POST.get('gender')
        self.form['role_id'] = request.POST.get('role_id')
        if self.form['role_id'] != '':
            self.form['role_name'] = RoleService().get(self.form['role_id']).name

    def form_to_model(self, obj):
        obj.id = self.form['id']
        obj.first_name = self.form['first_name']
        obj.last_name = self.form['last_name']
        obj.login_id = self.form['login_id']
        obj.password = self.form['password']
        obj.dob = self.form['dob']
        obj.address = self.form['address']
        obj.gender = self.form['gender']
        obj.role_id = int(self.form['role_id'])
        obj.role_name = RoleService().get(self.form['role_id']).name
        return obj

    def model_to_form(self, obj):
        self.form['id'] = obj.id
        self.form['first_name'] = obj.first_name
        self.form['last_name'] = obj.last_name
        self.form['login_id'] = obj.login_id
        self.form['password'] = obj.password
        self.form['dob'] = obj.dob.strftime('%Y-%m-%d')
        self.form['address'] = obj.address
        self.form['gender'] = obj.gender
        self.form['role_id'] = obj.role_id
        self.fomr['role_name'] = obj.role_name


    def display(self, request, id = 0):

        if id > 0:
            user = UserService().get(id)
            self.model_to_form(user)

        return render(request, 'user.html', {'form': self.form, 'preload_list' : self.preload(request)})

    def submit(self, request):

        operation = request.POST.get('operation', '')

        if operation == 'save':

            self.request_to_form(request)

            if self.input_validation(request):
                return render(request, 'user.html', {'form': self.form, 'preload_list' : self.preload(request)})

            try:
                user = self.form_to_model(User())
                UserService().save(user)

                self.form['error'] = False
                self.form['message'] = 'User Added Successfully...!!!'

            except Exception as e:
                self.form['error'] = True
                self.form['message'] = str(e)

            return render(request, 'user.html', {'form': self.form, 'preload_list': self.preload(request)})

        elif operation == 'update':

            self.request_to_form(request)

            if self.input_validation(request):
                return render(request, 'user.html', {'form': self.form, 'preload_list' : self.preload(request)})

            try:
                user = self.form_to_model(User())
                UserService().save(user)

                self.form['error'] = False
                self.form['message'] = 'User Updated Successfully...!!!'

            except Exception as e:
                self.form['error'] = True
                self.form['message'] = str(e)

            return render(request, 'user.html', {'form': self.form, 'preload_list' : self.preload(request)})

        elif operation == "reset":
            return redirect('/ors/User/')

        elif operation == "list":
            return redirect('/ors/UserList/')
