from django.shortcuts import render
from django.http import HttpResponse
from functools import reduce
# Create your views here.


def welcome(request):
    return HttpResponse("Welcome to the Calculator application!!!")



# http://127.0.0.1:8000/operations/add/10/20
def addition(request,a,b):
    return HttpResponse(f"The result is {a+b}")


## Both are different ways

# http://127.0.0.1:8000/operations/sub/?a=50&b=10
def substraction(request):
    a=int(request.GET.get('a',0))
    b=int(request.GET.get('b',0))
    return HttpResponse(f"The result is {a-b}")


## Taking multiple element for the multiplicaton


#http://127.0.0.1:8000/operations/multi/?num=50&num=10&num=8
def multiplication(request):
    li=request.GET.getlist('num')
    numbers=[int(i) for i in li]

    res=reduce(lambda x,y:x*y,numbers)
    return HttpResponse(f"The result is {res}")



#http://127.0.0.1:8000/operations/div/?a=50&b=10
def division(request):
    a=int(request.GET.get('a',1))
    b=int(request.GET.get('b',1))
    return HttpResponse(f"The result is {a/b}")



