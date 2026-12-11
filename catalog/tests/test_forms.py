from django.test import TestCase
from catalog.models import Product, Category, Tag
from catalog.forms import FilterForm

# Create your tests here.
class FilterFormTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        category1 = Category.objects.create(name='Lighting')
        category2 = Category.objects.create(name='Wires')
        tag1 = Tag.objects.create(name='Heavy Duty', colour='green')
        tag2 = Tag.objects.create(name='Indoor', colour='red')

    def test_invalid_category_id(self):
        form_data = {
            'search': 'test',
            'categories': ['a'],
            'tags': []
        }
        form = FilterForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('categories', form.errors)

    def test_invalid_tag_id(self):
        form_data = {
            'search': 'test',
            'categories': [],
            'tags': ['aa']
        }
        form = FilterForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('tags', form.errors)

    def test_nonexistent_category_id(self):
        form_data = {
            'search': 'test',
            'categories': ["9999999"],
            'tags': []
        }
        form = FilterForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('categories', form.errors)

    def test_nonexistent_tag_id(self):
        form_data = {
            'search': 'test',
            'categories': [],
            'tags': ["9999999"]
        }
        form = FilterForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('tags', form.errors)

    def test_mixed_tag_ids(self):
        form_data = {
            'search': 'test',
            'categories': [],
            'tags': ["1", "aa"]
        }
        form = FilterForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('tags', form.errors)

    def test_valid_form(self):
        form_data = {
            'search': 'test',
            'categories': ["1"],
            'tags': ["1"]
        }
        form = FilterForm(data=form_data)
        self.assertTrue(form.is_valid())