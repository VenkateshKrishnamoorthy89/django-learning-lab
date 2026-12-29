from django.core.mail import send_mail

def send_employee_welcome_email(employee):

    return send_mail(
        subject="Welcome to the organization",
        message=f"Welcome {employee.first_name}!",
        from_email="hr@example.com",
        recipient_list=[employee.email],
        fail_silently=False
    )