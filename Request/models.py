from django.db import models

class Request(models.Model):

    ACTION_CHOICES = [('DELETE', 'DELETE'), ('UPDATE', 'UPDATE'), ('CREATE', 'CREATE'), ('DISCOUNT', 'DISCOUNT')]
    STATUS_CHOICES = [('PENDIENTE', 'PENDIENTE'), ('VALIDADO', 'VALIDADO'), ('NEGADO', 'NEGADO')]

    requesteruser = models.IntegerField(db_column='requesterUser')  # Field name made lowercase
    justification = models.TextField(blank=True, null=True)
    targettable = models.CharField(db_column='targetTable', max_length=50)  # Field name made lowercase.
    target_id = models.IntegerField(db_column='target_id', blank=True, null=True)
    actiontype = models.CharField(db_column='actionType', max_length=10, choices=ACTION_CHOICES)  # Field name made lowercase.
    requestpayload = models.JSONField(db_column='requestPayload')  # Field name made lowercase.
    status = models.CharField(max_length=9, blank=True, null=True, choices = STATUS_CHOICES, default = "PENDIENTE")
    reviewedby = models.CharField(db_column='reviewedBy', max_length=50, blank=True, null=True)  # Field name made lowercase.
    adminresponse = models.TextField(db_column='adminResponse', blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now = True)
    username = models.CharField(db_column='userName', max_length=100, blank=True, null=True)  # Field name made lowercase.
    rol = models.CharField(max_length=100, blank=True, null=True)
    module = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'request'
