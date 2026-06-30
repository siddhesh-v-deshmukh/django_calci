import numbers
from re import split
from tkinter import NO
from django.shortcuts import render

# Create your views here.
def calculator(request):
    result=None
    temp=None
    product=1
    div=0
    if request.method=="POST":
        if request.POST['operation']=='add':

            numbers=request.POST['numbers']
            lst=list(map(int,numbers.split()))
            result=sum(lst)

        elif request.POST['operation']=='sub':
            n1=int(request.POST['n1'])
            n2=int(request.POST['n2'])
            temp=n1-n2
    
        elif request.POST['operation']=='pro':
            nums=request.POST['nums']
            lst=list(map(int,nums.split()))
            for i in lst:
                product*=i
        elif request.POST['operation']=='div':
            n1=int(request.POST['n1'])
            n2=int(request.POST['n2'])
            div=n1/n2
    return render(request,"index.html",{"result":result,"temp":temp,"product":product,"div":div})
