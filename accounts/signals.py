# accounts/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.contrib.auth import get_user_model

User = get_user_model()

@receiver(post_save, sender=User)
def send_approval_email(sender, instance, created, **kwargs):
    """
    Send an email when a student's account is approved by admin.
    """
    if not created:  # only when updating existing user
        if instance.is_active and instance.is_verified:
            subject = "Your Jamia Magazine account is approved 🎉"
            message = (
                f"Hello {instance.username},\n\n"
                "Good news! Your Jamia Magazine account has been approved. "
                "You can now log in and start posting.\n\n"
                "Best regards,\n"
                "Jamia Magazine Team"
            )
            send_mail(
                subject,
                message,
                None,  # uses DEFAULT_FROM_EMAIL
                [instance.email],
                fail_silently=True,
            )
