from django.db import models

class CafeBookData(models.Model):
    fullname = models.CharField(max_length=50)
    mobile = models.BigIntegerField()
    persion = models.IntegerField()
    bookdate = models.DateField()
    booktime = models.TimeField()
    timestap = models.DateTimeField(auto_now_add=True, blank=True)

    def __str__(self):
        return 'Cafe Book From' + self.name

class FeedbackData(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    feedback = models.TextField()
    timestap = models.DateTimeField(auto_now_add=True, blank=True)

    def __str__(self):
        return 'Feedback From' + self.name

class PaymentData(models.Model):
    fullname = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    zipcode = models.IntegerField()
    nameascard = models.CharField(max_length=50)
    date = models.DateField()
    time = models.TimeField()
    timestap = models.DateTimeField(auto_now_add=True, blank=True)

class BillData(models.Model):
    bill = models.IntegerField()
    table = models.IntegerField()
    customer = models.CharField(max_length=50)
    mobile = models.BigIntegerField()
    address = models.CharField(max_length=100)
    cheakindate = models.DateField()
    cheakintime = models.TimeField()
    cheakouttime = models.TimeField()
    decription = models.CharField(max_length=50)
    # quntity = models.IntegerField()
    # rate = models.IntegerField()
    # amount = models.IntegerField()
    totalamount = models.IntegerField()
    gstamount = models.IntegerField()
    netamount = models.IntegerField()
    timestap = models.DateTimeField(auto_now_add=True, blank=True)

    def __str__(self):
        return 'Bill From' + self.name
