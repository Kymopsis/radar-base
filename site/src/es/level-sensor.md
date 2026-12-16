---
title: Sensor de nivel por radar de 80 GHz
nav: Guía del sensor de nivel
group: Level sensor
description: Kit de sensor de nivel por radar de 80 GHz de Kymopsis: versiones, especificaciones, cableado UART de 3,3 V y RS-485 Modbus RTU, y herramientas gratuitas.
---
# Sensor de nivel por radar de 80 GHz

Un radar FMCW de 76–81 GHz que mide sin contacto la distancia a una superficie líquida o sólida: tanques, silos, IBC, fosos, pozos y canales abiertos. La placa entrega la distancia en metros, una curva de eco y la intensidad de señal; las herramientas de configuración funcionan en Chrome o Edge y en Windows.

> Kit de desarrollo para ingenieros, no un transmisor de nivel certificado. El firmware de nivel es fijo (no se puede reprogramar) y el kit está pensado para medir nivel dentro de tanques y recipientes cerrados.

## Qué versión

| | Kit de 20 m | Unidad completa de 60 m | Kit para desarrolladores de 60 m |
|---|---|---|---|
| Incluye | Placa de radar, radomo con lente, adaptador USB-TTL y cables | Placa tras una lente grande, carcasa de aluminio, pantalla integrada | La misma placa y lente grande; imprimes la carcasa con nuestro STL |
| Alcance | 15 m típico, 20 m estándar, hasta 30 m con la lente | Hasta 60 m | Depende de tu carcasa y alineación |
| Precisión (nuestro banco) | ±2 mm | ±4 mm | - |
| Haz | 100° × 80° placa sola, más estrecho con la lente | 8° | 8° |
| Salida | UART de 3,3 V, 115200 baudios | RS-485 Modbus RTU, 4–20 mA, pantalla | UART de 3,3 V, 115200 baudios |
| Alimentación | 3,3 V, 135 mA típico (usa una fuente de 1 A) | 22–24 VCC, 0,5 W máx. | 3,3 V |
| Montaje | Radomo con lente roscado | Rosca de proceso G1½, IP67 | Rosca de lente G1½ |

![Fotos reales, de izquierda a derecha: kit de 20 m, kit de desarrollo de 60 m, equipo completo de 60 m.](img/level-versions-photo.webp)

Elige el kit de 20 m para cubos, tanques y fosos de pocos metros donde importan los milímetros. Elige una versión de 60 m para silos altos y pozos: el haz estrecho evita los ecos de las paredes.

## Cableado

**Kit de 20 m y kit para desarrolladores de 60 m (UART).** Pon el adaptador USB-TTL en **3,3 V** y cablea:

| Adaptador | Placa de radar |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3,3 V (o una fuente de 3,3 V aparte, 1 A) | 3,3 V |

Ajustes: 115200 baudios, 8N1. Si no llega nada, comprueba que TX y RX estén cruzados y que el adaptador esté a 3,3 V, no a 5 V.

**Unidad completa de 60 m (RS-485).** Alimenta la unidad con 22–24 VCC (24 VCC nominal). Conecta un adaptador USB-RS-485 al par izquierdo (485+, 485−) de la regleta de señal. Por defecto: 9600 baudios, 8N1, dirección 1. Sin respuesta: intercambia 485+ y 485−. Distancia, nivel y llenado son registros de entrada float de 32 bits (función Modbus 04); el mapa de registros está en las [notas de protocolo](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md). La salida de 4–20 mA da el nivel en su propio par de bornes. Menú de pantalla (idioma, unidades, modo de visualización): consulta la [guía del menú de pantalla](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md) (en inglés).

La unidad de 60 m se entrega sin encapsular, así que puedes abrirla y usar la UART de la placa para todos los ajustes y la curva de eco.

## Herramientas y descargas

| Herramienta | Qué es |
|---|---|
| [Herramienta de nivel](/level/) | Herramienta de navegador para Chrome o Edge de escritorio, sin instalar. UART y RS-485 Modbus, datos de demostración, CSV |
| [App de Windows](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Las mismas funciones en Windows 10/11, sin instalar |
| [Guía de usuario, protocolo, hojas de datos](https://github.com/Kymopsis/radar-level-sensor-gui) | Repositorio de GitHub con la documentación y las hojas de datos en PDF |

Siguiente: [Usar la herramienta de nivel](level-tool).

## Consejos de montaje

![Por qué importa la lente: la placa sola emite un haz ancho (izquierda); la bocina y la lente lo estrechan a unos 8° (derecha), y paredes y escaleras dan menos ecos falsos.](img/beam-wide-vs-narrow-3d.webp)

- Monta el sensor perpendicular a la superficie, lejos del chorro de llenado y de la pared.
- Deja escaleras, agitadores y soldaduras fuera del haz cuando puedas, y usa el aprendizaje de ecos falsos para el resto.
- Mide primero el tanque vacío y guarda la curva de eco como referencia.

Comprar el kit o pedir precio por volumen: [página del producto](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
