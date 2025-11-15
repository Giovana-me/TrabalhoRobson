import os

if os.path.exists("database.db"):
    os.remove("database.db")
    print("Banco deletado!")
else:
    print("database.db não existe.")

print("Executando recriação das tabelas...")

from model.database import create_tables
from model.user_model import create_user

create_tables()
create_user("Giovana", "1234")
print("Banco recriado com sucesso!")
