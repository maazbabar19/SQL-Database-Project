import sqlite3
import random
from datetime import datetime, timedelta

random.seed(55)

# ============================================================================
# REFERENCE DATA
# ============================================================================

FIRST_NAMES_MALE = [
    "Oliver", "George", "Arthur", "Noah", "Muhammad", "Leo", "Oscar",
    "Harry", "Jack", "Henry", "Charlie", "Thomas", "James", "William",
    "Daniel", "Ethan", "Lucas", "Matthew", "Samuel", "Joseph",
    "David", "Benjamin", "Ryan", "Liam", "Dylan", "Nathan", "Connor",
    "Callum", "Mohammed", "Ali", "Hassan", "Raj", "Vikram", "Chen",
    "Wei", "Patrick", "Sean", "Rory", "Finn", "Declan"
]

FIRST_NAMES_FEMALE = [
    "Olivia", "Amelia", "Isla", "Ava", "Ivy", "Freya", "Lily",
    "Florence", "Mia", "Sophie", "Ella", "Grace", "Phoebe", "Emily",
    "Scarlett", "Charlotte", "Jessica", "Hannah", "Lucy", "Eleanor",
    "Ruby", "Alice", "Isabelle", "Daisy", "Fatima", "Aisha", "Priya",
    "Ananya", "Mei", "Niamh", "Zara", "Layla", "Maryam", "Emma",
    "Sarah", "Rachel", "Laura", "Victoria", "Elizabeth", "Margaret"
]

LAST_NAMES = [
    "Smith", "Jones", "Williams", "Taylor", "Brown", "Davies", "Evans",
    "Wilson", "Thomas", "Roberts", "Johnson", "Lewis", "Walker",
    "Wood", "Thompson", "White", "Watson", "Jackson", "Wright", "Green",
    "Harris", "Cooper", "King", "Lee", "Martin", "Clarke", "Morgan",
    "Hughes", "Edwards", "Hill", "Moore", "Clark", "Harrison",
    "Patel", "Khan", "Singh", "Ahmed", "Ali", "Hussain", "Chen",
    "Wang", "Li", "O'Brien", "Murphy", "Kelly", "Kowalski", "Nowak",
    "Scott", "Young", "Morris", "Hall", "Ward", "Turner", "Carter"
]

GENDERS = ["Male", "Female", "Non-binary", "Prefer not to say"]
GENDER_WEIGHTS = [47, 48, 3, 2]

UK_REGIONS = [
    "London", "South East", "South West", "East of England",
    "West Midlands", "East Midlands", "Yorkshire", "North West",
    "North East", "Wales", "Scotland", "Northern Ireland"
]
REGION_WEIGHTS = [18, 14, 9, 10, 9, 7, 9, 11, 4, 5, 8, 3]

CUSTOMER_TIERS = ["Bronze", "Silver", "Gold", "Platinum"]
TIER_WEIGHTS = [45, 30, 18, 7]

