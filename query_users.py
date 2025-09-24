from sqlalchemy.orm import sessionmaker

from models_yt import User, engine

Session = sessionmaker(bind=engine)

session = Session()

# object that will receive the result of the query
users = session.query(User).order_by(User.age.desc()).all()

for user in users:
    print(f"Name: {user.name} - Age: {user.age}")