async function login() {
    const username = document.getElementById("user").value;
    const password = document.getElementById("pass").value;

    const res = await fetch("/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ username, password })
    });

    const data = await res.json();

    if (!data.success) {
        document.getElementById("login-msg").innerText = "Usuário ou senha incorretos!";
        return;
    }

    document.getElementById("login-container").style.display = "none";
    document.getElementById("app").style.display = "block";

    loadItems();
}

async function loadItems() {
    const res = await fetch("/items");
    const items = await res.json();
    const list = document.getElementById("item-list");

    list.innerHTML = "";
    items.forEach(item => {
        const li = document.createElement("li");
        li.innerHTML = `
            (${item[0]}) <b>${item[1]}</b> - ${item[2]}
            <button onclick="editItem(${item[0]}, '${item[1]}', '${item[2]}')">Editar</button>
            <button onclick="deleteItem(${item[0]})">Excluir</button>
        `;
        list.appendChild(li);
    });
}

async function createItem() {
    const name = document.getElementById("name").value;
    const description = document.getElementById("description").value;

    await fetch("/create", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ name, description })
    });

    loadItems();
}

async function deleteItem(id) {
    await fetch("/delete", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ id })
    });

    loadItems();
}

async function editItem(id, oldName, oldDesc) {
    const name = prompt("Novo nome:", oldName);
    const description = prompt("Nova descrição:", oldDesc);

    if (!name) return;

    await fetch("/update", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ id, name, description })
    });

    loadItems();
}

