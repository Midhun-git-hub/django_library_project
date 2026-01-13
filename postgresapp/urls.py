from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('index/',views.index,name='index'),
    path('add/',views.add,name='add'),
    path('update/',views.update,name='update'),
    path('collection/',views.collection,name='collection'),
    path('addrec/',views.addrec,name='addrec'),
    path('uprec/<int:id>/',views.uprec,name='uprec'),
    path('delete/<int:id>/',views.delete,name='delete'),
    path('signup/',views.signup,name='signup'),
    path("logged_page/",views.logged_page, name="logged_page"),
    path('signup_page/',views.signup_page,name='signup_page'),
    path("logged/",views.logged, name="logged"),
    path("logged_out/",views.logged_out, name="logged_out"),
    path("member/",views.member, name="member"),
    path("member_list/",views.mem_list, name="member_list"),
    path("borrow/<int:id>/",views.borrow, name="borrow"),
    path("returned/<int:id>/",views.returned, name="returned"),
    
]
