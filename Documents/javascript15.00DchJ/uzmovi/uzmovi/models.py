from django.db import models

class Story(models.Model):
    img = models.ImageField(upload_to="story")
    story_nom = models.CharField(max_length=100)
    
    
    def __str__(self):
        return self.story_nom
    
    
class Main_banner(models.Model):
    img = models.ImageField(upload_to="banner")
    banner_nom = models.CharField(max_length=100)
    bannner_tavsifi = models.TextField()
    
    def __str__(self):
        return self.banner_nom



class Categoriya(models.Model):
    kino_categoriyasi = models.CharField(max_length=100)
    def __str__(self):
        return self.kino_categoriyasi

class Janri(models.Model):
    janri = models.CharField(max_length=100)
    
    def __str__(self):
        return self.janri
class Yili(models.Model):
    yil = models.CharField(max_length=100)
    
    def __str__(self):
        return self.yil
    
class Mamlakati(models.Model):
    mamlakat = models.CharField(max_length=100)
    
    def __str__(self):
        return self.mamlakat
    
    

class Movies(models.Model):
    kino_rasmi = models.ImageField(upload_to="kino")
    kino_nomi = models.CharField(max_length=100)
    kino_haqida_qisqacha = models.TextField()
    janri = models.ForeignKey(Janri, on_delete=models.CASCADE)
    yil = models.ForeignKey(Yili, on_delete=models.CASCADE)
    mamlakat = models.ForeignKey(Mamlakati, on_delete=models.CASCADE)
    kino_categoriyasi = models.ForeignKey(Categoriya, on_delete=models.CASCADE)
    
    main_rejissor1 = models.ImageField(upload_to="rejissor", null=True)
    main_rejissor2 = models.ImageField(upload_to="rejissor", null=True)
    akttyor1 = models.ImageField(upload_to="akttyor", null=True)
    akttyor2 = models.ImageField(upload_to="akttyor", null=True)
    def __str__(self):
        return self.kino_nomi
