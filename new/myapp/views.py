from django.shortcuts import render,get_object_or_404
from django.shortcuts import redirect
from .models import ContactMessage
from .models import machine, construct, machineOrder, constructOrder

def homepage(request):
    agriculture_items = machine.objects.all()
    construction_items = construct.objects.all()
    return render(request, 'home.html', {
        'agriculture_items': agriculture_items,
        'construction_items': construction_items
    })

def agriculture_detail(request, id):
    product = get_object_or_404(machine, id=id)
    return render(request, 'product.html', {
        'product': product,
        'product_type': 'machine'
    })

def construction_detail(request, id):
    product = get_object_or_404(construct, id=id)
    return render(request, 'product.html', {
        'product': product,
        'product_type': 'construct'
    })

def show_payment_form(request, product_type, product_id):
    if product_type == 'machine':
        product = get_object_or_404(machine, id=product_id)
    else:
        product = get_object_or_404(construct, id=product_id)
    return render(request, 'payment.html', {
        'product': product,
        'product_type': product_type
    })

def process_payment(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        product_type = request.POST.get('product_type')
        name = request.POST.get('name')
        email = request.POST.get('email')
        payment_method = request.POST.get('payment_method')

        if product_type == 'machine':
            product = get_object_or_404(machine, id=product_id)
            machineOrder.objects.create(
                customer_name=name,
                customer_email=email,
                product=product,
                payment_method=payment_method
            )
        else:
            product = get_object_or_404(construct, id=product_id)
            constructOrder.objects.create(
                customer_name=name,
                customer_email=email,
                product=product,
                payment_method=payment_method
            )

        request.session['customer_name'] = name
        request.session['product_name'] = product.name
        request.session['product_price'] = str(product.price)
        request.session['payment_method'] = payment_method
        return redirect('payment_success')
    return redirect('home')

def payment_success(request):
    context = {
        'customer_name': request.session.get('customer_name'),
        'product_name': request.session.get('product_name'),
        'product_price': request.session.get('product_price'),
        'payment_method': request.session.get('payment_method'),
    }
    return render(request, 'payment_success.html', context)


def aboutpage (request):
    return render (request, 'about.html')
def contactpage (request):
    success = False
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        print("Subject received:", subject)

        success = True
        # You can save this to a model or send an email
        return render(request, 'contact.html', {'success': success})
    return render (request, 'contact.html')


