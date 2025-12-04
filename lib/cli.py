from lib.db.connection import SessionLocal
from lib.db.models import User, Plant, Category, Carelog, Search
from passlib.hash import bcrypt
from datetime import datetime

session = SessionLocal()


def register():
    print("\n--- Register ---")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if session.query(User).filter_by(username=username).first():
        print("Username already exists!")
        return None

    user = User(username=username, password_hash=bcrypt.hash(password))
    session.add(user)
    session.commit()

    print("Registration successful!")
    return user


def login():
    print("\n--- Login ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    user = session.query(User).filter_by(username=username).first()

    if not user or not bcrypt.verify(password, user.password_hash):
        print("Invalid username or password.")
        return None

    print("Login successful!")
    return user




def get_or_create_category(name):
    category = session.query(Category).filter_by(name=name).first()
    if not category:
        category = Category(name=name)
        session.add(category)
        session.commit()
    return category




def add_plant(user):
    print("\n--- Add Plant ---")
    name = input("Plant name: ").strip()
    category_name = input("Category: ").strip()

    category = get_or_create_category(category_name)

    plant = Plant(name=name, category=category)
    session.add(plant)
    session.commit()

    print(f" Plant '{name}' added successfully!")


def view_plants(user):
    print("\n--- All Plants ---")
    plants = session.query(Plant).all()

    if not plants:
        print("No plants found.")
        return

    for p in plants:
        print(f"[{p.id}] {p.name}  | Category: {p.category.name}")


def update_plant(user):
    print("\n--- Update Plant ---")
    view_plants(user)

    plant_id = input("Enter plant ID to update: ").strip()
    plant = session.get(Plant, plant_id)

    if not plant:
        print("Plant not found.")
        return

    new_name = input("New name: ").strip()
    new_category = input("New category: ").strip()

    plant.name = new_name or plant.name
    if new_category:
        plant.category = get_or_create_category(new_category)

    session.commit()
    print("Plant updated successfully!")


def delete_plant(user):
    print("\n--- Delete Plant ---")
    view_plants(user)

    plant_id = input("Enter plant ID to delete: ").strip()
    plant = session.get(Plant, plant_id)

    if not plant:
        print("Plant not found.")
        return

    session.delete(plant)
    session.commit()
    print(" Plant deleted!")



def add_care_log(user):
    print("\n--- Add Care Log ---")
    view_plants(user)

    plant_id = input("Enter plant ID to log care: ").strip()
    plant = session.get(Plant, plant_id)

    if not plant:
        print(" Plant not found.")
        return

    log = Carelog(plant=plant)
    session.add(log)
    session.commit()

    print("Care log added!")



def add_review(user):
    print("\n--- Review a Plant ---")
    view_plants(user)

    plant_id = input("Enter plant ID to review: ").strip()
    plant = session.get(Plant, plant_id)

    if not plant:
        print("Plant not found.")
        return

    review_text = input("Enter your review: ").strip()

    s = Search(
        user=user,
        plant=plant,
        review=review_text,
        date_searched=datetime.utcnow(),
    )

    session.add(s)
    session.commit()

    print(" Review added!")



def main_menu():
    user = None

    while not user:
        print("\nWelcome to Plant Mania!")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            user = register()
        elif choice == "2":
            user = login()
        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Invalid choice! Try again.")


    while True:
        print("\n Plant Mania Dashboard")
        print("1. Add Plant")
        print("2. View Plants")
        print("3. Update Plant")
        print("4. Delete Plant")
        print("5. Add Care Log")
        print("6. Review a Plant")
        print("7. Logout")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_plant(user)
        elif choice == "2":
            view_plants(user)
        elif choice == "3":
            update_plant(user)
        elif choice == "4":
            delete_plant(user)
        elif choice == "5":
            add_care_log(user)
        elif choice == "6":
            add_review(user)
        elif choice == "7":
            print("Logging out...")
            break
        else:
            print("Invalid option!")


if __name__ == "__main__":
    main_menu()