# Product categories and subcategories
PRODUCT_CATEGORIES = {
    "Electronics": [
        ("Wireless Bluetooth Headphones", "SoundWave", 29.99, 149.99, 0.25),
        ("USB-C Charging Cable 2m", "TechLink", 4.99, 14.99, 0.05),
        ("Portable Power Bank 20000mAh", "ChargeMax", 19.99, 49.99, 0.35),
        ("Smart LED Desk Lamp", "BrightHome", 24.99, 79.99, 1.2),
        ("Wireless Mouse Ergonomic", "ClickPro", 9.99, 39.99, 0.15),
        ("Bluetooth Speaker Waterproof", "SoundWave", 19.99, 89.99, 0.45),
        ("Laptop Stand Adjustable", "DeskMate", 14.99, 44.99, 1.5),
        ("Webcam HD 1080p", "VisionTech", 24.99, 69.99, 0.2),
        ("Mechanical Keyboard RGB", "ClickPro", 39.99, 129.99, 0.8),
        ("Noise Cancelling Earbuds", "SoundWave", 49.99, 199.99, 0.1)
    ],
    "Home & Garden": [
        ("Stainless Steel Water Bottle 750ml", "EcoLife", 7.99, 24.99, 0.3),
        ("Bamboo Chopping Board Set", "KitchenCraft", 12.99, 34.99, 1.0),
        ("LED Fairy Lights 10m", "BrightHome", 5.99, 16.99, 0.15),
        ("Cotton Bath Towel Set", "HomeComfort", 14.99, 39.99, 1.2),
        ("Indoor Plant Pot Ceramic", "GreenThumb", 8.99, 29.99, 0.8),
        ("Scented Candle Gift Set", "AromaBliss", 9.99, 27.99, 0.6),
        ("Non-Stick Frying Pan 28cm", "KitchenCraft", 12.99, 44.99, 0.9),
        ("Memory Foam Pillow", "HomeComfort", 19.99, 54.99, 0.7),
        ("Garden Tool Set 5-piece", "GreenThumb", 15.99, 39.99, 2.0),
        ("Insulated Lunch Bag", "EcoLife", 8.99, 22.99, 0.25)
    ],
    "Clothing": [
        ("Cotton T-Shirt Classic Fit", "UrbanWear", 8.99, 24.99, 0.2),
        ("Waterproof Running Jacket", "ActiveFit", 29.99, 89.99, 0.4),
        ("Merino Wool Socks 3-pack", "ComfortStep", 9.99, 19.99, 0.15),
        ("Slim Fit Chinos", "UrbanWear", 19.99, 49.99, 0.5),
        ("Fleece Zip Hoodie", "ActiveFit", 24.99, 59.99, 0.6),
        ("Leather Belt Genuine", "ClassicStyle", 14.99, 39.99, 0.2),
        ("Thermal Base Layer Top", "ActiveFit", 12.99, 34.99, 0.25),
        ("Canvas Trainers Unisex", "ComfortStep", 19.99, 54.99, 0.7),
        ("Denim Jacket Classic", "UrbanWear", 34.99, 79.99, 0.9),
        ("Silk Scarf Patterned", "ClassicStyle", 12.99, 44.99, 0.1)
    ],
    "Books & Media": [
        ("Bestseller Fiction Paperback", "PageTurner", 3.99, 9.99, 0.3),
        ("Cookbook Healthy Meals", "PageTurner", 8.99, 24.99, 0.8),
        ("Self-Help Mindfulness Guide", "WellRead", 5.99, 14.99, 0.25),
        ("Children Illustrated Stories", "PageTurner", 4.99, 12.99, 0.4),
        ("Biography Autobiography", "WellRead", 6.99, 19.99, 0.35),
        ("Science Fiction Collection", "PageTurner", 7.99, 16.99, 0.5),
        ("History Documentary DVD", "MediaVault", 4.99, 14.99, 0.1),
        ("Language Learning Pack", "WellRead", 12.99, 34.99, 0.6),
        ("Art Photography Book", "MediaVault", 14.99, 39.99, 1.2),
        ("Puzzle Book Collection", "PageTurner", 3.99, 8.99, 0.3)
    ],
    "Health & Beauty": [
        ("Organic Face Moisturiser 50ml", "PureSkin", 9.99, 29.99, 0.15),
        ("Vitamin D Supplements 180ct", "VitaHealth", 6.99, 16.99, 0.1),
        ("Electric Toothbrush Rechargeable", "SmileCare", 19.99, 69.99, 0.3),
        ("Natural Shampoo Bar", "PureSkin", 4.99, 12.99, 0.1),
        ("Yoga Mat Non-Slip 6mm", "ActiveFit", 12.99, 34.99, 1.5),
        ("First Aid Kit Comprehensive", "VitaHealth", 9.99, 24.99, 0.5),
        ("Hair Dryer Ionic 2200W", "StylePro", 19.99, 59.99, 0.7),
        ("Essential Oils Diffuser Set", "AromaBliss", 14.99, 39.99, 0.4),
        ("Resistance Bands Set 5-pack", "ActiveFit", 7.99, 19.99, 0.2),
        ("SPF50 Sunscreen 200ml", "PureSkin", 5.99, 14.99, 0.25)
    ],
    "Sports & Outdoors": [
        ("Hiking Backpack 40L", "TrailBlazer", 29.99, 79.99, 1.2),
        ("Camping Headtorch LED", "TrailBlazer", 8.99, 24.99, 0.15),
        ("Football Size 5 Match Ball", "SportKing", 9.99, 29.99, 0.45),
        ("Cycling Gloves Padded", "PedalPro", 7.99, 19.99, 0.1),
        ("Swim Goggles Anti-Fog", "AquaFit", 5.99, 16.99, 0.08),
        ("Tennis Racket Lightweight", "SportKing", 24.99, 69.99, 0.3),
        ("Running Armband Phone Holder", "ActiveFit", 6.99, 14.99, 0.05),
        ("Camping Sleeping Bag 3-Season", "TrailBlazer", 24.99, 64.99, 1.8),
        ("Dumbbell Set Adjustable 20kg", "FitPro", 39.99, 99.99, 20.0),
        ("Skipping Rope Speed", "FitPro", 4.99, 12.99, 0.15)
    ]
}

