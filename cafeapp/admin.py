from django.contrib import admin
from .models import CafeBookData, PaymentData, BillData, FeedbackData

class AdminCafeBookData(admin.ModelAdmin):
    list_display = ['id', 'fullname', 'mobile', 'persion',  'bookdate', 'booktime', 'timestap']

admin.site.register(CafeBookData, AdminCafeBookData)

class AdminPaymentData(admin.ModelAdmin):
    list_display = ['id', 'fullname', 'email', 'address', 'city', 'state', 'zipcode', 'nameascard', 'date', 'time', 'timestap']

admin.site.register(PaymentData, AdminPaymentData)

class AdminBillData(admin.ModelAdmin):
    list_display = ['id', 'bill', 'table', 'customer', 'mobile', 'address', 'cheakindate', 'cheakintime', 'cheakouttime', 'decription', 'totalamount', 'gstamount', 'netamount', 'timestap']

admin.site.register(BillData, AdminBillData)


class AdminFeedbackData(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'feedback', 'timestap']

admin.site.register(FeedbackData, AdminFeedbackData)
