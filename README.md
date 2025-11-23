# Tienda_Online - DevOps Practica

**Enrique Posada Leiro**


## Instrucciones Crear y Ejecutar Imagen Docker

- Asegurarse de tener docker engine ejecutándose 
- En la terminal, situarse en la carpeta de Tienda_online
- Escribir docker build -t <nombre_de_la_imagen> .  

Siguiendo estos pasos habremos creado la imagen, para ejecutarla, solo hace falta
escribir en la terminal:

docker run <nombre_de_la_imagen>

**Salida Esperada**

====Inventario====

ID: b52d2eb8-2b3e-4aef-b766-e324a24a5976        Nombre: Movil           Stock: 45       Precio: 499.95  €       Garantía: 12 meses

ID: 6ea1fc25-fb2e-4503-b2e8-04baf81d2169        Nombre: Cascos          Stock: 30       Precio: 30.00   €       Garantía: 6 meses

ID: 52deaf37-188c-4f0e-949f-97fe450f898a        Nombre: Portatil        Stock: 15       Precio: 740.60  €       Garantía: 18 meses

ID: dfa8e155-0796-45a1-8a5c-17e8d19ce530        Nombre: Sudadera        Stock: 10       Precio: 40.05   €       Talla: 48       Color: Verde       

ID: 355dddc7-7545-4272-9c76-eceedc695849        Nombre: Zapatos         Stock: 3        Precio: 75.00   €       Talla: 38       Color: Marron      

==================
Pedidos Realizados
==================

Nombre Cliente: Jose
ID: 3e7db488-ecaf-428f-ae6b-9d418a0b6d4c
Importe: 1840.55€
Fecha: 2025-11-23 13:41:27.675994

Lista del Pedido
Movil: 1
Cascos: 15
Portatil: 1
Zapatos: 2

====Inventario====

ID: b52d2eb8-2b3e-4aef-b766-e324a24a5976        Nombre: Movil           Stock: 43       Precio: 499.95  €       Garantía: 12 meses

ID: 6ea1fc25-fb2e-4503-b2e8-04baf81d2169        Nombre: Cascos          Stock: 8        Precio: 30.00   €       Garantía: 6 meses

ID: 52deaf37-188c-4f0e-949f-97fe450f898a        Nombre: Portatil        Stock: 3        Precio: 740.60  €       Garantía: 18 meses
ID: 6ea1fc25-fb2e-4503-b2e8-04baf81d2169        Nombre: Cascos          Stock: 8        Precio: 30.00   €       Garantía: 6 meses

ID: 52deaf37-188c-4f0e-949f-97fe450f898a        Nombre: Portatil        Stock: 3        Precio: 740.60  €       Garantía: 18 meses
ID: 6ea1fc25-fb2e-4503-b2e8-04baf81d2169        Nombre: Cascos          Stock: 8        Precio: 30.00   €       Garantía: 6 meses
ID: 6ea1fc25-fb2e-4503-b2e8-04baf81d2169        Nombre: Cascos          Stock: 8        Precio: 30.00   €       Garantía: 6 meses

ID: 52deaf37-188c-4f0e-949f-97fe450f898a        Nombre: Portatil        Stock: 3        Precio: 740.60  €       Garantía: 18 meses

ID: dfa8e155-0796-45a1-8a5c-17e8d19ce530        Nombre: Sudadera        Stock: 0        Precio: 40.05   €       Talla: 48       Color: Verde       

ID: 355dddc7-7545-4272-9c76-eceedc695849        Nombre: Zapatos         Stock: 0        Precio: 75.00   €       Talla: 38       Color: Marron      

ID: 6ea1fc25-fb2e-4503-b2e8-04baf81d2169        Nombre: Cascos          Stock: 8        Precio: 30.00   €       Garantía: 6 meses

ID: 52deaf37-188c-4f0e-949f-97fe450f898a        Nombre: Portatil        Stock: 3        Precio: 740.60  €       Garantía: 18 meses

ID: dfa8e155-0796-45a1-8a5c-17e8d19ce530        Nombre: Sudadera        Stock: 0        Precio: 40.05   €       Talla: 48       Color: Verde       

ID: 355dddc7-7545-4272-9c76-eceedc695849        Nombre: Zapatos         Stock: 0        Precio: 75.00   €       Talla: 38       Color: Marron      
ID: 355dddc7-7545-4272-9c76-eceedc695849        Nombre: Zapatos         Stock: 0        Precio: 75.00   €       Talla: 38       Color: Marron