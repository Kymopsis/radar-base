---
title: Guías y herramientas de radar en el navegador
nav: Resumen
description: Guías y herramientas de navegador para los kits de desarrollo de radar Kymopsis: Radar Base de 60 GHz y sensor de nivel por radar de 80 GHz. En el navegador, sin nube.
---
# Guías y herramientas de radar en el navegador

Guías de puesta en marcha y herramientas de navegador para los kits de desarrollo de radar Kymopsis: el **sensor de nivel por radar de 80 GHz** y el **Radar de 60 GHz de presencia y gestos** (presencia, gestos con la mano, respiración). Todo funciona en tu navegador o en tu propia red.

## Herramientas de navegador

[[cards]]
- **Herramienta de nivel** | Lee la distancia, la curva de eco y los ajustes del sensor de nivel de 80 GHz por UART o RS-485 Modbus. | /level/
- **App web Radar Base** | Conecta un Radar Base de 60 GHz por USB, instala el firmware abierto con un clic y mira los resultados en vivo. | /app/
[[/cards]]

> Las dos herramientas usan Web Serial: Chrome o Edge en un ordenador. En el móvil, lee estas guías o abre una placa Radar Base por Wi-Fi.

## Sensor de nivel por radar de 80 GHz

Un radar FMCW de 76–81 GHz para medir sin contacto el nivel de líquidos y sólidos en tanques, silos, fosos y pozos, con zona muerta de 6 cm. El firmware de nivel es fijo; el kit está pensado para medir nivel dentro de tanques y recipientes cerrados.

![Kits de nivel de 80 GHz en 3D: a la izquierda la placa de 60 m con bocina y lente de PTFE, a la derecha la de 20 m con su radomo de lente, desmontados y montados.](img/level-kits-3d.webp)

- **Kit de 20 m**: placa de radar + radomo con lente, ±2 mm en nuestro banco, UART de 3,3 V (adaptador USB-TTL incluido).
- **Unidad completa de 60 m**: lente grande en carcasa de aluminio con pantalla, ±4 mm, RS-485 Modbus RTU y 4–20 mA.
- **Kit para desarrolladores de 60 m**: la misma placa y lente grande; la carcasa la imprimes tú. UART de 3,3 V.

[[cards]]
- **Guía del sensor de nivel** | Qué versión elegir, cableado UART y RS-485, contenido de la caja. | level-sensor
- **Usar la herramienta de nivel** | Conectar, ajustar el rango, aprender ecos falsos, leer Modbus, exportar CSV. | level-tool
[[/cards]]

## Radar de 60 GHz de presencia y gestos (Radar Base)

Detecta personas, gestos de la mano y respiración con un radar de 60 GHz y ve los resultados en tu ordenador, tu móvil o en Home Assistant. Radar Base es la placa ESP32-S3 del kit que lo hace posible.

Radar Base conecta un módulo de radar mmWave de 60 GHz con tu ordenador, tu móvil y tu hogar inteligente.
El trabajo de radar lo hace el propio radar en su chip; Radar Base le carga apps de radar, convierte sus resultados en
un formato JSON sencillo y los ofrece por USB y Wi-Fi.

![Módulos de radar de 60 GHz en 3D, misma escala: a la izquierda la placa con antena PCB que usa Radar Base, a la derecha el módulo con antena en el encapsulado (AiP).](img/radar-boards-3d.webp)

[[cards]]
- **Primeros pasos** | De la caja a resultados en vivo en unos 15 minutos: presencia, gestos, respiración (experimental, no médico). | getting-started
- **En el navegador por USB** | Conecta, abre la app web en Chrome o Edge y listo. Sin Wi-Fi. | usb
- **En el Wi-Fi de casa** | Accede en http://kymradar.local desde cualquier móvil u ordenador de casa. | wifi
- **Home Assistant y ESPHome** | Descubrimiento automático por MQTT, o el componente ESPHome. | home-assistant
- **Tu propia integración** | Lee los resultados en JSON por USB o WebSocket desde cualquier programa. | json-api
- **Descargas** | Radar Studio para Windows, firmware abierto, código fuente. | downloads
[[/cards]]

### Cómo encaja todo

[[diagram]]

| Parte | Qué hace |
|---|---|
| Módulo de radar | Ejecuta las apps de radar: cada app hace toda la cadena de señal en el radar y envía resultados |
| Radar Base (ESP32-S3) | Carga apps de radar, traduce los resultados a JSON, transmite datos sin procesar, sirve la app web, se une a tu Wi-Fi |
| App web | Elige una tarea, mira resultados en vivo, cambia ajustes. La misma app por Wi-Fi y por USB, en 11 idiomas |
| Tu propio código | Lee los resultados JSON por USB o WebSocket |
| Hogar inteligente | Home Assistant con MQTT (detección automática), componente ESPHome |

### Hardware probado

| Hardware | Estado |
|---|---|
| Kit de desarrollo Kymopsis Radar Base | Probado. Funciona nada más sacarlo de la caja; perfil de placa incluido |
| Montaje DIY de Kymopsis: ESP32-S3 DevKit y el módulo de radar de 60 GHz en su placa portadora, cableados como en [Primeros pasos](getting-started) | Probado. Funciona nada más sacarlo de la caja; perfil de placa incluido |
| Otras placas y módulos de radar | Sin probar. Comprueba tú la asignación de pines y el perfil de placa; la app mostrará entonces «Placa desconocida, ángulos sin calibrar» |

### Ediciones abierta y de kit de desarrollo

| Función | Firmware abierto | Firmware del kit de desarrollo |
|---|---|---|
| Ejecutar apps de radar desde la memoria del radar, vistas en directo | Sí | Sí |
| JSON por USB y Wi-Fi, app web en 11 idiomas | Sí | Sí |
| Wi-Fi doméstico, punto de acceso de respaldo, Home Assistant (MQTT) | Sí | Sí |
| Flujo de datos sin procesar, ajustes y autoprueba | Sí | Sí |
| Grabar una app en la flash propia del radar, con copia de seguridad | - | Sí |
| Grabación por lotes: PASS / FAIL, contador, registro CSV | - | Sí |
| Perfil de placa fijado en fábrica | - | Sí |

## Consigue el hardware

| Kit | Dónde |
|---|---|
| Kit de sensor de nivel por radar de 80 GHz | [Página del producto](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| Kit de desarrollo Radar Base de 60 GHz | [Página del producto](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| Volumen, módulos pregrabados o firmware a medida | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

Ninguna de estas herramientas necesita una cuenta en la nube. Tus datos de radar se quedan en tus dispositivos.
