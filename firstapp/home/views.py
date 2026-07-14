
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

def table_data(request):
    people = [
    {
        "name": "Ravi Kumar",
        "age": 24,
        "sex": "Male",
        "address": "Hyderabad"
    },
    {
        "name": "Priya Sharma",
        "age": 12,
        "sex": "Female",
        "address": "Bengaluru"
    },
    {
        "name": "Rahul Verma",
        "age": 28,
        "sex": "Male",
        "address": "Chennai"
    },
    {
        "name": "Anjali Gupta",
        "age": 23,
        "sex": "Female",
        "address": "Pune"
    },
    {
        "name": "Kiran Rao",
        "age": 26,
        "sex": "Male",
        "address": "Vijayawada"
    },
    {
        "name": "Meera Nair",
        "age": 25,
        "sex": "Female",
        "address": "Kochi"
    },
    {
        "name": "Vikram Singh",
        "age": 30,
        "sex": "Male",
        "address": "Delhi"
    },
    {
        "name": "Sneha Patel",
        "age": 27,
        "sex": "Female",
        "address": "Mumbai"
    },
    {
        "name": "Arjun Reddy",
        "age": 29,
        "sex": "Male",
        "address": "Hyderabad"
    },
    {
        "name": "Pooja Reddy",
        "age": 24,
        "sex": "Female",
        "address": "Mysuru"
    }
]
    return render(request,"home/ranjith.html",context={'people':people})
# TRUCATECHAR EXAMPLE

from django.shortcuts import render

def truncate_example(request):
    text= "Lorem ipsum dolor sit amet consectetur adipisicing elit. Delectus ut deleniti vero distinctio enim aspernatur ab, labore modi magni in recusandae quas reiciendis, sapiente, sunt at eveniet tempore voluptatum eligendi!"
    vegetables=['Pumpkin','Tomato','Potatoe']
    return render(request, "ranjith.html",{"text":text,'vegetables':vegetables});


def about(request):
    context={'page':'About Page'}
    return render(request,"home/about.html",context)

def contact(request):
    context={'page':'Contact Page'}
    return render(request,"home/contact.html",context)

def home(request):
    context={'page':'Home Page'}
    return render(request,"home/index.html",context)