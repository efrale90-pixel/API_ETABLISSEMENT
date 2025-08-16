from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Transaction, Paiement, Inscription, Document, Evaluation

admin.site.register(Transaction)
admin.site.register(Paiement)
admin.site.register(Inscription)
admin.site.register(Document)
admin.site.register(Evaluation)