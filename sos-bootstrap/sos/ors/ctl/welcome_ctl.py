from django.shortcuts import render

from .base_ctl import BaseCtl


class WelcomeCtl(BaseCtl):

    def display(self, request, id=0):
        return render(request, self.get_template())

    def submit(self, request):
        return render(request, self.get_template())

    def get_service(self):
        pass

    def get_template(self):
        return 'welcome.html'