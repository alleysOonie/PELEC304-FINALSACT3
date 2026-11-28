
from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = 'Add 20 Keshi and NIKI vinyl products'

    def handle(self, *args, **kwargs):

        products = [
            # KESHI VINYL ALBUMS
            {
                "name": "GABRIEL Vinyl Album",
                "artist": "Keshi",
                "description": "Keshi's debut studio album featuring LIMBO, UNDERSTAND, and more.",
                "category": "Vinyl Records",
                "price": 1899.00,
                "stock": 15,
                "image": ""
            },
            {
                "name": "Requiem Vinyl Album",
                "artist": "Keshi",
                "description": "Keshi's second studio album Requiem.",
                "category": "Vinyl Records",
                "price": 1999.00,
                "stock": 12,
                "image": ""
            },
            {
                "name": "GABRIEL Deluxe Vinyl",
                "artist": "Keshi",
                "description": "Special edition GABRIEL vinyl album.",
                "category": "Vinyl Records",
                "price": 2199.00,
                "stock": 10,
                "image": ""
            },
            {
                "name": "GABRIEL Limited Edition Vinyl",
                "artist": "Keshi",
                "description": "Limited edition collector's GABRIEL record.",
                "category": "Vinyl Records",
                "price": 2499.00,
                "stock": 8,
                "image": ""
            },
            {
                "name": "Requiem Limited Edition Vinyl",
                "artist": "Keshi",
                "description": "Collector's edition Requiem vinyl.",
                "category": "Vinyl Records",
                "price": 2399.00,
                "stock": 7,
                "image": ""
            },
            {
                "name": "GABRIEL Black Vinyl",
                "artist": "Keshi",
                "description": "Classic black vinyl pressing of GABRIEL.",
                "category": "Vinyl Records",
                "price": 1899.00,
                "stock": 14,
                "image": ""
            },
            {
                "name": "GABRIEL Colored Vinyl",
                "artist": "Keshi",
                "description": "Colored vinyl collector's edition of GABRIEL.",
                "category": "Vinyl Records",
                "price": 2299.00,
                "stock": 9,
                "image": ""
            },
            {
                "name": "Requiem Black Vinyl",
                "artist": "Keshi",
                "description": "Black vinyl pressing of Requiem.",
                "category": "Vinyl Records",
                "price": 1999.00,
                "stock": 11,
                "image": ""
            },
            {
                "name": "GABRIEL Collector's Edition",
                "artist": "Keshi",
                "description": "Collector's vinyl package of GABRIEL.",
                "category": "Vinyl Records",
                "price": 2599.00,
                "stock": 5,
                "image": ""
            },
            {
                "name": "Requiem Collector's Edition",
                "artist": "Keshi",
                "description": "Special collector's vinyl package of Requiem.",
                "category": "Vinyl Records",
                "price": 2699.00,
                "stock": 6,
                "image": ""
            },

            # NIKI VINYL ALBUMS
            {
                "name": "Nicole Vinyl Album",
                "artist": "NIKI",
                "description": "NIKI's second studio album Nicole.",
                "category": "Vinyl Records",
                "price": 1999.00,
                "stock": 15,
                "image": ""
            },
            {
                "name": "Moonchild Vinyl Album",
                "artist": "NIKI",
                "description": "NIKI's debut studio album Moonchild.",
                "category": "Vinyl Records",
                "price": 1899.00,
                "stock": 12,
                "image": ""
            },
            {
                "name": "Buzz Vinyl Album",
                "artist": "NIKI",
                "description": "NIKI's third studio album Buzz.",
                "category": "Vinyl Records",
                "price": 2099.00,
                "stock": 10,
                "image": ""
            },
            {
                "name": "Nicole Limited Edition Vinyl",
                "artist": "NIKI",
                "description": "Limited edition pressing of Nicole.",
                "category": "Vinyl Records",
                "price": 2399.00,
                "stock": 8,
                "image": ""
            },
            {
                "name": "Moonchild Colored Vinyl",
                "artist": "NIKI",
                "description": "Colored vinyl edition of Moonchild.",
                "category": "Vinyl Records",
                "price": 2199.00,
                "stock": 9,
                "image": ""
            },
            {
                "name": "Buzz Limited Edition Vinyl",
                "artist": "NIKI",
                "description": "Limited edition collector's Buzz vinyl.",
                "category": "Vinyl Records",
                "price": 2499.00,
                "stock": 7,
                "image": ""
            },
            {
                "name": "Nicole Black Vinyl",
                "artist": "NIKI",
                "description": "Classic black vinyl pressing of Nicole.",
                "category": "Vinyl Records",
                "price": 1999.00,
                "stock": 13,
                "image": ""
            },
            {
                "name": "Buzz Black Vinyl",
                "artist": "NIKI",
                "description": "Black vinyl pressing of Buzz.",
                "category": "Vinyl Records",
                "price": 2099.00,
                "stock": 11,
                "image": ""
            },
            {
                "name": "Moonchild Collector's Edition",
                "artist": "NIKI",
                "description": "Collector's edition vinyl of Moonchild.",
                "category": "Vinyl Records",
                "price": 2299.00,
                "stock": 6,
                "image": ""
            },
            {
                "name": "Nicole Collector's Edition",
                "artist": "NIKI",
                "description": "Special collector's vinyl package of Nicole.",
                "category": "Vinyl Records",
                "price": 2599.00,
                "stock": 5,
                "image": ""
            },
        ]

        for item in products:
            Product.objects.update_or_create(
                name=item["name"],
                artist=item["artist"],
                defaults=item
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully added {len(products)} Keshi and NIKI vinyl products!'
            )
        )
