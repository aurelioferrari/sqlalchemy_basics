from sqlalchemy.orm import sessionmaker

from models_yt import engine, User

Session = sessionmaker(bind=engine)

session = Session()

user = session.query(User).filter_by(id=1).one_or_none()


user.name = "Teste"

session.commit()