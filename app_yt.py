# esses imports são necessários para realizar o CRUD

from models_yt import User, engine

# import para criar sessão
from sqlalchemy.orm import sessionmaker

# como engine está apontando para a base de dados que criamos
# o session maker vai fazer as ações nele porque colocamos bind=engine que dentro dele 
# em models está como create_engine("sqlite:///base_teste.db")
Session = sessionmaker(bind=engine)

# aqui é criado um objeto para fazer as ações
session = Session()

# criando um usuário
# user = User(name="João", age=30)
# user_2 = User(name="Joana", age=33)
# user_3 = User(name="Creide", age=14)
# user_4 = User(name="Jusé", age=40)

# adicionando ele ao banco de dados
# session.add(user) - Já adicionado antes

# session.add_all([user_2, user_3, user_4]) - adicionando vários

# commitando
session.commit()

# parte de pegar informação (Read)
# aqui pegamos todos os usuários
# users é um objeto
users = session.query(User).all()
i = 0
while i < len(users):
    print(f"ID: {users[i].id} - Name: {users[i].name} - Age: {users[i].age}")
    i += 1

# como trazer um usuário específico:
# one_or_none() retorna erro se não for uma chave única
user = session.query(User).filter_by(id=2).one_or_none()
# outras opções: 
# user = session.query(User).filter_by(id=2).all() - retorna tudo
# user = session.query(User).filter_by(id=2).first() - retorna o primeiro que encontrar

# print(f"User found: {user.name}")

# como atualizar um usuário
# depois de obter o objeto da query
# user.name = "New Name"

# session.commit()

# checando o novo nome
# print(f"User found: {user.name}")

# deletar um usuario
try:
    session.delete(user)
    session.commit()
except:
    print("Usuário não encontrado")

