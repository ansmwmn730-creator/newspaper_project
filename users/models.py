from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstracUser
from django.db import models

class CustomUser(AbstracUser) : 
	age = model.positiveIntegerField(null=True, blank=True)