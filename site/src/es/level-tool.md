---
title: Usar la herramienta del sensor de nivel
nav: Usar la herramienta de nivel
group: Level sensor
description: Cómo usar la herramienta de navegador de Kymopsis para el sensor de nivel: conectar por UART o RS-485, ajustar rango y zona muerta, aprender ecos falsos, leer registros Modbus y exportar CSV.
---
# Usar la herramienta del sensor de nivel

La [herramienta de nivel](/level/) funciona por completo en tu navegador: no se sube nada. Necesita **Chrome o Edge** de escritorio (Web Serial). Sin hardware, pulsa **Datos de demostración** para ver cómo funciona.

[[cards]]
- **Abrir la herramienta de nivel** | Chrome o Edge de escritorio, sin instalar. | /level/
- **Mejor la app de Windows** | Las mismas funciones, para PC sin Chrome ni Edge. | https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest
[[/cards]]

![La herramienta de nivel con datos de demostración: distancia, curva de eco con el pico marcado y tendencia de distancia.](img/level-tool-demo.webp)

## Primera medida por UART

1. Cablea la placa como en la [guía del sensor de nivel](level-sensor) y conecta el adaptador USB-TTL al ordenador.
2. Abre la herramienta, elige **UART · placa de radar**, 115200 baudios, pulsa **Conectar…** y selecciona el puerto serie del adaptador.
3. La distancia aparece en metros con mínimo, máximo, media y desviación típica. La curva de eco muestra cada reflexión; el pico más alto debería ser tu superficie.

## Ajustes de medida

| Ajuste | Qué hace |
|---|---|
| Zona muerta | Se ignoran los ecos más cercanos (0,06 m por defecto) |
| Rango máximo | Distancia más lejana que se busca. Más corto da una curva de eco más fina: 0,04 m por celda hasta 20 m, 0,16 m por encima |
| Desplazamiento del sensor | Desplaza la distancia indicada, por ejemplo a la brida del tanque |
| Intervalo | Tiempo entre medidas, 100 ms o más |
| Flujo de curva de eco | Desactívalo si solo necesitas la distancia |

Tras conectar, pulsa **Leer todos los ajustes del dispositivo** para ver lo guardado en la placa.

## Aprendizaje de ecos falsos

Los objetos fijos de un tanque (escaleras, soldaduras, entradas) también reflejan. El aprendizaje los registra para ignorarlos:

1. Vacía el tanque, o llévalo a un nivel conocido por debajo de la zona que vas a aprender.
2. En la pestaña **Aprendizaje** elige **Todo el rango**, una **Región** o la **Región restante** y pulsa **Aprender ecos falsos**.
3. Cambia **Mostrar** a **Curva de ecos falsos** para comprobarlo. Si aún ganan ecos pequeños, sube el umbral.

## RS-485 Modbus (unidad completa de 60 m)

Elige **RS-485 · Modbus RTU**, 9600 baudios, 8N1, dirección 1, perfil **Kymopsis 60 m complete unit** y conecta. La herramienta consulta distancia, nivel y llenado. Introduce la altura del recipiente para obtener nivel y llenado a partir de la distancia. El modo RS-485 es un maestro Modbus RTU sencillo: para otro transmisor de nivel, elige la función 03 o 04, el orden de palabras y los registros, o pega un perfil JSON en **Registros personalizados**.

## Pestaña Dispositivo y CSV

- **Dispositivo**: ajustar la dirección (1–247) y el nivel de transmisión, leer la intensidad de señal, reiniciar o restablecer valores de fábrica.
- **Exportar CSV** guarda cada lectura con marca de tiempo; **Borrar** empieza una serie nueva.

¿Problemas? Consulta la [guía de usuario](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/user-guide.md) o escribe a support@kymopsis.com.
