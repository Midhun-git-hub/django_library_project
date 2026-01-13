from django.shortcuts import render,redirect
from . models import Book,BorrowedBook
from . forms import SignupForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import user_passes_test,login_required
# Create your views here.

def home(request):
    return render(request,'home.html')

def index(request):
    books=Book.objects.all()
    return render(request,'index.html',{'books':books})

def add(request):
    return render(request,'add.html')

def update(request):
    return render(request,'update.html')


def addrec(request):
    if request.method=='POST':
        Book.objects.create(
            book_name=request.POST['name'],
            author=request.POST['author'],
            status=request.POST['status'],
            number=request.POST['number'],
            genre=request.POST['genre']
        )
        return redirect('index')
    return render(request,'add.html')

def uprec(request,id):
    form=Book.objects.get(id=id)     
    if request.method=='POST':
        form.book_name=request.POST['name']
        form.author=request.POST['author']
        form.status=request.POST['status']
        form.number=request.POST['number']
        form.genre=request.POST['genre']
        form.save()
        return redirect('index')
    return render(request,'update.html',{'form':form})

def delete(request,id):
    Book.objects.get(id=id).delete()
    return redirect('index')

def signup_page(request):
    form=SignupForm()
    return render( request,'registration.html',{'form':form})



def signup(request):
    if request.method=='POST':
        form=SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            messages.success(request,'Your account has been created')
    else:
        form = SignupForm()
    return redirect('logged_page')




def logged_page(request):
    form=AuthenticationForm()
    return render(request,'login.html',{'form':form})



def logged(request):
    form=AuthenticationForm()
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,'Login Successful')
            return redirect('member')
        else:
            messages.info(request,'invalid details')
    return render(request,'login.html',{'form':form})




def logged_out(request):
    logout(request)
    messages.success(request,'You have been logged out')
    return redirect('home')




def member(request):
    books=Book.objects.all()
    return render(request,'member.html',{'books':books})




def admin(user):
    return user.is_superuser




@user_passes_test(admin)
def mem_list(request):
    mem=User.objects.all()
    return render(request,'member_list.html',{'mem':mem})


@login_required
def borrow(request,id):
    books=Book.objects.get(id=id)
    if books.number>0:
        BorrowedBook.objects.create(
            user=request.user,
            book=books
        )
        books.number-=1
        if books.number==0:
            books.status='Unavailable'
        books.save()
    return redirect('member')

@login_required
def returned(request, id):
    borrowed = BorrowedBook.objects.get(id=id)
    book = borrowed.book
    book.number += 1
    book.status = 'Available'
    book.save()

    borrowed.returned = True
    borrowed.save()

    return redirect('collection')


@login_required
def collection(request):
    books = BorrowedBook.objects.filter(
        user=request.user,
        returned=False
    )
    return render(request, 'collection.html', {'books': books})