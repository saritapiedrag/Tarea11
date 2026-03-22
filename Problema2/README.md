## Plataforma de Comercio Electrónico

## Descripcion del ejercicio
En el ejercicio se nos indica que se debe realizar una plataforma de comercio electrónico para vender productos, gestionar el inventario y procesar pagos de los usuarios.

## SISTEMA BÁSICO ----------------------------------

## Descripción
En el sistema básico se utilizan soluciones sencillas, como un arreglo donde se almacenan productos predeterminados. Además de funciones para buscan un producto, agregar los productos al carrito, el pago de los productos agregados al carrito y la salida del sistema. 
es un sistema de compras básico que permite a los usuarios agregar productos al carrito, buscar productos y pagar por ellos. El sistema mantiene una lista de productos disponibles y un carrito de compras. Los usuarios pueden interactuar con el sistema a través de un menú simple.
Sin embargo, el código tiene varias limitaciones y problemas de calidad:

- No hay validación de entrada, lo que puede causar errores si el usuario ingresa datos no válidos (por ejemplo, texto en lugar de números)
- No hay manejo de excepciones, lo que puede hacer que el programa se caiga si ocurre un error (por ejemplo, al intentar pagar con un carrito vacío)
- No hay persistencia de datos, por lo que los productos y el carrito se pierden cada vez que se ejecuta el programa
- No hay una estructura clara para organizar el código, lo que puede dificultar su mantenimiento  y escalabilidad en el futuro    



## SISTEMA CALIDAD ----------------------------------

## Descripción
En este código, a diferencia del código básico, se han implementado varias mejoras para aumentar la calidad del código, incluyendo:
- Uso de clases para organizar el código y representar entidades como Producto, Usuario, Carrito e Inventario, lo que mejora la legibilidad y mantenibilidad del código.
- Manejo de excepciones para controlar errores y situaciones inesperadas, como stock insuficiente o montos inválidos, lo que hace que el programa sea más robusto y fácil de usar.
- Validación de entrada para evitar errores causados por datos no válidos, como montos negativos o IDs de productos que no existen, lo que mejora la experiencia del usuario y la estabilidad del programa
- Separación de responsabilidades entre diferentes clases y funciones, lo que facilita la escalabilidad y el mantenimiento del código a largo plazo.
- Uso de un menú interactivo para facilitar la navegación y el uso del programa por parte del usuario, lo que mejora la usabilidad del sistema de ecommerce.