# 🛒 PCVI: Sistema de Compra-Venta y Gestión de Inventario
 
![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Arquitectura](https://img.shields.io/badge/Arquitectura-MVC%20%2B%20Repository-2ea44f)
![Proyecto](https://img.shields.io/badge/Proyecto-Escolar%20UPA-0b3d91)
 
Sistema de punto de venta para una tienda de abarrotes, hecho en Python con programación orientada a objetos. Sirve para administrar los productos, controlar el inventario y registrar órdenes de venta desde un menú en consola.
 
Lo desarrollamos en equipo para la materia de Programación Orientada a Objetos en la Universidad Politécnica de Aguascalientes (UPA).
 
## 👥 Integrantes
 
| Nombre | Rol |
| --- | --- |
| Rubén Carlos Martínez Martínez | Líder del equipo |
| René Olivares Pérez | Integrante |
| Marlen Citlali Medina Ávila | Integrante |
| Rubí Marisol López Soto | Integrante |
 
## ✨ Funciones
 
**Productos**
- Alta, baja, cambio y consulta de productos
 
**Órdenes de venta**
- Alta, baja, cambio y consulta de órdenes
- Administración de los detalles de cada orden
- Lista de todas las órdenes
- Detalle de una orden
- Órdenes con venta mayor a una cantidad
 
## 🛠️ Tecnologías
 
- Python 3 (programación orientada a objetos)
- MySQL
- Arquitectura MVC + Repository
- Git y GitHub
 
## 📁 Estructura del proyecto
 
```
├── controller/     # Controladores: conectan la vista con los datos
│   ├── orden_controlador.py
│   └── producto_controlador.py
├── model/          # Modelos: las clases Orden y Producto
│   ├── orden.py
│   └── producto.py
├── repository/     # Acceso a la base de datos
│   ├── conexion.py
│   ├── orden_repositorio.py
│   └── producto_repositorio.py
├── view/           # Menús que ve el usuario
│   ├── orden_vista.py
│   └── producto_vista.py
├── main.py         # Punto de inicio del programa
└── README.md
```
 
## ▶️ Cómo correrlo
 
1. Clona el repositorio:
   ```bash
   git clone https://github.com/up250231mmrc/Proyecto--SPVCI--Poo-Base-de-datos-Css-y-Html.git
   ```
2. Crea un archivo `.env` en la carpeta del proyecto con los datos de tu servidor MySQL.
3. Corre el programa:
   ```bash
   python main.py
   ```
 
> ⚠️ El archivo `.env` tiene contraseñas, así que no se sube a GitHub. Ya está incluido en el `.gitignore`.
 