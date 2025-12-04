from lib.db.connection import SessionLocal, engine
from lib.db.models import User, Category, Plant, Carelog, Search
from passlib.hash import bcrypt
from datetime import datetime

def seed():

    session = SessionLocal()

    users = [
        User(username="fortune", password_hash=bcrypt.hash("password123")),
        User(username="mary", password_hash=bcrypt.hash("secret123")),
    ]
    session.add_all(users)
    session.commit()

 
    categories = [
        Category(name="Succulents"),
        Category(name="Indoor Plants"),
        Category(name="Flowering Plants"),
    ]
    session.add_all(categories)
    session.commit()


    plants = [
        Plant(name="Aloe Vera", category_id=categories[0].id),
        Plant(name="Snake Plant", category_id=categories[1].id),
        Plant(name="Rose", category_id=categories[2].id),
    ]
    session.add_all(plants)
    session.commit()


    carelogs = [
        Carelog(plant_id=plants[0].id, carelog_date=datetime.utcnow()),
        Carelog(plant_id=plants[1].id, carelog_date=datetime.utcnow()),
    ]
    session.add_all(carelogs)
    session.commit()


    searches = [
        Search(
            review="Very easy plant!",
            user_id=users[0].id,
            plant_id=plants[0].id
        ),
        Search(
            review="Needs low light.",
            user_id=users[1].id,
            plant_id=plants[1].id
        ),
        Search(
            review="Beautiful plant!",
            user_id=users[0].id,
            plant_id=plants[2].id
        )
    ]
    session.add_all(searches)
    session.commit()

    print(" Database seeded successfully!")


if __name__ == "__main__":
    seed()
