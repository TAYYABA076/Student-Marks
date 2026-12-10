
# Base Class
class Sender:
    def send(self, message):
        pass


# Email Sender
class EmailSender(Sender):
    def send(self, message):
        print("Email:", message)


# SMS Sender
class SMSSender(Sender):
    def send(self, message):
        print("SMS:", message)


# WhatsApp Sender
class WhatsAppSender(Sender):
    def send(self, message):
        print("WhatsApp:", message)


# Notification Service
class NotificationService:
    def __init__(self, sender):
        self.sender = sender

    def notify(self, message):
        self.sender.send(message)


# Main Program
print("Sending Notifications:\n")

service = NotificationService(EmailSender())
service.notify("Hello! This is an Email.")

service = NotificationService(SMSSender())
service.notify("Hello! This is an SMS.")

service = NotificationService(WhatsAppSender())
service.notify("Hello! This is a WhatsApp message.")
