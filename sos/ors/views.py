from django.http import HttpResponse
from django.shortcuts import render, redirect

from .service.user_service import UserService
from .utility.data_validator import DataValidator


def test_ors(request):
    return HttpResponse("<h1>ORS APP</h1>")


def welcome(request):
    return render(request, 'welcome.html')


def user_signup(request):
    form = {}
    form['message'] = ''
    form['input_error'] = {}
    form['input_error']['error'] = False

    if request.method == "GET":
        return render(request, 'registration.html', {'form': form})

    if request.method == "POST":
        form['first_name'] = request.POST.get('firstName', '')
        form['last_name'] = request.POST.get('lastName', '')
        form['login_id'] = request.POST.get('loginId', '')
        form['password'] = request.POST.get('password', '')
        form['dob'] = request.POST.get('dob', '')
        form['address'] = request.POST.get('address', '')

        if (DataValidator.is_null(form['first_name'])):
            form['input_error']['first_name'] = 'First Name is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['last_name'])):
            form['input_error']['last_name'] = 'Last Name is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['login_id'])):
            form['input_error']['login_id'] = 'login id is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['password'])):
            form['input_error']['password'] = 'password is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['dob'])):
            form['input_error']['dob'] = 'DOB is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['address'])):
            form['input_error']['address'] = 'address is required'
            form['input_error']['error'] = True

        if form['input_error']['error']:
            return render(request, 'registration.html', {'form': form})

        try:
            UserService().add(form)
            form['error'] = False
            form['message'] = 'User Registration Successfully...!!!'
        except Exception as e:
            form['error'] = True
            form['message'] = str(e)

        return render(request, 'registration.html', {'form': form})


def user_signin(request):
    form = {}
    form['message'] = ''
    form['input_error'] = {}
    form['input_error']['error'] = False

    if request.method == "GET":
        return render(request, 'login.html', {'form': form})

    if request.method == "POST":
        form['login_id'] = request.POST.get('loginId', '')
        form['password'] = request.POST.get('password', '')

        if (DataValidator.is_null(form['login_id'])):
            form['input_error']['login_id'] = 'Login Id is required'
            form['input_error']['error'] = True

        if (DataValidator.is_null(form['password'])):
            form['input_error']['password'] = 'password is required'
            form['input_error']['error'] = True

        if form['input_error']['error']:
            return render(request, 'login.html', {'form': form})

        user_list = UserService().authenticate(form['login_id'], form['password'])

        if user_list:

            request.session['first_name'] = user_list[0].get('first_name')
            # return render(request, 'welcome.html', {'first_name': user_list[0].get('first_name')})
            return redirect('/ors/welcome/')
        else:
            form['error'] = True
            form['message'] = 'Login ID & Password Invalid'

        return render(request, 'login.html', {'form': form})


def user_logout(request):
    request.session['first_name'] = None
    request.session.flush()
    return redirect('/ors/signin/')


def user_list(request):
    form = {}
    form['page_no'] = 1
    form['page_size'] = 5
    form['list'] = []

    if request.method == "GET":
        form['list'] = UserService().search(form)
        # form['index'] = (form['page_no'] - 1) * form['page_size']
        # form['disable_previous'] = form['page_no'] == 1
        # form['disable_next'] = len(form['list']) < 5

        return render(request, "user_list.html", {"form": form})

    if request.method == "POST":
        if request.POST.get('operation', '') == "next":
            form['page_no'] = int(request.POST.get('pageNo', 1))
            form['page_no'] += 1
        if request.POST.get('operation', '') == "previous":
            form['page_no'] = int(request.POST.get('pageNo', 1))
            form['page_no'] -= 1
        if request.POST.get('operation', '') == "search":
            form['page_no'] = 1
            form['first_name'] = request.POST.get('firstName', '')

        form['list'] = UserService().search(form)
        form['index'] = (form['page_no'] - 1) * form['page_size']
        form['disable_previous'] = form['page_no'] == 1
        form['disable_next'] = len(form['list']) < 5

        return render(request, "user_list.html", {"form": form})


def test_list(request):
    list = [
        {"id": 1, "first_name": "abc", "last_name": "aaa", "email": "abc@gmail.com", "password": "12345"},
        {"id": 2, "first_name": "xyz", "last_name": "bbb", "email": "xyz@gmail.com", "password": "12345"},
        {"id": 3, "first_name": "pqr", "last_name": "ccc", "email": "pqr@gmail.com", "password": "12345"},
        {"id": 4, "first_name": "rahul", "last_name": "sharma", "email": "rahul@gmail.com", "password": "12345"},
        {"id": 5, "first_name": "amit", "last_name": "verma", "email": "amit@gmail.com", "password": "12345"}
    ]

    return render(request, "test_list.html", {"list": list})


def delete_user(request, id=0):
    UserService().delete(id)
    return redirect('/ors/list/')


def user_save(request, id=0):
    form = {}
    form['message'] = ''
    form['error'] = False
    form['input_error'] = {}
    form['id'] = 0
    form['input_error']['error'] = False

    if request.method == "GET":
        if id > 0:
            user_service = UserService()
            user_data = user_service.get(id)
            form['id'] = user_data[0].get('id')
            form['first_name'] = user_data[0].get('first_name')
            form['last_name'] = user_data[0].get('last_name')
            form['login_id'] = user_data[0].get('login_id')
            form['password'] = user_data[0].get('password')
            form['dob'] = user_data[0].get('dob').strftime('%Y-%m-%d')
            form['address'] = user_data[0].get('address')

        return render(request, 'user.html', {'form': form})

    if request.method == "POST":

        operation = request.POST.get('operation', '')

        if operation == 'save' or operation == 'update':

            form['id'] = int(request.POST.get('id', 0))
            form['first_name'] = request.POST.get('firstName', '')
            form['last_name'] = request.POST.get('lastName', '')
            form['login_id'] = request.POST.get('loginId', '')
            form['password'] = request.POST.get('password', '')
            form['dob'] = request.POST.get('dob', '')
            form['address'] = request.POST.get('address', '')

            if (DataValidator.is_null(form['first_name'])):
                form['input_error']['first_name'] = 'First Name is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['last_name'])):
                form['input_error']['last_name'] = 'Last Name is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['login_id'])):
                form['input_error']['login_id'] = 'Login ID is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['password'])):
                form['input_error']['password'] = 'Password is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['dob'])):
                form['input_error']['dob'] = 'DOB is required'
                form['input_error']['error'] = True

            if (DataValidator.is_null(form['address'])):
                form['input_error']['address'] = 'Address is required'
                form['input_error']['error'] = True

            if form['input_error']['error']:
                return render(request, 'user.html', {'form': form})

            if operation == 'save':

                try:
                    UserService().add(form)
                    form['error'] = False
                    form['message'] = 'User Added Successfully...!!!'
                except Exception as e:
                    form['error'] = True
                    form['message'] = str(e)

                return render(request, 'user.html', {'form': form})

            elif operation == 'update':

                try:
                    UserService().update(form)
                    form['error'] = False
                    form['message'] = 'User Updated Successfully...!!!'
                except Exception as e:
                    form['error'] = True
                    form['message'] = str(e)

                return render(request, 'user.html', {'form': form})

        elif operation == "reset":
            return redirect('/ors/save/')

        elif operation == "list":
            return redirect('/ors/list/')
