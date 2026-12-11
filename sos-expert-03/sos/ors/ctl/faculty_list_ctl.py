from django.shortcuts import render, redirect

from .base_ctl import BaseCtl
from ..service.faculty_service import FacultyService


class FacultyListCtl(BaseCtl):

    def request_to_form(self, request):
        self.form['first_name'] = request.POST.get('firstName')

    def display(self, request, id=0):

        if id > 0:
            self.get_service().delete(id)
            return redirect('/ors/FacultyList/')

        self.form['list'] = self.get_service().search(self.form)
        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request):

        if request.POST.get('operation', '') == "next":
            self.form['page_no'] = int(request.POST.get('pageNo', 1))
            self.form['page_no'] += 1

        if request.POST.get('operation', '') == "previous":
            self.form['page_no'] = int(request.POST.get('pageNo', 1))
            self.form['page_no'] -= 1

        if request.POST.get('operation', '') == "search":
            self.form['page_no'] = 1
            self.form['first_name'] = request.POST.get('firstName', '')

        self.form['list'] = self.get_service().search(self.form)

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return FacultyService()

    def get_template(self):
        return 'faculty_list.html'