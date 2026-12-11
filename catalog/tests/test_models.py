from django.test import TestCase
from catalog.models import Product, Category, Tag

# Create your tests here.
class ProductModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        category = Category.objects.create(name='Lighting')
        tag1 = Tag.objects.create(name='Heavy Duty', colour='green')
        tag2 = Tag.objects.create(name='Indoor', colour='red')
        product = Product.objects.create(
            name='LED bulb',
            description='A high-end LED bulb with a great light output.',
            price=34.99,
            category=category
        )
        product.tags.set([tag1, tag2])

    def test_product_str(self):
        product = Product.objects.get(id=1)
        self.assertEqual(str(product), 'LED bulb')

    def test_category_str(self):
        category = Category.objects.get(id=1)
        self.assertEqual(str(category), 'Lighting')

    def test_tag_str(self):
        tag = Tag.objects.get(id=1)
        self.assertEqual(str(tag), 'Heavy Duty')

class CategoryModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        Category.objects.create(name='Indoor')

    def test_category_str(self):
        category = Category.objects.get(id=1)
        self.assertEqual(str(category), 'Indoor')


class TagModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        Tag.objects.create(name='Featured', colour='blue')

    def test_tag_str(self):
        tag = Tag.objects.get(id=1)
        self.assertEqual(str(tag), 'Featured')

class ProductTagRelationshipTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name='Lighting')

        cls.tag = Tag.objects.create(
            name='LED',
            colour='green'
        )

        cls.product = Product.objects.create(
            name='`LED bulb`',
            description='A high-end LED bulb with a great light output.',
            price=34.99,
            category=cls.category
        )

        cls.product.tags.set([cls.tag])

    def test_duplicate_tag_relationship(self):
        self.assertEqual(self.product.tags.count(), 1)

        self.product.tags.add(self.tag) # Attempt to add the same tag again
        self.assertEqual(self.product.tags.count(), 1)