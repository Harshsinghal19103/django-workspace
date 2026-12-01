from django.shortcuts import render


class WelcomeCtl:

    def display(self, request, id = 0):
        return render(request, 'welcome.html')

    def submit(self, request):
        return render(request, 'welcome.html')