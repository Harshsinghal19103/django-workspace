from django.shortcuts import render

from .base_ctl import BaseCtl
from ..models import Student
from ..service.college_service import CollegeService
from ..service.student_service import StudentService
from ..utility.data_validator import DataValidator
from ..utility.html_utility import HtmlUtility


class StudentCtl(BaseCtl):

    def preload(self, request):
        gender_list = ["Male", "Female"]
        college_list = CollegeService().search({})

        preload_data = {}

        preload_data["gender_select"] = HtmlUtility.get_list_from_list(
            "gender",
            self.form.get("gender"),
            gender_list
        )

        preload_data["college_select"] = HtmlUtility.get_list_from_beans(
            "collegeId",
            int(self.form.get("college_id") or 0),
            college_list
        )

        return preload_data

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if DataValidator.is_null(request.POST.get('firstName', '')):
            input_error['first_name'] = 'First Name is required'
            input_error['error'] = True
        elif not DataValidator.is_alphabet(request.POST.get('firstName', '')):
            input_error['first_name'] = 'First Name should be in alphabet'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('lastName', '')):
            input_error['last_name'] = 'Last Name is required'
            input_error['error'] = True
        elif not DataValidator.is_alphabet(request.POST.get('lastName', '')):
            input_error['last_name'] = 'Last Name should be in alphabet'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('dob', '')):
            input_error['dob'] = 'DOB is required'
            input_error['error'] = True
        elif not DataValidator.is_dob(request.POST.get('dob', '')):
            input_error['dob'] = 'Age Above 18 is Required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('mobileNumber', '')):
            input_error['mobile_number'] = 'Mobile Number is required'
            input_error['error'] = True
        elif not DataValidator.is_mobile(request.POST.get('mobileNumber', '')):
            input_error['mobile_number'] = 'Enter the valid Mobile Number'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('email', '')):
            input_error['email'] = 'Email is required'
            input_error['error'] = True
        elif not DataValidator.is_email(request.POST.get('email', '')):
            input_error['email'] = 'Email must have @gmail.com'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get("gender", '')) or request.POST.get("gender") == "0":
            input_error['gender'] = 'Gender is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get("collegeId", '')) or request.POST.get("collegeId") == "0":
            input_error['college_id'] = 'College is required'
            input_error['error'] = True

        return input_error['error']

    def request_to_form(self, request):
        self.form['id'] = int(request.POST.get('id', 0))
        self.form['first_name'] = request.POST.get('firstName')
        self.form['last_name'] = request.POST.get('lastName')
        self.form['dob'] = request.POST.get('dob')
        self.form['mobile_number'] = request.POST.get('mobileNumber')
        self.form['email'] = request.POST.get('email')
        self.form['gender'] = request.POST.get('gender')
        self.form['college_id'] = request.POST.get('collegeId')

    def form_to_model(self, obj):
        obj.id = self.form['id']
        obj.first_name = self.form['first_name']
        obj.last_name = self.form['last_name']
        obj.dob = self.form['dob']
        obj.mobile_number = self.form['mobile_number']
        obj.email = self.form['email']
        obj.gender = self.form['gender']
        obj.college_id = int(self.form['college_id'])
        obj.college_name = CollegeService().get(self.form['college_id']).name
        return obj

    def model_to_form(self, obj):
        self.form['id'] = obj.id
        self.form['first_name'] = obj.first_name
        self.form['last_name'] = obj.last_name
        self.form['dob'] = obj.dob.strftime('%Y-%m-%d')
        self.form['mobile_number'] = obj.mobile_number
        self.form['email'] = obj.email
        self.form['gender'] = obj.gender
        self.form['college_id'] = obj.college_id
        self.form['college_name'] = obj.college_name

    def display(self, request, id=0):

        if id > 0:
            student = self.get_service().get(id)
            self.model_to_form(student)

        return render(request, self.get_template(), {'form': self.form, 'preload_data': self.preload(request)})

    def submit(self, request):

        try:
            student = self.form_to_model(Student())
            self.get_service().save(student)

            self.form['error'] = False

            if self.form['id'] > 0:
                self.form['message'] = 'Student Updated Successfully...!!!'
            else:
                self.form['message'] = 'Student Added Successfully...!!!'

        except Exception as e:
            self.form['error'] = True
            self.form['message'] = str(e)

        return render(request, self.get_template(), {'form': self.form, 'preload_data': self.preload(request)})

    def get_service(self):
        return StudentService()

    def get_template(self):
        return 'student.html'
