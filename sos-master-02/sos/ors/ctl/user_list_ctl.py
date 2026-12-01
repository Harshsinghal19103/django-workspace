from django.shortcuts import render, redirect
from ..service.user_service import UserService


class UserListCtl:

    def __init__(self):
        self.form = {}
        self.form['id'] = 0
        self.form['message'] = ''
        self.form['error'] = False
        self.form['input_error'] = {}
        self.form['page_no'] = 1
        self.form['page_size'] = 5
        self.form['list'] = []

    def request_to_form(self, request):
        self.form['first_name'] = request.POST.get('firstName')

    def display(self, request, id = 0):

        if id > 0:
            UserService().delete(id)
            return redirect('/ors/UserList/')

        self.form['list'] = UserService().search(self.form)
        return render(request, 'user_list.html', {'form': self.form})

    def submit(self, request, params={}):

        if request.POST.get('operation', '') == "next":
            self.form['page_no'] = int(request.POST.get('pageNo', 1))
            self.form['page_no'] += 1

        if request.POST.get('operation', '') == "previous":
            self.form['page_no'] = int(request.POST.get('pageNo', 1))
            self.form['page_no'] -= 1

        if request.POST.get('operation', '') == "search":
            self.form['page_no'] = 1
            self.form['first_name'] = request.POST.get('firstName', '')

        self.form['list'] = UserService().search(self.form)

        return render(request, 'user_list.html', {'form': self.form})