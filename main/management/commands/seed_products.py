from django.core.management.base import BaseCommand
from main.models import Product

class Command(BaseCommand):
    help = 'Seed sample products'

    def handle(self, *args, **options):
        products = [
            # Куртки
            {"name": "Шкіряна куртка", "category": "Куртка", "price": 2199,
             "image": "https://images.prom.ua/3613774053_w1280_h640_kurtka-muzhskaya-kozhanaya.jpg"},
            {"name": "Куртка демісезонна", "category": "Куртка", "price": 1599,
             "image": "https://static.zara.net/assets/public/c3f7/78c7/bbe44ccea9a1/c67d7434e976/03411510800-p/03411510800-p.jpg?ts=1758886624310&w=352&f=auto"},
            {"name": "Спортивна куртка", "category": "Куртка", "price": 1399,
             "image": "https://ir.ozone.ru/s3/multimedia-5/c600/6804992957.jpg"},
            # Джинси
            {"name": "Джинси Slim Fit", "category": "Джинси", "price": 1499,
             "image": "https://static.zara.net/assets/public/f09b/8ef1/89c844e3855d/05db85f472a5/00774452712-a1/00774452712-a1.jpg"},
            {"name": "Джинси Regular Fit", "category": "Джинси", "price": 1399,
             "image": "https://content.rozetka.com.ua/goods/images/big/507868980.jpg"},
            {"name": "Джинси Skinny", "category": "Джинси", "price": 1599,
             "image": "https://images.prom.ua/1612766566_w640_h640_dzhinsy-muzhskie-chernye.jpg"},
            # Футболки
            {"name": "Футболка з принтом", "category": "Футболка", "price": 499,
             "image": "https://static.zara.net/assets/public/efbd/da23/c2174334a57e/7451cbb55a88/05644366401-a1/05644366401-a1.jpg?ts=1755013707070&w=352&f=auto"},
            {"name": "Біла базова футболка", "category": "Футболка", "price": 399,
             "image": "https://static.zara.net/assets/public/3bed/7796/17ab43058421/e7fc1563b60c/04231416250-a1/04231416250-a1.jpg?ts=1740568282292&w=352&f=auto"},
            {"name": "Чорна футболка оверсайз", "category": "Футболка", "price": 449,
             "image": "https://main-cdn.sbermegamarket.ru/big1/hlr-system/124/575/773/810/722/0/100060883677b0.jpg"},
            # Взуття
            {"name": "Кросівки Sport", "category": "Взуття", "price": 2599,
             "image": "https://image-thumbs.shafastatic.net/2185591882_310_430"},
            {"name": "Кросівки Замшеві", "category": "Взуття", "price": 3000,
             "image": "https://images.zakupka.com/i3/firms/27/10720/10720386/cholovichi-shkiryani-krosivki-zara_2b66b0a7e1e0685_500x500.webp.jpg"},
            {"name": "Кросівки Sport+", "category": "Взуття", "price": 3400,
             "image": "https://ireland.apollo.olxcdn.com/v1/files/wsckmcv9qwse-UA/image"},
             ]
        for p in products:
            Product.objects.get_or_create(
                name=p["name"],
                defaults={
                    "category": p["category"],
                    "price": p["price"],
                    "image": p["image"]
                }
            )

        self.stdout.write(self.style.SUCCESS('✅ Products seeded successfully!'))

