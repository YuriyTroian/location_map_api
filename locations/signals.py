from django.core.mail import send_mail
from django.dispatch import receiver
from django.urls import reverse
from django_rest_passwordreset.signals import reset_password_token_created

@receiver(reset_password_token_created)
def password_reset_token_created(sender, instance, reset_password_token, *args, **kwargs):
    # Формуємо текст листа
    email_plaintext_message = f"Твій токен для скидання пароля: {reset_password_token.key}"

    # Відправляємо через стандартний send_mail
    send_mail(
        # Тема:
        "Скидання пароля для {title}".format(title="Insiders Project"),
        # Повідомлення:
        email_plaintext_message,
        # Від кого:
        "noreply@insiders.local",
        # Кому:
        [reset_password_token.user.email]
    )