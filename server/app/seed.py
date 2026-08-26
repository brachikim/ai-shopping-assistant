from app.database import SessionLocal
from app.models import Product


products = [
    Product(
        name="Blue Denim Newborn Shorts",
        store="Demo Store",
        category="shorts",
        color="blue",
        size="newborn",
        material="denim",
        price=59.90,
        description="Short blue denim pants for newborns",
        image_url="https://example.com/images/blue-denim-shorts.jpg",
        product_url="https://example.com/products/blue-denim-shorts",
        in_stock=True,
    ),
    Product(
        name="Red Cotton Newborn Shirt",
        store="Demo Store",
        category="shirt",
        color="red",
        size="newborn",
        material="cotton",
        price=39.90,
        description="Short sleeve red cotton shirt for newborns",
        image_url="https://example.com/images/red-shirt.jpg",
        product_url="https://example.com/products/red-shirt",
        in_stock=True,
    ),
    Product(
        name="Black Men's Polo Shirt",
        store="Demo Fashion",
        category="shirt",
        color="black",
        size="L",
        material="cotton",
        price=89.90,
        description="Classic black polo shirt",
        image_url="https://example.com/images/black-polo.jpg",
        product_url="https://example.com/products/black-polo",
        in_stock=True,
    ),
    Product(
        name="Blue Women's Summer Dress",
        store="Demo Fashion",
        category="dress",
        color="blue",
        size="M",
        material="cotton",
        price=149.90,
        description="Light blue summer dress",
        image_url="https://example.com/images/blue-dress.jpg",
        product_url="https://example.com/products/blue-dress",
        in_stock=True,
    ),
    Product(
        name="Grey Children's Sweater",
        store="Demo Kids",
        category="sweater",
        color="grey",
        size="2Y",
        material="cotton",
        price=79.90,
        description="Soft grey sweater for children",
        image_url="https://example.com/images/grey-sweater.jpg",
        product_url="https://example.com/products/grey-sweater",
        in_stock=True,
    ),
]


def seed_products():
    db = SessionLocal()

    try:
        db.add_all(products)
        db.commit()
        print("Products inserted successfully")
    except Exception as error:
        db.rollback()
        print(f"Error inserting products: {error}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_products()