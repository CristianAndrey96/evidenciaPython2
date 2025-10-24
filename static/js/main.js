// ============ FUNCIONES GENERALES ============
async function peticion(url, method = "GET", data = null) {
  const opciones = { method, headers: { "Content-Type": "application/json" } };
  if (data) opciones.body = JSON.stringify(data);
  const res = await fetch(url, opciones);
  return res.json();
}

// ==================== CELULARES ====================
const formCelular = document.getElementById("formCelular");
const listaCelulares = document.getElementById("listaCelulares");
let editandoCelular = null;

formCelular?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const marca = document.getElementById("marca").value;
  const modelo = document.getElementById("modelo").value;
  const precio = document.getElementById("precio").value;

  if (editandoCelular) {
    await peticion(`/api/celulares/${editandoCelular}`, "PUT", {
      marca,
      modelo,
      precio,
    });
    editandoCelular = null;
  } else {
    await peticion("/api/celulares", "POST", { marca, modelo, precio });
  }

  formCelular.reset();
  cargarCelulares();
});

async function cargarCelulares() {
  const data = await peticion("/api/celulares");
  listaCelulares.innerHTML = "";
  data.forEach((c) => {
    const li = document.createElement("li");
    li.className =
      "list-group-item d-flex justify-content-between align-items-center";
    li.innerHTML = `
      ${c.marca} ${c.modelo} - $${c.precio}
      <div>
        <button class="btn btn-sm btn-warning me-2" onclick="editarCelular(${c.id})">Editar</button>
        <button class="btn btn-sm btn-danger" onclick="eliminarCelular(${c.id})">Eliminar</button>
      </div>
    `;
    listaCelulares.appendChild(li);
  });
}

async function editarCelular(id) {
  const c = await peticion(`/api/celulares/${id}`);
  document.getElementById("marca").value = c.marca;
  document.getElementById("modelo").value = c.modelo;
  document.getElementById("precio").value = c.precio;
  editandoCelular = id;
}

async function eliminarCelular(id) {
  if (confirm("¿Seguro que deseas eliminar este celular?")) {
    await peticion(`/api/celulares/${id}`, "DELETE");
    cargarCelulares();
  }
}

// ==================== CLIENTES ====================
const formCliente = document.getElementById("formCliente");
const listaClientes = document.getElementById("listaClientes");
let editandoCliente = null;

formCliente?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const nombre = document.getElementById("nombreCliente").value;
  const correo = document.getElementById("correoCliente").value;

  if (editandoCliente) {
    await peticion(`/api/clientes/${editandoCliente}`, "PUT", {
      nombre,
      correo,
    });
    editandoCliente = null;
  } else {
    await peticion("/api/clientes", "POST", { nombre, correo });
  }

  formCliente.reset();
  cargarClientes();
});

async function cargarClientes() {
  const data = await peticion("/api/clientes");
  listaClientes.innerHTML = "";
  data.forEach((c) => {
    const li = document.createElement("li");
    li.className =
      "list-group-item d-flex justify-content-between align-items-center";
    li.innerHTML = `
      ${c.nombre} - ${c.correo}
      <div>
        <button class="btn btn-sm btn-warning me-2" onclick="editarCliente(${c.id})">Editar</button>
        <button class="btn btn-sm btn-danger" onclick="eliminarCliente(${c.id})">Eliminar</button>
      </div>
    `;
    listaClientes.appendChild(li);
  });
}

async function editarCliente(id) {
  const c = await peticion(`/api/clientes/${id}`);
  document.getElementById("nombreCliente").value = c.nombre;
  document.getElementById("correoCliente").value = c.correo;
  editandoCliente = id;
}

async function eliminarCliente(id) {
  if (confirm("¿Seguro que deseas eliminar este cliente?")) {
    await peticion(`/api/clientes/${id}`, "DELETE");
    cargarClientes();
  }
}

// ==================== PROVEEDORES ====================
const formProveedor = document.getElementById("formProveedor");
const listaProveedores = document.getElementById("listaProveedores");
let editandoProveedor = null;

formProveedor?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const nombre = document.getElementById("nombreProveedor").value;
  const telefono = document.getElementById("telefonoProveedor").value;

  if (editandoProveedor) {
    await peticion(`/api/proveedores/${editandoProveedor}`, "PUT", {
      nombre,
      telefono,
    });
    editandoProveedor = null;
  } else {
    await peticion("/api/proveedores", "POST", { nombre, telefono });
  }

  formProveedor.reset();
  cargarProveedores();
});

async function cargarProveedores() {
  const data = await peticion("/api/proveedores");
  listaProveedores.innerHTML = "";
  data.forEach((p) => {
    const li = document.createElement("li");
    li.className =
      "list-group-item d-flex justify-content-between align-items-center";
    li.innerHTML = `
      ${p.nombre} - Tel: ${p.telefono}
      <div>
        <button class="btn btn-sm btn-warning me-2" onclick="editarProveedor(${p.id})">Editar</button>
        <button class="btn btn-sm btn-danger" onclick="eliminarProveedor(${p.id})">Eliminar</button>
      </div>
    `;
    listaProveedores.appendChild(li);
  });
}

async function editarProveedor(id) {
  const p = await peticion(`/api/proveedores/${id}`);
  document.getElementById("nombreProveedor").value = p.nombre;
  document.getElementById("telefonoProveedor").value = p.telefono;
  editandoProveedor = id;
}

async function eliminarProveedor(id) {
  if (confirm("¿Seguro que deseas eliminar este proveedor?")) {
    await peticion(`/api/proveedores/${id}`, "DELETE");
    cargarProveedores();
  }
}

// ==================== INICIO ====================
document.addEventListener("DOMContentLoaded", () => {
  cargarCelulares();
  cargarClientes();
  cargarProveedores();
});
