const API = "http://127.0.0.1:5000/api";

// ===== GET =====
function loadApples() {
    fetch("http://127.0.0.1:5000/api/apples")
        .then(r => r.json())
        .then(data => {
            const tbody = document.getElementById("apples");
            tbody.innerHTML = "";

            data.forEach(a => {
                tbody.innerHTML += `
                    <tr>
                        <td>${a.id}</td>
                        <td>${a.name}</td>
                        <td>${a.price}</td>
                        <td>
                            <button onclick="editApple(${a.id})">Edit</button>
                            <button onclick="deleteApple(${a.id})">Delete</button>
                        </td>
                    </tr>
                `;
            });
        });
}

loadApples();


function loadPears() {
    fetch(`${API}/pears`)
        .then(r => r.json())
        .then(data => {
            document.getElementById("pears").innerHTML =
                data.map(p => `<li>${p.name} — ${p.price}</li>`).join("");
        });
}

// ===== POST =====

function addApple() {
    const name = document.getElementById("name").value;
    const price = document.getElementById("price").value;

    fetch("http://127.0.0.1:5000/api/apples", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, price })
    })
    .then(() => {
        loadApples();
        document.getElementById("name").value = "";
        document.getElementById("price").value = "";
    });
}



function addPear() {
    fetch(`${API}/pears`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name: document.getElementById("pearName").value,
            price: document.getElementById("pearPrice").value
        })
    }).then(loadPears);
}

// стартове завантаження
loadApples();
loadPears();

//test
//fetch("http://127.0.0.1:5000/api/apples", {
//  method: "POST",
//  headers: {
//    "Content-Type": "application/json"
//  },
//  body: JSON.stringify({ name: "Test Apple", price: 99 })
//})

// PUT apple
function editApple(id) {
    const name = prompt("New name:");
    const price = prompt("New price:");

    fetch(`http://127.0.0.1:5000/api/apples/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, price })
    })
    .then(() => loadApples());
}


//DElete apple
function deleteApple(id) {
    fetch(`http://127.0.0.1:5000/api/apples/${id}`, {
        method: "DELETE"
    })
    .then(() => loadApples());
}

