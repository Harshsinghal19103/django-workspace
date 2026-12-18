from django.shortcuts import render


class FrontCtlMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response
        self.form = {}

    def __call__(self, request):

        if request.path_info in ['/', '/ors/Registration/', '/ors/Login/', '/ors/Welcome/', '/ors/logout/', '/ors/ForgotPassword/']:
            return self.get_response(request)

        if request.session.get('user', None) == None:
            self.form['message'] = "Session expired... plz login again..!!"
            self.form['error'] = True
            return render(request, 'login.html', {'form' : self.form})

        return self.get_response(request)