BRANDS = list(set(
    product[1]
    for products in PRODUCT_CATEGORIES.values()
    for product in products
))

PAYMENT_METHODS = [
    "Credit Card", "Debit Card", "PayPal", "Apple Pay",
    "Google Pay", "Klarna", "Bank Transfer"
]
PAYMENT_WEIGHTS = [30, 25, 20, 10, 8, 5, 2]

DELIVERY_STATUSES = [
    "Delivered", "In Transit", "Out for Delivery",
    "Processing", "Returned", "Cancelled"
]
DELIVERY_STATUS_WEIGHTS = [60, 12, 5, 8, 10, 5]

PRIORITY_LEVELS = ["Standard", "Express", "Next-Day", "Same-Day"]
PRIORITY_WEIGHTS = [50, 25, 18, 7]

PRODUCT_CONDITIONS = ["New", "Refurbished", "Used"]
CONDITION_WEIGHTS = [80, 15, 5]

DELIVERY_FEES = {
    "Standard": (0.0, 4.99),
    "Express": (4.99, 7.99),
    "Next-Day": (5.99, 9.99),
    "Same-Day": (8.99, 14.99)
}


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_customer_dob():
    """Generate DOB for online shopper (age 18-80)."""
    today = datetime(2026, 2, 1)
    age_group = random.choices(
        ["young", "adult", "middle", "senior"],
        weights=[25, 35, 25, 15], k=1)[0]
    if age_group == "young":
        age_days = random.randint(18 * 365, 29 * 365)
    elif age_group == "adult":
        age_days = random.randint(30 * 365, 45 * 365)
    elif age_group == "middle":
        age_days = random.randint(46 * 365, 64 * 365)
    else:
        age_days = random.randint(65 * 365, 80 * 365)
    return (today - timedelta(days=age_days)).strftime("%Y-%m-%d")


def generate_registration_date():
    """Generate customer registration date (2018-2026)."""
    start = datetime(2018, 1, 1)
    days_range = (datetime(2026, 1, 31) - start).days
    return (start + timedelta(days=random.randint(0, days_range))
            ).strftime("%Y-%m-%d")


def generate_order_date(reg_date_str):
    """Generate order date after registration date."""
    reg_date = datetime.strptime(reg_date_str, "%Y-%m-%d")
    max_end = datetime(2026, 1, 31)
    days_after = (max_end - reg_date).days
    if days_after <= 0:
        days_after = 1
    return (reg_date + timedelta(days=random.randint(0, days_after))
            ).strftime("%Y-%m-%d")


def generate_delivery_date(order_date_str, priority):
    """Generate delivery date based on priority level."""
    order_date = datetime.strptime(order_date_str, "%Y-%m-%d")
    delivery_days = {
        "Same-Day": 0,
        "Next-Day": 1,
        "Express": random.randint(2, 4),
        "Standard": random.randint(3, 10)
    }
    days = delivery_days.get(priority, random.randint(3, 10))
    return (order_date + timedelta(days=days)).strftime("%Y-%m-%d")


def generate_product_price(min_price, max_price, condition):
    """Generate price adjusted for condition (RATIO data)."""
    base = round(random.triangular(min_price, max_price,
                                    (min_price + max_price) / 2.5), 2)
    if condition == "Refurbished":
        base = round(base * random.uniform(0.6, 0.8), 2)
    elif condition == "Used":
        base = round(base * random.uniform(0.3, 0.6), 2)
    return base


