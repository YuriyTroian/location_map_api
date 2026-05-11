from django.core.mail import send_mail
from django.dispatch import receiver
from django_rest_passwordreset.signals import reset_password_token_created

@receiver(reset_password_token_created)
def password_reset_token_created(sender, instance, reset_password_token, *args, **kwargs):
    email_plaintext_message = f"Твій токен для скидання пароля: {reset_password_token.key}"

    send_mail(
        "Скидання пароля для {title}".format(title="Insiders Project"),
        email_plaintext_message,
        "noreply@insiders.local",
        [reset_password_token.user.email]
    )