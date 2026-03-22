## Sistema de Gestión de Pacientes para una Clínica 

## Descripcion del ejercicio
En el ejercicio de nos indica realizar un sistema de gestion de pacientes, usando tanto una forma básica como una de calidad para poder diferenciar las estructuras y aplicar el conocimiento de buenas prácticas en la programación.

## SISTEMA BÁSICO ----------------------------------

## Descripción
En el sistema básico se utilizan soluciones sencillas, como arreglos para la separación de pacientes, citas e historiales. Además de funciones para registrar a los pacientes, su historial, citas, facturación, etc. 
Si bien el programa funciona a la perfección, tiene sus desventajas:
- No valida datos
- Puede haber citas duplicadas
- Todo está mezclado
- Difícil de mantener
- No escala (si crece el sistema, se rompe)



## SISTEMA CALIDAD ----------------------------------

## Descripción
En el sistema de calidad, ya se vienen a aplicar las buenas prácticas de la programación. Dichas prácticas consisten en separar a paciente, cita e historial en clases. incluso el sistema de la clinica para un mayor funcionamiento y arreglo. 
Con estos ahora tenemos varias ventajas:

- Separa adecuadamente las responsabilidades nos permite tener un mejor manejo de la organización y mantenimiento.
- Mejora la escalabilidad al tener el sistema de clinica para poder agregar posibles nuevas funciones como: especialidades médicas, nuevos tipos de citas, etc.
- Tener los nombres claros permite que nuevos programadores puedan entender para que sirven las distintas clases y funciones.
- Se agregaron comentarios y error para poder mantener entendimiento del programa.
