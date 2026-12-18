from django.http import HttpResponse
from django.shortcuts import render, redirect
from .ctl.welcome_ctl import WelcomeCtl
from .ctl.login_ctl import LoginCtl
from .ctl.registration_ctl import RegistrationCtl
from .ctl.user_ctl import UserCtl
from .ctl.user_list_ctl import UserListCtl
from .ctl.role_ctl import RoleCtl
from .ctl.role_list_ctl import RoleListCtl
from .ctl.college_ctl import CollegeCtl
from .ctl.college_list_ctl import CollegeListCtl
from .ctl.student_ctl import StudentCtl
from .ctl.student_list_ctl import StudentListCtl
from .ctl.course_ctl import CourseCtl
from .ctl.course_list_ctl import CourseListCtl
from .ctl.subject_ctl import SubjectCtl
from .ctl.subject_list_ctl import SubjectListCtl
from .ctl.marksheet_ctl import MarksheetCtl
from .ctl.marksheet_list_ctl import MarksheetListCtl
from .ctl.faculty_ctl import FacultyCtl
from .ctl.faculty_list_ctl import FacultyListCtl
from .ctl.forgot_password_ctl import ForgotPasswordCtl
from .ctl.change_password_ctl import ChangePasswordCtl
from .ctl.my_profile_ctl import MyProfileCtl



def welcome(request):
    return render(request, 'welcome.html')


def user_logout(request):
    request.session['first_name'] = None
    request.session.flush()
    return redirect('/ors/Login/')


# def action(request, page, id =0):  # page = Welcome
#     ctl_name = page + "Ctl()"  # ctl_name = "WelcomeCtl()"
#     ctl_obj = eval(ctl_name)  # ctl_obj = WelcomeCtl()
#
#     if request.method == "GET":
#         return ctl_obj.display(request, id)
#
#     if request.method == "POST":
#         return ctl_obj.submit(request)


def action(request, page, id=0):
    if 'favicon.ico' in request.path:
        return HttpResponse(status=204)
    ctl_name = page + "Ctl()"
    ctl_obj = eval(ctl_name)
    return ctl_obj.execute(request, id)
