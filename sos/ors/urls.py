from django.urls import path

from . import views, views_new

urlpatterns = [
    path('', views.welcome),
    path('test/', views.test_ors),
    path('welcome/', views.welcome),
    path('signup/', views.user_signup),
    path('signin/', views.user_signin),
    path('logout/', views.user_logout),
    path('list/', views.user_list),
    path('test_list/', views.test_list),
    path('delete/<int:id>/', views.delete_user),
    path('save/', views.user_save),
    path('save/<int:id>/', views.user_save),


    # path('', views_new.welcome),
    # path('test/', views_new.test_ors),
    # path('welcome/', views_new.welcome),
    # path('signup/', views_new.user_signup),
    # path('signin/', views_new.user_signin),
    # path('logout/', views_new.user_logout),
    # path('list/', views_new.user_list),
    # path('test_list/', views_new.test_list),
    # path('delete/<int:id>/', views_new.delete_user),
    # path('save/', views_new.user_save),
    # path('save/<int:id>/', views_new.user_save),
]
