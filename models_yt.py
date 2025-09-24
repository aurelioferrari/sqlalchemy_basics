from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base

from configs_yt import settings


engine = create_engine(settings.DB_URL)

# cria uma classe base que será usada como ponto de partida
# ao criar uma class que será uma tabela, no parêntesis, coloco Base
# __tablename__ = "nome da tabela"
# depois disso, cada coluna eu coloco no estilo id = Column(Integer, primary_key=True)
# Base = declarative_base()

class User(settings.DBBaseModel):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    age = Column(Integer)

# depois de declarado, aqui vamos criar as tabelas de acordo com as classes(Base)
settings.DBBaseModel.metadata.create_all(engine)