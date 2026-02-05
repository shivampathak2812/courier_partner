from main import Session, User, Courier

db = Session()

db.add_all([
    User(username="Harshit", activate=True),
    User(username="Satyaa", activate=True),
    User(username="Shivam", activate=False),
])

db.add_all([
    Courier(courierpartner="shadowfax", weight=100, price=33),
    Courier(courierpartner="shadowfax", weight=500, price=50),
    Courier(courierpartner="shadowfax", weight=1000, price=60),
    Courier(courierpartner="shadowfax", weight=2000, price=70),

    Courier(courierpartner="dtdc", weight=100, price=35),
    Courier(courierpartner="dtdc", weight=500, price=49),
    Courier(courierpartner="dtdc", weight=1000, price=55),
    Courier(courierpartner="dtdc", weight=2000, price=72),

    Courier(courierpartner="bluedart", weight=100, price=31),
    Courier(courierpartner="bluedart", weight=500, price=48),
    Courier(courierpartner="bluedart", weight=1000, price=65),
    Courier(courierpartner="bluedart", weight=2000, price=88),

    Courier(courierpartner="xpressbees", weight=100, price=22),
    Courier(courierpartner="xpressbees", weight=500, price=54),
    Courier(courierpartner="xpressbees", weight=1000, price=55),
    Courier(courierpartner="xpressbees", weight=2000, price=99),
])

db.commit()
db.close()

print("DATA INSERTED")
