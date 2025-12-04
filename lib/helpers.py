from lib.db.connection import SessionLocal, engine, Base
from lib.db.models import User, Category, Plant, CareLog, Search
from passlib.hash import bcrypt 

def create_schema():
    Base.metadata.create_all(bind=engine)

def reset_db(delete_file=False):
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

def get_session():
    return SessionLocal()

def create_user(session, username, password):
    hashed = bcrypt.hash(password)
    user = User(username=username, password_hash=hashed)
    session.add(user)
    session.commit()
    return user

def find_user_by_username(session, username):
    return session.query(User).filter(User.username == username).first()

def get_or_create_category(session, name):
    c = session.query(Category).filter(Category.name == name).first()
    if c:
        return c
    c = Category(name=name)
    session.add(c)
    session.commit()
    return c

def create_plant(session, name, owner, category=None):
    p = Plant(name=name, owner=owner, category=category)
    session.add(p)
    session.commit()
    return p

def list_plants(session):
    return session.query(Plant).order_by(Plant.name).all()


def add_carelog(session, plant, action):
    cl = CareLog(plant=plant, action=action)
    session.add(cl)
    session.commit()
    return cl


def record_search(session, user, plant, review=None):
    s = Search(user=user, plant=plant, review=review)
    session.add(s)
    session.commit()
    return s

def find_plant_by_id(session, plant_id):
    return session.get(Plant, plant_id)

def view_plant_details(session, plant_id):
    plant = find_plant_by_id(session, plant_id)
    if not plant:
        return None
    return {
        "id": plant.id,
        "name": plant.name,
        "owner_id": plant.owner_id,
        "category": plant.category.name if plant.category else None,
        "carelogs": [(cl.id, cl.action, cl.date) for cl in plant.carelogs],
        "search_count": len(plant.searches),
    }

def update_plant(session, plant_id, new_name=None, new_category=None):
    plant = find_plant_by_id(session, plant_id)
    if not plant:
        return None
    if new_name:
        plant.name = new_name
    if new_category is not None:
        plant.category = new_category
    session.commit()
    return plant

def delete_plant(session, plant_id):
    plant = find_plant_by_id(session, plant_id)
    if not plant:
        return False
    session.delete(plant)
    session.commit()
    return True

def get_by_id(model, object_id):
    return session.query(model).filter_by(id=object_id).first()

def view_all(model):
    objects = session.query(model).all()
    if not objects:
        print("\n(No records found)\n")
        return
    for obj in objects:
        print(obj)
    print()
