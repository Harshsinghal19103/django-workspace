from django.shortcuts import render, redirect

from .base_ctl import BaseCtl
from ..service.marksheet_service import MarksheetService


class MarksheetListCtl(BaseCtl):

    def request_to_form(self, request):
        self.form['roll_number'] = request.POST.get('rollNumber')

    def display(self, request, id=0):

        if id > 0:
            self.get_service().delete(id)
            return redirect('/ors/MarksheetList/')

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
            self.form['roll_number'] = request.POST.get('rollNumber', '')

        self.form['list'] = self.get_service().search(self.form)

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return MarksheetService()

    def get_template(self):
        return 'marksheet_list.html'
