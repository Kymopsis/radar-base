---
title: Usare lo strumento del sensore di livello
nav: Usare lo strumento livello
group: Level sensor
description: Come usare lo strumento da browser Kymopsis per il sensore di livello: collegamento UART o RS-485, portata e zona morta, apprendimento dei falsi echi, registri Modbus, esportazione CSV.
---
# Usare lo strumento del sensore di livello

Lo [strumento livello](/level/) gira interamente nel tuo browser: non viene caricato nulla. Serve **Chrome o Edge** su computer (Web Serial). Senza hardware, premi **Dati demo** per vedere come funziona.

[[cards]]
- **Apri lo strumento livello** | Chrome o Edge su computer, senza installazione. | /level/
- **Meglio l'app per Windows** | Stesse funzioni, per PC senza Chrome o Edge. | https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest
[[/cards]]

![Lo strumento di livello con i dati demo: distanza, curva d’eco con il picco segnato e andamento della distanza.](img/level-tool-demo.webp)

## Prima misura via UART

1. Collega la scheda come nella [guida al sensore di livello](level-sensor) e inserisci l'adattatore USB-TTL nel computer.
2. Apri lo strumento, scegli **UART · scheda radar**, 115200 baud, premi **Connetti…** e seleziona la porta seriale dell'adattatore.
3. La distanza appare in metri con minimo, massimo, media e deviazione standard. La curva d'eco mostra ogni riflessione; il picco più alto dovrebbe essere la tua superficie.

## Impostazioni di misura

| Impostazione | Cosa fa |
|---|---|
| Zona morta | Gli echi più vicini vengono ignorati (predefinito 0,06 m) |
| Portata max | Distanza massima cercata. Più corta dà una curva d'eco più fine: 0,04 m per cella fino a 20 m, 0,16 m oltre |
| Offset sensore | Sposta la distanza indicata, per esempio alla flangia del serbatoio |
| Intervallo | Tempo tra due misure, almeno 100 ms |
| Flusso curva d'eco | Spegnilo se ti serve solo la distanza |

Dopo la connessione premi **Leggi tutte le impostazioni dal dispositivo** per vedere cosa è salvato nella scheda.

## Apprendimento dei falsi echi

Anche gli oggetti fissi nel serbatoio (scale, saldature, ingressi) riflettono. L'apprendimento li registra per ignorarli:

1. Svuota il serbatoio, o portalo a un livello noto sotto la zona da apprendere.
2. Nella scheda **Apprendimento** scegli **Intera portata**, una **Zona** o la **Zona restante**, poi premi **Apprendi falsi echi**.
3. Imposta **Mostra** su **Curva dei falsi echi** per controllare. Se vincono ancora echi piccoli, alza la soglia.

## RS-485 Modbus (unità completa 60 m)

Scegli **RS-485 · Modbus RTU**, 9600 baud, 8N1, indirizzo 1, profilo **Kymopsis 60 m complete unit**, poi connetti. Lo strumento interroga distanza, livello e riempimento. Inserisci l'altezza del contenitore per ricavare livello e riempimento dalla distanza. La modalità RS-485 è un semplice master Modbus RTU: per un altro trasmettitore di livello scegli la funzione 03 o 04, l'ordine delle parole e i registri, oppure incolla un profilo JSON in **Registri personalizzati**.

## Scheda Dispositivo e CSV

- **Dispositivo**: impostare l'indirizzo (1–247) e il livello di trasmissione, leggere l'intensità del segnale, riavviare o ripristinare le impostazioni di fabbrica.
- **Esporta CSV** salva ogni lettura con data e ora; **Cancella** avvia una nuova serie.

Problemi? Consulta la [guida utente](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/user-guide.md) o scrivi a support@kymopsis.com.
