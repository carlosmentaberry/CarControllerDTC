# Indicadores (version 1, 65 entradas)

Generado por `actualizar_version.py`: no editar a mano, cambiar `fichas.csv`.

| Indicador | Que es | Con el tester |
|---|---|---|
| RPM | Vueltas por minuto del motor. En ralenti tiene que mantenerse pareja. | SI: Hz en la senal del sensor de giro. Si es de bobina, desenchufado suele dar 200 a 1500 ohm. |
| VELOCIDAD | La que calcula el auto. El velocimetro suele marcar un poco mas. | SI: la senal del sensor de velocidad, girando la rueda. |
| REFRIGERANTE | Temperatura del agua del motor. Si falla el sensor, el auto puede mandar un valor inventado. | SI: ohms del sensor desenchufado. Tipico: 2500 a 20 C, 1200 a 40 C, 320 a 80 C, 190 a 100 C. |
| CARGA DEL MOTOR | Cuanto esta trabajando el motor respecto de su maximo. | NO: la calcula la computadora del auto. |
| ACELERADOR | Cuanto esta abierta la mariposa. Cerrada no siempre da cero. | SI: volts en la senal de la mariposa. Tienen que cambiar parejo, sin saltos. |
| BATERIA | La mide el adaptador en el enchufe OBD. En marcha muestra si el alternador carga. | SI: en los bornes de la bateria, en volts de continua. |
| TEMP. DE ADMISION | Temperatura del aire que entra al motor. | SI: ohms del sensor desenchufado. Tipico: 5900 a 0 C, 2500 a 20 C, 1200 a 40 C, 600 a 60 C. |
| MAP | Presion del aire en el multiple. Con el motor apagado da casi lo mismo que la atmosferica. | SI: volts entre senal y masa, con contacto. Es la forma de saber si anda. |
| MAF | Aire que entra al motor, en gramos por segundo. | SI: volts o Hz en la senal, segun el sensor. Suben al acelerar. |
| AVANCE | Cuantos grados antes del punto muerto salta la chispa. | NO: se mide con una pistola de encendido. |
| AJUSTE CORTO | Correccion de nafta del momento. Positivo: agrega. Negativo: saca. | NO: lo calcula la computadora. Con tester se mide la sonda. |
| AJUSTE LARGO | Correccion de nafta que el auto ya aprendio. Lejos de cero indica un problema de mezcla. | NO: lo calcula la computadora. Con tester se mide la sonda. |
| LUZ DE CHECK | La luz de motor del tablero, segun la computadora del auto. | NO: es un estado de la computadora. |
| TIEMPO EN MARCHA | Desde el ultimo arranque del motor. | NO: es un reloj de la computadora del auto. |
| PROTOCOLO | El idioma con que habla el auto por el enchufe OBD. | NO: es un dato de la conexion. |
| ADAPTADOR ELM | El aparato enchufado al auto que habla con la placa. | NO: es un dato de la conexion. |
| PIN | La clave Bluetooth que funciono con el adaptador. | NO: es un dato de la conexion. |
| TENSION MODULO | Tension que le llega a la computadora del motor. Suele ser apenas menor que la de la bateria. | SI: en la alimentacion de la computadora. Si da bastante menos que la bateria, revisar masas y conexiones. |
| CARGA ABSOLUTA | Aire que entra en cada vuelta comparado con el maximo sin turbo. Con turbo puede pasar de 100. | NO: lo calcula la computadora del auto. |
| LAMBDA PEDIDA | Mezcla que busca la computadora. 1.00 es la justa, menos es rica y mas es pobre. | NO: es lo que pide la computadora. La mezcla real se ve en SONDAS. |
| TEMP. ACEITE | Temperatura del aceite del motor. Tarda mas que el agua en calentarse. | SI: ohms del sensor desenchufado. Bajan al calentarse. |
| CONSUMO | Nafta que gasta el motor por hora, segun la computadora. | NO: lo calcula la computadora del auto. |
| AVANCE INYECCION | Momento en que se inyecta el combustible, en grados respecto del punto muerto. | NO: se ve con osciloscopio en el inyector. |
| MARIPOSA PEDIDA | Apertura de mariposa que pide la computadora. La real tiene que seguirla de cerca. | NO: es lo que pide la computadora. La real se mide en el sensor de mariposa. |
| ACEL. RELATIVO | Apertura de la mariposa descontando la posicion de reposo. | SI: volts en la senal de la mariposa. |
| ACELERADOR B | Segundo sensor de la mariposa. Sirve para controlar al primero. | SI: volts en la segunda senal de la mariposa. Se compara con la primera. |
| ACELERADOR C | Tercer sensor de la mariposa. Pocos autos lo tienen. | SI: volts en la senal, si el auto lo tiene. |
| PEDAL D | Cuanto esta pisado el pedal, segun su primer sensor. | SI: volts en la senal del sensor del pedal. Tienen que cambiar parejo al pisar, sin saltos. |
| PEDAL E | Cuanto esta pisado el pedal, segun su segundo sensor. En muchos autos marca la mitad que el D. | SI: volts en la senal del sensor del pedal. Tienen que cambiar parejo al pisar, sin saltos. |
| NIVEL DE NAFTA | Cuanto combustible queda en el tanque. | SI: ohms del flotante del tanque, desenchufado. Cambian con el nivel. |
| PRESION NAFTA | Presion de la bomba de nafta. | Se mide con manometro, no con tester. Con tester: que lleguen unos 12 V a la bomba. |
| RIEL (VACIO) | Presion del riel de inyectores comparada con el vacio del multiple. | SI: volts en la senal del sensor de presion del riel. La presion se mide con manometro. No aflojes canos: hay nafta a presion. |
| RIEL (DIRECTA) | Presion del riel en motores de inyeccion directa o diesel. Son valores muy altos. | SI: volts en la senal del sensor de presion del riel. La presion se mide con manometro. No aflojes canos: hay nafta a presion. |
| RIEL ABSOLUTA | Presion total del riel de inyectores. | SI: volts en la senal del sensor de presion del riel. La presion se mide con manometro. No aflojes canos: hay nafta a presion. |
| ETANOL | Porcentaje de alcohol en la nafta. | SI, si tiene sensor de etanol: Hz en la senal. Muchos autos lo estiman. |
| AJ. CORTO BANCO 2 | Correccion de nafta del momento en el segundo banco. Solo en motores en V. | NO: lo calcula la computadora del auto. |
| AJ. LARGO BANCO 2 | Correccion de nafta aprendida en el segundo banco. Lejos de cero indica un problema de mezcla. | NO: lo calcula la computadora del auto. |
| CORTO SONDA 2 B1 | Correccion del momento con la sonda de atras del catalizador. | NO: lo calcula la computadora. Con tester se mide la sonda de atras del catalizador. |
| LARGO SONDA 2 B1 | Correccion aprendida con la sonda de atras del catalizador. | NO: lo calcula la computadora. Con tester se mide la sonda de atras del catalizador. |
| CORTO SONDA 2 B2 | Correccion del momento con la sonda de atras del catalizador. | NO: lo calcula la computadora. Con tester se mide la sonda de atras del catalizador. |
| LARGO SONDA 2 B2 | Correccion aprendida con la sonda de atras del catalizador. | NO: lo calcula la computadora. Con tester se mide la sonda de atras del catalizador. |
| CATALIZADOR B1 | Temperatura del catalizador. Muchos autos la calculan en vez de medirla. | Solo si tiene sensor de temperatura de escape. Muchos autos no lo traen. |
| CATALIZADOR B2 | Temperatura del catalizador. Muchos autos la calculan en vez de medirla. | Solo si tiene sensor de temperatura de escape. Muchos autos no lo traen. |
| CATALIZADOR 2 B1 | Temperatura en el segundo punto del catalizador, banco 1. | Solo si tiene sensor de temperatura de escape. Muchos autos no lo traen. |
| CATALIZADOR 2 B2 | Temperatura en el segundo punto del catalizador, banco 2. | Solo si tiene sensor de temperatura de escape. Muchos autos no lo traen. |
| EGR PEDIDA | Cuanto gas de escape se pide que vuelva a la admision. En ralenti suele ser cero. | SI: en la valvula EGR, si es electrica: alimentacion y senal. |
| ERROR DE EGR | Diferencia entre la EGR pedida y la real. Lejos de cero: valvula trabada o sucia. | NO: lo calcula la computadora del auto. |
| PURGA CANISTER | Cuanto se abre la valvula que manda al motor los vapores del tanque. | SI: ohms de la valvula desenchufada. Muchas dan entre 15 y 50. |
| PRESION VAPORES | Presion de los vapores del tanque respecto de la de afuera. | SI: volts en la senal del sensor de presion del tanque. |
| VAPORES ABSOLUTA | Presion total de los vapores del tanque. | SI: volts en la senal del sensor de presion del tanque. |
| PRESION VAPORES 2 | Presion de los vapores del tanque respecto de la de afuera, con mas rango. | SI: volts en la senal del sensor de presion del tanque. |
| PRESION ATMOSF. | Presion del aire de afuera. Baja con la altura. | SI, si tiene sensor propio: volts en la senal. Muchos autos la toman del MAP con el motor apagado. |
| TEMP. AMBIENTE | Temperatura del aire de afuera. | SI: ohms del sensor desenchufado. Tipico: 5900 a 0 C, 2500 a 20 C, 1200 a 40 C. |
| KM CON CHECK | Kilometros recorridos con la luz de CHECK prendida. | NO: es un contador de la computadora del auto. |
| KM DESDE BORRADO | Kilometros desde la ultima vez que se borraron las fallas. | NO: es un contador de la computadora del auto. |
| ARRANQUES | Veces que el motor se calento desde que se borraron las fallas. | NO: es un contador de la computadora del auto. |
| MIN. CON CHECK | Minutos de motor en marcha con la luz de CHECK prendida. | NO: es un contador de la computadora del auto. |
| MIN. DESDE BORRADO | Minutos desde la ultima vez que se borraron las fallas. | NO: es un contador de la computadora del auto. |
| MONITORES | Pruebas que el auto se hace solo. Despues de borrar fallas vuelven a cero y se completan andando. | NO: es un estado de la computadora. |
| LAZO DE MEZCLA | Si la mezcla se corrige con las sondas. Con el motor frio es normal que este ABIERTO. | NO: es un estado de la computadora. |
| FALLA CONGELADA | Codigo de la falla que hizo que el auto guardara una foto de sus datos. | NO: es un dato guardado. |
| MONITORES VIAJE | Pruebas del auto completadas en este viaje. | NO: es un estado de la computadora. |
| PEDAL F | Tercer sensor del pedal. Pocos autos lo tienen. | SI: volts en la senal del sensor del pedal. Tienen que cambiar parejo al pisar, sin saltos. |
| PEDAL RELATIVO | Cuanto esta pisado el pedal, descontando la posicion de reposo. | SI: volts en la senal del sensor del pedal. Tienen que cambiar parejo al pisar, sin saltos. |
| BATERIA HIBRIDA | Carga o vida que le queda a la bateria grande de un hibrido. | NO la midas: es alta tension y es peligrosa. |
