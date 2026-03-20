from django.shortcuts import render
# from .models import historicalplaces,templeplaces
def home(r):
    return render(r,'home.html',{})
def historical_places(r):
#     place=historicalplaces.object.all(category='historical')
    return render(r,'historical.html',)

def temple_places(r):
    # place=templeplaces.object.all(category='temple')
    return render(r,'temple.html')

def contact(r):
    return render(r,'contact.html')         
   
#contact form
from django.shortcuts import render
from django.core.mail import send_mail
from .forms import ContactForm

def contact_view(request):
    success_message = None
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            subject = f"New Contact Form Submission from {name}"
            body = f"""
            Name: {name}
            Email: {email}
            Message: {message}   
                    """
            recipient = ['ayushichouhan024@gmail.com']  # replace with your Gmail ID
            send_mail(subject, body, email, recipient)
            success_message = "Thank you! Your message has been sent successfully."
            form = ContactForm()  # reset form after submission
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form, 'success_message': success_message})

    
