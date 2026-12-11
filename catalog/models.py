from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey('Category', on_delete=models.PROTECT) # Cant delete a category if it has products associated with it
    tags = models.ManyToManyField('Tag', related_name='products', blank=True) # A product can have multiple tags, and a tag can be associated with multiple products

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    # Override default name for plural of category
    # Reference: https://docs.djangoproject.com/en/4.2/ref/models/options/#verbose-name-plural
    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Tag(models.Model):
    class Colour(models.TextChoices): #TextChoices defines a tuple of choices for the colour field, with a human-readable name and a machine-readable value
        RED = "red", "Red"
        ORANGE = "orange", "Orange"
        YELLOW = "yellow", "Yellow"
        GREEN = "green", "Green"
        TEAL = "teal", "Teal"
        BLUE = "blue", "Blue"
        PURPLE = "purple", "Purple"
        PINK = "pink", "Pink"
        GREY = "grey", "Grey"
        BROWN = "brown", "Brown"

    name = models.CharField(max_length=100, unique=True)
    colour = models.CharField(max_length=10, choices=Colour.choices, default=Colour.GREY)

    def __str__(self):
        return self.name