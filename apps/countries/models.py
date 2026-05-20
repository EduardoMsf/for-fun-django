from django.db import models


class Country(models.Model):
    id = models.CharField(primary_key=True, max_length=10)
    name = models.CharField(max_length=255)

    class Meta:
        db_table = 'countries'
        verbose_name_plural = 'countries'

    def __str__(self):
        return self.name
