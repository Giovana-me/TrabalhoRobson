from model.item_model import create_item, get_all_items, update_item, delete_item

def listar():
    return get_all_items()

def criar(name, description):
    create_item(name, description)

def editar(item_id, name, description):
    update_item(item_id, name, description)

def deletar(item_id):
    delete_item(item_id)


