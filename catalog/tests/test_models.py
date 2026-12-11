from django.test import TestCase
from catalog.models import Product, Category, Tag

# Create your tests here.
class ProductModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Set up non-modified objects used by all test methods
        category = Category.objects.create(name='Electronics')
        tag1 = Tag.objects.create(name='New', colour='green')
        tag2 = Tag.objects.create(name='Sale', colour='red')
        product = Product.objects.create(
            name='Smartphone',
            description='A high-end smartphone with a great camera.',
            price=999.99,
            category=category
        )
        product.tags.set([tag1, tag2])

    def test_product_str(self):
        product = Product.objects.get(id=1)
        self.assertEqual(str(product), 'Smartphone')

    def test_category_str(self):
        category = Category.objects.get(id=1)
        self.assertEqual(str(category), 'Electronics')

    def test_tag_str(self):
        tag = Tag.objects.get(id=1)
        self.assertEqual(str(tag), 'New')

class CategoryModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        Category.objects.create(name='Books')

    def test_category_str(self):
        category = Category.objects.get(id=1)
        self.assertEqual(str(category), 'Books')

    def test_category_unique_name(self):
        with self.assertRaises(Exception):
            Category.objects.create(name='Books')  # This should raise an IntegrityError due to unique constraint

class TagModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        Tag.objects.create(name='Featured', colour='blue')

    def test_tag_str(self):
        tag = Tag.objects.get(id=1)
        self.assertEqual(str(tag), 'Featured')

    def test_tag_unique_name(self):
        with self.assertRaises(Exception):
            Tag.objects.create(name='Featured', colour='red')  # This should raise an IntegrityError due to unique constraint

class ProductTagRelationshipTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name='Appliances')

        cls.tag = Tag.objects.create(
            name='Energy Star',
            colour='green'
        )

        cls.product = Product.objects.create(
            name='Refrigerator',
            description='A large refrigerator with a freezer compartment.',
            price=1200.00,
            category=cls.category
        )

        cls.product.tags.set([cls.tag])

    def test_duplicate_tag_relationship(self):
        self.assertEqual(self.product.tags.count(), 1)

        self.product.tags.add(self.tag) # Attempt to add the same tag again
        self.assertEqual(self.product.tags.count(), 1)