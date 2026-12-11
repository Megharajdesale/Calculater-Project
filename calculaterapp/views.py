from django.shortcuts import render

# Create your views here.

def getaddition(request):
    return render(request, "Addition.html")   # your existing function, just shows the page

def addition(request):                         # your function, unchanged
    num1 = request.GET["num1"]
    num2 = request.GET["num2"]

    answer = int(num1) + int(num2)
    return render(request,"Addition.html",{'num1':num1, 'num2':num2, "answer": answer})



def substractionpage(request):
    return render(request, "Substraction.html")

def substraction(request):
    num1 = request.GET["num1"]
    num2 = request.GET["num2"]

    answer = int(num1) - int(num2)
    return render(request, "Substraction.html", {"num1": num1, "num2": num2, "answer": answer})

def getmultiplication(request):
    return render(request,"Multiplication.html")

def multiplication(request):
    num1 = float(request.GET["num1"])
    num2 = float(request.GET["num2"])
    answer = num1 * num2
    return render(request, "Multiplication.html",{"num1": num1, "num2": num2, "answer": answer})



def getdivision(request):
    return render(request, "Division.html")


def division(request):
    num1 = float(request.GET["num1"])
    num2 = float(request.GET["num2"])

    if num2 > 0:

        answer = num1 / num2
        return render(request, "Division.html", {"num1": num1, "num2": num2, "answer": answer})
    else :
        return render(request, "Division.html", {"answer": "Cannot divide by zero"})

       

def getfloordivision(request):
    return render(request, "Floordivision.html")

def floordivision(request):
    num1 = float(request.GET["num1"])
    num2 = float(request.GET["num2"])

    if num2 != 0:
        answer = num1 // num2
        return render(request, "Floordivision.html", {"num1": num1, "num2": num2, "answer": answer})
    else:
        return render(request, "Floordivision.html", {"num1": num1, "num2": num2, "answer": "Cannot divide by zero"})

from django.shortcuts import render

def getmodulo(request):
    return render(request, "Modulo.html")

def modulo(request):
    try:
        num1 = float(request.GET["num1"])
        num2 = float(request.GET["num2"])
        answer = num1 % num2

        return render(request, "Modulo.html", {"num1": num1, "num2": num2, "answer": answer})

    except ZeroDivisionError:
        return render(request, "Modulo.html", {"num1": num1, "num2": num2, "answer": "Cannot divide by zero"})

    except ValueError:
        return render(request, "Modulo.html", {"answer": "Please enter valid numbers"})

    except KeyError:
        return render(request, "Modulo.html", {"answer": "Please enter both numbers"})

def getexponential(request):
    return render(request, "Exponential.html")

def exponential(request):
    try:
        num1 = float(request.GET["num1"])
        num2 = float(request.GET["num2"])
        answer = num1 ** num2

        return render(request, "Exponential.html", {"num1": num1, "num2": num2, "answer": answer})

    except ZeroDivisionError:
        return render(request, "Exponential.html", {"num1": num1, "num2": num2, "answer": "0 cannot be raised to a negative power"})

    except OverflowError:
        return render(request, "Exponential.html", {"num1": num1, "num2": num2, "answer": "Result is too large"})

    except ValueError:
        return render(request, "Exponential.html", {"answer": "Please enter valid numbers"})

    except KeyError:
        return render(request, "Exponential.html", {"answer": "Please enter both numbers"})