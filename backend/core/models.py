from django.db import models
class Entry(models.Model):
    KINDS=[(k,k.title()) for k in("star","deepsky","planet","mission","agency","history","event","learn")]
    name=models.CharField(max_length=120,unique=True)
    kind=models.CharField(max_length=10,choices=KINDS,db_index=True)
    date=models.DateField(null=True,blank=True)
    summary=models.TextField()
    source=models.URLField(blank=True)
    def __str__(self): return self.name
