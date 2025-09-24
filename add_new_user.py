from sqlalchemy.orm import sessionmaker

from models_yt import engine, User

Session = sessionmaker(bind=engine)

session = Session()

user_1 = User(name="João", age=30)
session.add(user_1)
session.commit()