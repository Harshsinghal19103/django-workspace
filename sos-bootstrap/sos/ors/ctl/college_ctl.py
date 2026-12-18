from django.shortcuts import render

from .base_ctl import BaseCtl
from ..models import College
from ..service.college_service import CollegeService
from ..utility.data_validator import DataValidator


class CollegeCtl(BaseCtl):

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if DataValidator.is_null(request.POST.get('name', '')):
            input_error['name'] = 'Name is required'
            input_error['error'] = True
        elif not DataValidator.is_alphabet(request.POST.get('name', '')):
            input_error['name'] = 'Name should be in alphabet'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('address', '')):
            input_error['address'] = 'address is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('state', '')):
            input_error['state'] = 'state is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('city', '')):
            input_error['city'] = 'City is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('phoneNumber', '')):
            input_error['phone_number'] = 'phoneNumber is required'
            input_error['error'] = True
        elif not DataValidator.is_phone(request.POST.get('phoneNumber', '')):
            input_error['phone_number'] = 'Enter the valid Phone Number'
            input_error['error'] = True

        return input_error['error']

    def request_to_form(self, request):
        self.form['id'] = int(request.POST.get('id', 0))
        self.form['name'] = request.POST.get('name')
        self.form['address'] = request.POST.get('address')
        self.form['state'] = request.POST.get('state')
        self.form['city'] = request.POST.get('city')
        self.form['phone_number'] = request.POST.get('phoneNumber')

    def form_to_model(self, obj):
        obj.id = self.form['id']
        obj.name = self.form['name']
        obj.address = self.form['address']
        obj.state = self.form['state']
        obj.city = self.form['city']
        obj.phone_number = self.form['phone_number']
        return obj

    def model_to_form(self, obj):
        self.form['id'] = obj.id
        self.form['name'] = obj.name
        self.form['address'] = obj.address
        self.form['state'] = obj.state
        self.form['city'] = obj.city
        self.form['phone_number'] = obj.phone_number

    def display(self, request, id=0):

        if id > 0:
            college = self.get_service().get(id)
            self.model_to_form(college)

        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request):

        try:
            college = self.form_to_model(College())
            self.get_service().save(college)

            self.form['error'] = False

            if self.form['id'] > 0:
                self.form['message'] = 'College Updated Successfully...!!!'
            else:
                self.form['message'] = 'College Added Successfully...!!!'

        except Exception as e:
            self.form['error'] = True
            self.form['message'] = str(e)

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return CollegeService()

    def get_template(self):
        return 'college.html'