from lib.db.connection import SessionLocal, engine, Base
from lib.db.models import User, Category, Plant, CareLog

def quick_dump():
    session = SessionLocal()
    try:
        print("Users:", User.get_all(session))
        print("Categories:", Category.get_all(session))
        print("Plants:", Plant.get_all(session))
        print("CareLogs:", CareLog.get_all(session))
    finally:
        session.close()

if __name__ == "__main__":
    quick_dump()
