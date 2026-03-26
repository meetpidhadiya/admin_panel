from django.shortcuts import render, redirect, get_object_or_404
from .models import Menu, Order
from django.contrib import messages

# from ..admin1.templates.adminpanel import login.html

# Login
# def login_view(request):
#     if request.method == "POST":
#         if request.POST.get("email") == "admin@gmail.com" and request.POST.get("password") == "admin123":
#             return redirect("dashboard")
#     return render(request, "adminpanel/login.html")


# Dashboard
def dashboard(request):
    menu_items = Menu.objects.all().order_by("-id")
    orders = Order.objects.all().order_by("-id")

    context = {
        "menu_items": menu_items,
        "orders": orders,
        "menu_count": menu_items.count(),
        "order_count": orders.count(),
    }

    return render(request, "adminpanel/dashboard.html", context)


# ---------------- MENU CRUD ----------------

def menu_list(request):
    return render(request, "adminpanel/menu_list.html", {
        "items": Menu.objects.all()
    })

def menu_add(request):
    if request.method == "POST":
        Menu.objects.create(
            name=request.POST.get("name"),
            price=request.POST.get("price")
        )
        return redirect("menu_list")
    return render(request, "adminpanel/menu_add.html")

def menu_edit(request, id):
    item = get_object_or_404(Menu, id=id)
    if request.method == "POST":
        item.name = request.POST.get("name")
        item.price = request.POST.get("price")
        item.save()
        return redirect("menu_list")
    return render(request, "adminpanel/menu_edit.html", {"item": item})

def menu_delete(request, id):
    get_object_or_404(Menu, id=id).delete()
    return redirect("menu_list")


# ---------------- ORDER CRUD ----------------

def order_list(request):
    return render(request, "adminpanel/order_list.html", {
        "orders": Order.objects.all()
    })

def order_add(request):
    menu_items = Menu.objects.all()

    if request.method == "POST":
        customer_name = request.POST.get("customer_name", "").strip()
        menu_item_id = request.POST.get("menu_item")
        quantity = request.POST.get("quantity")
        status = request.POST.get("status")
        notes = request.POST.get("notes", "")

        # ✅ HARD VALIDATION (IMPORTANT)
        if not customer_name or not menu_item_id or not quantity:
            messages.error(request, "All required fields must be filled")
            return redirect("order_add")

        try:
            menu_item = Menu.objects.get(id=menu_item_id)
        except Menu.DoesNotExist:
            messages.error(request, "Invalid menu item selected")
            return redirect("order_add")

        # ✅ SAFE SAVE
        Order.objects.create(
            customer_name=customer_name,
            menu_item=menu_item,
            quantity=int(quantity),
            status=status,
            notes=notes
        )

        messages.success(request, "Order added successfully")
        return redirect("dashboard")   # 👈 IMPORTANT

    return render(request, "adminpanel/order_add.html", {
        "menu_items": menu_items
    })

def order_delete(request, id):
    get_object_or_404(Order, id=id).delete()
    return redirect("order_list")

def login_view(request):
    if request.method == "POST":
        if request.POST.get("email") == "admin@gmail.com" and request.POST.get("password") == "admin123":
            return redirect("dashboard")
        else:
            return render(request, "adminpanel/login.html", {"error": "Invalid email or password"})
    return render(request, "adminpanel/login.html")
