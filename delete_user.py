from sqlalchemy.orm import sessionmaker
from models_yt import User, engine
from configs_yt import settings

Session = sessionmaker(bind=engine)

session = Session()

user = session.query(User).filter_by(id=1).one_or_none()

session.delete(user)
session.commit()
