from django.shortcuts import render

# # Create your views here.
# def test(request):
#     return render(request, 'base.html')


def list_product(request):
    product = {
        "store": {
            "Electronics": [
                {"name": "Laptop", "price": 1200},
                {"name": "Headphones", "price": 150},
                {"name": "Keyboard", "price": 200},
            ],
            "Clothing": [
                {"name": "T-Shirt", "price": 25},
                {"name": "Jacket", "price": 80},
                {"name": "Pants", "price": 100},
            ]
        }
    }
    return render(request, 'base.html', {'product': product})


def studentList(request):
    students = [
        {"name": "Dara", "Score": 95},
        {"name": "Sombath", "Score": 70},
        {"name": "Pisey", "Score": 20},
        {"name": "Batman", "Score": 10},
    ]
    return render(request, 'student.html', {'students': students})