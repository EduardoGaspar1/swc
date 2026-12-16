# Incidencias de red – SWC

Durante el desarrollo del proyecto hemos encontrado algunos problemas al conectar Windows con la red creada en GNS3.

### 1. Problemas de conectividad

Al realizar pruebas de ping, se producían pérdidas de paquetes y Windows no conseguía comunicarse correctamente con el router de Barcelona.

Para intentar solucionarlo, revisamos la configuración de VMware, las interfaces de red, el nodo Cloud de GNS3 y Npcap. También realizamos capturas con Wireshark.

**Estado:** Pendiente de resolver completamente.

### 2. Problemas al iniciar GNS3

Después de reiniciar el ordenador, algunos dispositivos aparecían en gris y tuvimos problemas para conectar con la GNS3 VM.

Revisamos el servicio GNS3 y la configuración de red de VMware. Finalmente conseguimos recuperar el funcionamiento del entorno.

**Estado:** Resuelto parcialmente.

### 3. Configuración de routers

Durante la configuración inicial tuvimos algunos problemas con las interfaces de red y OSPF. Fuimos revisando las direcciones IP y el estado de las interfaces hasta conseguir que las principales interfaces de Barcelona estuvieran activas.

**Estado:** En revisión.
