from django.shortcuts import render,redirect
from .models import Book
from .forms import BookForm

# Create your views here.
def index(request):
    return render(request,'new.html')

def show(request):
    all=Book.objects.all()
    context={"object_list":all}
    return render(request,'home.html',context)

def form(request):
    if request.method=='POST':
        form=BookForm(request.POST)
        if form.is_valid:
            form.save()
            return redirect('show')
    else:
        form=BookForm()
    return render(request,'form.html',{'form':form})