def calculate_total_spent(cursor, customer_id):
    """Calculate total amount spent by customer (RATIO data)."""
    cursor.execute("""
        SELECT COALESCE(SUM(oi.quantity * oi.unit_price_gbp), 0)
        FROM order_items oi
        JOIN orders o ON oi.order_id = o.order_id
        WHERE o.customer_id = ?
    """, (customer_id,))
    return round(cursor.fetchone()[0], 2)


# ============================================================================
# DATABASE CREATION
# ============================================================================

def create_database(db_path="uk_retail.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    print("Creating tables...")

    # TABLE: customers (1200+ rows)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name      TEXT    NOT NULL,
            last_name       TEXT    NOT NULL,
            date_of_birth   TEXT    NOT NULL,              -- INTERVAL
            gender          TEXT    NOT NULL,              -- NOMINAL
            email_domain    TEXT    NOT NULL,              -- NOMINAL
            region          TEXT    NOT NULL,              -- NOMINAL
            date_registered TEXT    NOT NULL,              -- INTERVAL
            customer_tier   TEXT    NOT NULL               -- ORDINAL
                            CHECK(customer_tier IN
                            ('Bronze','Silver','Gold','Platinum')),
            total_spent_gbp REAL   NOT NULL DEFAULT 0     -- RATIO
                            CHECK(total_spent_gbp >= 0)
        );
    """)

    # TABLE: products
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name    TEXT    NOT NULL,
            category        TEXT    NOT NULL,              -- NOMINAL
            brand           TEXT    NOT NULL,              -- NOMINAL
            base_price_gbp  REAL   NOT NULL                -- RATIO
                            CHECK(base_price_gbp > 0),
            weight_kg       REAL   NOT NULL                -- RATIO
                            CHECK(weight_kg > 0),
            stock_quantity  INTEGER NOT NULL               -- RATIO
                            CHECK(stock_quantity >= 0),
            product_condition TEXT  NOT NULL               -- ORDINAL
                            CHECK(product_condition IN
                            ('New','Refurbished','Used')),
            date_added      TEXT   NOT NULL                -- INTERVAL
        );
    """)

    # TABLE: orders
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id        INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id     INTEGER NOT NULL,              -- FK
            order_date      TEXT    NOT NULL,              -- INTERVAL
            payment_method  TEXT    NOT NULL,              -- NOMINAL
            delivery_status TEXT    NOT NULL               -- NOMINAL
                            CHECK(delivery_status IN
                            ('Delivered','In Transit','Out for Delivery',
                             'Processing','Returned','Cancelled')),
            priority_level  TEXT    NOT NULL               -- ORDINAL
                            CHECK(priority_level IN
                            ('Standard','Express','Next-Day','Same-Day')),
            delivery_fee_gbp REAL  NOT NULL               -- RATIO
                            CHECK(delivery_fee_gbp >= 0),
            delivery_date   TEXT,                          -- INTERVAL (nullable)
            discount_percent REAL  NOT NULL DEFAULT 0      -- RATIO
                            CHECK(discount_percent BETWEEN 0 AND 100),
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: order_items (links orders to products)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            item_id         INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id        INTEGER NOT NULL,              -- FK
            product_id      INTEGER NOT NULL,              -- FK
            quantity        INTEGER NOT NULL               -- RATIO
                            CHECK(quantity > 0),
            unit_price_gbp  REAL   NOT NULL                -- RATIO
                            CHECK(unit_price_gbp > 0),
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(product_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: reviews
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            review_id       INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id      INTEGER NOT NULL,              -- FK
            customer_id     INTEGER NOT NULL,              -- FK
            star_rating     INTEGER NOT NULL               -- ORDINAL
                            CHECK(star_rating BETWEEN 1 AND 5),
            review_date     TEXT    NOT NULL,              -- INTERVAL
            review_title    TEXT,
            review_text     TEXT,
            verified_purchase INTEGER NOT NULL DEFAULT 1   -- NOMINAL (boolean)
                            CHECK(verified_purchase IN (0, 1)),
            helpfulness_score INTEGER                      -- ORDINAL
                            CHECK(helpfulness_score BETWEEN 0 AND 100),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: wishlists (COMPOUND KEY)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS wishlists (
            customer_id     INTEGER NOT NULL,              -- FK
            product_id      INTEGER NOT NULL,              -- FK
            date_added      TEXT    NOT NULL,              -- INTERVAL
            priority_rank   INTEGER NOT NULL               -- ORDINAL
                            CHECK(priority_rank BETWEEN 1 AND 10),
            price_alert_gbp REAL                           -- RATIO (nullable)
                            CHECK(price_alert_gbp IS NULL
                                  OR price_alert_gbp > 0),
            PRIMARY KEY (customer_id, product_id),         -- COMPOUND KEY
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(product_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    print("Inserting data...")

    # --- Insert Products ---
    print("  Inserting products...")
    product_list = []
    for category, products in PRODUCT_CATEGORIES.items():
        for prod_name, brand, min_p, max_p, weight in products:
            condition = random.choices(
                PRODUCT_CONDITIONS, weights=CONDITION_WEIGHTS, k=1)[0]
            price = generate_product_price(min_p, max_p, condition)
            stock = random.randint(0, 500)
            date_added = (datetime(2018, 1, 1) +
                          timedelta(days=random.randint(0, 2900))
                          ).strftime("%Y-%m-%d")

            cursor.execute("""
                INSERT INTO products (product_name, category, brand,
                base_price_gbp, weight_kg, stock_quantity,
                product_condition, date_added)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (prod_name, category, brand, price, weight,
                  stock, condition, date_added))
            product_list.append(cursor.lastrowid)

    product_ids = product_list

    # --- Insert Customers (1200) ---
    print("  Inserting 1200 customers...")
    num_customers = 1200
    EMAIL_DOMAINS = [
        "gmail.com", "yahoo.co.uk", "outlook.com", "hotmail.co.uk",
        "icloud.com", "protonmail.com", "btinternet.com", "sky.com",
        "aol.com", "live.co.uk"
    ]
    EMAIL_DOMAIN_WEIGHTS = [35, 12, 18, 8, 10, 4, 5, 4, 2, 2]

    customer_reg_dates = {}

    for i in range(num_customers):
        gender = random.choices(GENDERS, weights=GENDER_WEIGHTS, k=1)[0]
        if gender == "Male":
            first_name = random.choice(FIRST_NAMES_MALE)
        elif gender == "Female":
            first_name = random.choice(FIRST_NAMES_FEMALE)
        else:
            first_name = random.choice(
                FIRST_NAMES_MALE + FIRST_NAMES_FEMALE)

        last_name = random.choice(LAST_NAMES)
        dob = generate_customer_dob()
        email_domain = random.choices(
            EMAIL_DOMAINS, weights=EMAIL_DOMAIN_WEIGHTS, k=1)[0]
        region = random.choices(
            UK_REGIONS, weights=REGION_WEIGHTS, k=1)[0]
        reg_date = generate_registration_date()
        tier = random.choices(
            CUSTOMER_TIERS, weights=TIER_WEIGHTS, k=1)[0]

        cursor.execute("""
            INSERT INTO customers (first_name, last_name, date_of_birth,
            gender, email_domain, region, date_registered,
            customer_tier, total_spent_gbp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0)
        """, (first_name, last_name, dob, gender, email_domain,
              region, reg_date, tier))

        customer_reg_dates[cursor.lastrowid] = reg_date

    customer_ids = list(customer_reg_dates.keys())

    # --- Insert Orders (3000) ---
    print("  Inserting 3000 orders...")
    num_orders = 3000
    order_data = {}

    for i in range(num_orders):
        cust_id = random.choice(customer_ids)
        reg_date = customer_reg_dates[cust_id]
        order_date = generate_order_date(reg_date)
        payment = random.choices(
            PAYMENT_METHODS, weights=PAYMENT_WEIGHTS, k=1)[0]
        status = random.choices(
            DELIVERY_STATUSES, weights=DELIVERY_STATUS_WEIGHTS, k=1)[0]
        priority = random.choices(
            PRIORITY_LEVELS, weights=PRIORITY_WEIGHTS, k=1)[0]

        fee_range = DELIVERY_FEES[priority]
        delivery_fee = round(random.uniform(fee_range[0], fee_range[1]), 2)

        # Free delivery for Gold/Platinum on Standard
        cursor.execute(
            "SELECT customer_tier FROM customers WHERE customer_id = ?",
            (cust_id,))
        tier = cursor.fetchone()[0]
        if tier in ("Gold", "Platinum") and priority == "Standard":
            delivery_fee = 0.0

        # Delivery date (null if cancelled/processing)
        if status in ("Cancelled", "Processing"):
            del_date = None
        else:
            del_date = generate_delivery_date(order_date, priority)

        # Discount based on tier
        discount = 0.0
        if tier == "Silver" and random.random() < 0.3:
            discount = random.choice([5, 10])
        elif tier == "Gold" and random.random() < 0.5:
            discount = random.choice([10, 15, 20])
        elif tier == "Platinum" and random.random() < 0.7:
            discount = random.choice([15, 20, 25, 30])

        cursor.execute("""
            INSERT INTO orders (customer_id, order_date, payment_method,
            delivery_status, priority_level, delivery_fee_gbp,
            delivery_date, discount_percent)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (cust_id, order_date, payment, status, priority,
              delivery_fee, del_date, discount))

        order_data[cursor.lastrowid] = (cust_id, order_date)

    order_ids = list(order_data.keys())

    # --- Insert Order Items (7000) ---
    print("  Inserting 7000 order items...")
    for i in range(7000):
        order_id = random.choice(order_ids)
        product_id = random.choice(product_ids)

        # Get product base price
        cursor.execute(
            "SELECT base_price_gbp FROM products WHERE product_id = ?",
            (product_id,))
        base_price = cursor.fetchone()[0]

        # Slight price variation (+/- 10%)
        unit_price = round(
            base_price * random.uniform(0.9, 1.1), 2)

        quantity = random.choices(
            [1, 2, 3, 4, 5],
            weights=[55, 25, 12, 5, 3], k=1)[0]

        cursor.execute("""
            INSERT INTO order_items (order_id, product_id,
            quantity, unit_price_gbp)
            VALUES (?, ?, ?, ?)
        """, (order_id, product_id, quantity, unit_price))

    # --- Update total_spent for each customer ---
    print("  Updating customer total spent...")
    for cust_id in customer_ids:
        total = calculate_total_spent(cursor, cust_id)
        cursor.execute(
            "UPDATE customers SET total_spent_gbp = ? WHERE customer_id = ?",
            (total, cust_id))

    # --- Insert Reviews (4000) ---
    print("  Inserting 4000 reviews...")
    REVIEW_TITLES = [
        "Excellent product!", "Great value for money",
        "Decent but could be better", "Not what I expected",
        "Perfect gift idea", "Would buy again",
        "Disappointing quality", "Exceeded expectations",
        "Good for the price", "Arrived damaged",
        "Love it!", "Just okay", "Fantastic quality",
        "Five stars well deserved", "Waste of money",
        "Highly recommended", "Does the job",
        "Better than expected", "Average product",
        "Brilliant purchase"
    ]

    REVIEW_TEXTS = [
        "Really pleased with this purchase. Works exactly as described.",
        "Arrived quickly and well packaged. Very happy.",
        "Good quality for the price point. Would recommend.",
        "Not quite what I was looking for but still usable.",
        "Absolutely love it. Already ordered another one.",
        "The quality is outstanding. Worth every penny.",
        "Took a while to arrive but the product is good.",
        "Bought this as a gift and they loved it.",
        "Exactly as pictured on the website. No complaints.",
        "Could be improved in a few areas but generally fine.",
        "Perfect addition to my collection. Very satisfied.",
        "The packaging was damaged but the item was fine.",
        "Great customer service when I had a query about this.",
        "Used it daily for a month now with no issues.",
        "Slightly smaller than expected but still works well.",
        None, None, None, None, None  # Some reviews have no text
    ]

    for i in range(4000):
        product_id = random.choice(product_ids)
        cust_id = random.choice(customer_ids)

        # Star rating distribution (skewed positive, realistic for retail)
        star = random.choices(
            [1, 2, 3, 4, 5],
            weights=[5, 8, 12, 30, 45], k=1)[0]

        # Review date within last 3 years
        rev_date = (datetime(2023, 1, 1) +
                    timedelta(days=random.randint(0, 1100))
                    ).strftime("%Y-%m-%d")

        title = random.choice(REVIEW_TITLES) if random.random() < 0.85 \
            else None
        text = random.choice(REVIEW_TEXTS)

        verified = 1 if random.random() < 0.82 else 0

        # Helpfulness score (how many people found review helpful)
        helpfulness = random.choices(
            list(range(0, 101)),
            weights=[50] + [1] * 100, k=1)[0] \
            if random.random() < 0.6 else None

        cursor.execute("""
            INSERT INTO reviews (product_id, customer_id, star_rating,
            review_date, review_title, review_text,
            verified_purchase, helpfulness_score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (product_id, cust_id, star, rev_date, title, text,
              verified, helpfulness))

    # --- Insert Wishlists (Compound Key) ---
    print("  Inserting wishlist data...")
    wishlist_records = set()
    wishlist_customers = random.sample(
        customer_ids, k=int(num_customers * 0.45))

    for cust_id in wishlist_customers:
        num_items = random.choices(
            [1, 2, 3, 4, 5, 6],
            weights=[25, 30, 20, 12, 8, 5], k=1)[0]
        wishlist_products = random.sample(
            product_ids, k=min(num_items, len(product_ids)))

        for rank, prod_id in enumerate(wishlist_products, 1):
            if (cust_id, prod_id) not in wishlist_records:
                wishlist_records.add((cust_id, prod_id))
                add_date = (datetime(2023, 1, 1) +
                            timedelta(days=random.randint(0, 1100))
                            ).strftime("%Y-%m-%d")
                priority_rank = min(rank, 10)

                # Price alert (only ~40% set one)
                price_alert = None
                if random.random() < 0.4:
                    cursor.execute(
                        "SELECT base_price_gbp FROM products "
                        "WHERE product_id = ?", (prod_id,))
                    base = cursor.fetchone()[0]
                    price_alert = round(base * random.uniform(0.5, 0.9), 2)

                cursor.execute("""
                    INSERT INTO wishlists (customer_id, product_id,
                    date_added, priority_rank, price_alert_gbp)
                    VALUES (?, ?, ?, ?, ?)
                """, (cust_id, prod_id, add_date, priority_rank,
                      price_alert))

    # --- Indexes ---
    print("  Creating indexes...")
    cursor.execute(
        "CREATE INDEX idx_orders_customer ON orders(customer_id);")
    cursor.execute(
        "CREATE INDEX idx_orders_date ON orders(order_date);")
    cursor.execute(
        "CREATE INDEX idx_items_order ON order_items(order_id);")
    cursor.execute(
        "CREATE INDEX idx_items_product ON order_items(product_id);")
    cursor.execute(
        "CREATE INDEX idx_reviews_product ON reviews(product_id);")
    cursor.execute(
        "CREATE INDEX idx_reviews_customer ON reviews(customer_id);")
    cursor.execute(
        "CREATE INDEX idx_products_category ON products(category);")

    conn.commit()

    # --- Summary ---
    print("\n" + "=" * 55)
    print("DATABASE GENERATION COMPLETE")
    print("=" * 55)
    tables = ["customers", "products", "orders", "order_items",
              "reviews", "wishlists"]
    for t in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {t}")
        print(f"  {t:25s}: {cursor.fetchone()[0]:>6,} rows")

    print("\nDATA TYPE VERIFICATION:")
    cursor.execute("SELECT DISTINCT gender FROM customers LIMIT 4")
    print(f"  Nominal (gender):      {[r[0] for r in cursor.fetchall()]}")
    cursor.execute(
        "SELECT DISTINCT customer_tier FROM customers ORDER BY 1")
    print(f"  Ordinal (tier):        {[r[0] for r in cursor.fetchall()]}")
    cursor.execute(
        "SELECT MIN(date_of_birth), MAX(date_of_birth) FROM customers")
    dob = cursor.fetchone()
    print(f"  Interval (DOB):        {dob[0]} to {dob[1]}")
    cursor.execute(
        "SELECT MIN(total_spent_gbp), AVG(total_spent_gbp), "
        "MAX(total_spent_gbp) FROM customers")
    spent = cursor.fetchone()
    print(f"  Ratio (total spent):   "
          f"min=£{spent[0]:.2f}, avg=£{spent[1]:.2f}, max=£{spent[2]:.2f}")

    print(f"\nSaved to: {db_path}")
    print("=" * 55)

    conn.close()
    return db_path


if __name__ == "__main__":
    create_database("uk_retail.db")