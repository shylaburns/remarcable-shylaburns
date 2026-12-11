from django.test import TestCase
from catalog.models import Product, Category, Tag

# Create your tests here.
class CatalogViewTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        category1 = Category.objects.create(name='Lighting')
        category2 = Category.objects.create(name='Wires')
        tag1 = Tag.objects.create(name='Heavy Duty', colour='green')
        tag2 = Tag.objects.create(name='Indoor', colour='red')

        product1 = Product.objects.create(
            name='LED bulb',
            description='A high-end LED bulb with a great light output.',
            price=34.99,
            category=category1
        )
        product1.tags.set([tag1, tag2])

        product2 = Product.objects.create(
            name='Extension cord',
            description='A durable extension cord for indoor use.',
            price=19.99,
            category=category2
        )
        product2.tags.set([tag2])

    def test_match_search_filtering(self):
        response = self.client.get('/catalog/', {'search': 'LED'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'LED bulb')
        self.assertNotContains(response, 'Extension cord')

    def test_no_match_search_filtering(self):
        response = self.client.get('/catalog/', {'search': 'outdoor'})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['latest_products'].exists())
        self.assertContains(response, 'Uh Oh! No products found.')

    def test_invalid_tag_id_filtering(self):
        response = self.client.get('/catalog/', {'tags': ['aa']})
        self.assertEqual(response.status_code, 200)
        self.assertIn('tags', response.context['form'].errors)
        self.assertNotContains(response, "No products found.")
        self.assertContains(response, '“aa” is not a valid value')
