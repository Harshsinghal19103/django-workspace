from django.shortcuts import render

from .base_ctl import BaseCtl
from ..models import Marksheet
from ..service.marksheet_service import MarksheetService
from ..service.student_service import StudentService
from ..utility.data_validator import DataValidator
from ..utility.html_utility import HtmlUtility


class MarksheetCtl(BaseCtl):

    def preload(self, request):
        student_list = StudentService().search({})

        preload_data = {}

        preload_data["student_select"] = HtmlUtility.get_list_from_beans(
            "studentId",
            int(self.form.get("student_id") or 0),
            student_list
        )

        return preload_data

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if DataValidator.is_null(request.POST.get('rollNumber', '')):
            input_error['roll_number'] = 'rollNumber is required'
            input_error['error'] = True
        elif not DataValidator.is_roll(request.POST.get('rollNumber', '')):
            input_error['roll_number'] = 'rollNumber should be in number only'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get("studentId", '')) or request.POST.get("studentId") == "0":
            input_error['student_id'] = 'Student ID is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('physics', '')):
            input_error['physics'] = 'physics is required'
            input_error['error'] = True
        elif not DataValidator.is_check(request.POST.get('physics', '')):
            input_error['physics'] = 'marks should be in 0 to 100'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('chemistry', '')):
            input_error['chemistry'] = 'Chemistry is required'
            input_error['error'] = True
        elif not DataValidator.is_check(request.POST.get('chemistry', '')):
            input_error['chemistry'] = 'marks should be in 0 to 100'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('maths', '')):
            input_error['maths'] = 'Maths is required'
            input_error['error'] = True
        elif not DataValidator.is_check(request.POST.get('maths', '')):
            input_error['maths'] = 'marks should be in 0 to 100'
            input_error['error'] = True

        return input_error['error']

    def request_to_form(self, request):
        self.form['id'] = int(request.POST.get('id', 0))
        self.form['roll_number'] = request.POST.get('rollNumber')
        self.form['student_id'] = request.POST.get('studentId')
        self.form['physics'] = request.POST.get('physics')
        self.form['chemistry'] = request.POST.get('chemistry')
        self.form['maths'] = request.POST.get('maths')

    def form_to_model(self, obj):
        obj.id = self.form['id']
        obj.roll_number = self.form['roll_number']
        obj.student_id = int(self.form['student_id'])
        obj.name = StudentService().get(int(self.form['student_id'])).first_name + " " + StudentService().get(int(self.form['student_id'])).last_name
        obj.physics = self.form['physics']
        obj.chemistry = self.form['chemistry']
        obj.maths = self.form['maths']
        return obj

    def model_to_form(self, obj):
        self.form['id'] = obj.id
        self.form['roll_number'] = obj.roll_number
        self.form['student_id'] = obj.student_id
        self.form['physics'] = obj.physics
        self.form['chemistry'] = obj.chemistry
        self.form['maths'] = obj.maths

    def display(self, request, id=0):

        if id > 0:
            marksheet = self.get_service().get(id)
            self.model_to_form(marksheet)

        return render(request, self.get_template(), {'form': self.form, 'preload_data': self.preload(request)})

    def submit(self, request):

        try:
            marksheet = self.form_to_model(Marksheet())
            self.get_service().save(marksheet)

            self.form['error'] = False

            if self.form['id'] > 0:
                self.form['message'] = 'Marksheet Updated Successfully...!!!'
            else:
                self.form['message'] = 'Marksheet Added Successfully...!!!'

        except Exception as e:
            self.form['error'] = True
            self.form['message'] = str(e)

        return render(request, self.get_template(), {'form': self.form, 'preload_data': self.preload(request)})

    def get_service(self):
        return MarksheetService()

    def get_template(self):
        return 'marksheet.html'
