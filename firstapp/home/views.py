
from django.shortcuts import render

from django.http import HttpResponse

# def home(request):
#     return HttpResponse("<h1>Hey I am a Django Server</h1>")

# def success_page(request):
    
#     return HttpResponse("""<h1>Hy this is a Success Page</h1>
#     <p>Second Example</p>
#     <h1 style="color:red">Baswaraju Ranjith</h1>
#     """)

# Now we are Returning the HTML Templates

# def home(request):
#     return render(request,"index.html")
# def success_page(request):
#     return render(request,"index.html")

# Passing Data to a Template

# views.py

def home(request):
    data={
        "name":"Ranjith",
        "course":"Information Technology",
        "age":23
    }
    return render(request,"ranjith.html",data)
def success_page(request):
    return render(request,"index.html")