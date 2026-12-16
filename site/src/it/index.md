---
title: Guide e strumenti radar nel browser
nav: Panoramica
description: Guide e strumenti da browser per i kit di sviluppo radar Kymopsis: Radar Base a 60 GHz e sensore di livello radar a 80 GHz. Nel browser, senza cloud.
---
# Guide e strumenti radar nel browser

Guide di configurazione e strumenti da browser per i kit di sviluppo radar Kymopsis: il **sensore di livello radar a 80 GHz** e il **Radar a 60 GHz per presenza e gesti** (presenza, gesti della mano, respirazione). Tutto gira nel tuo browser o nella tua rete.

## Strumenti nel browser

[[cards]]
- **Strumento livello** | Leggi distanza, curva d'eco e impostazioni del sensore di livello a 80 GHz via UART o RS-485 Modbus. | /level/
- **App web Radar Base** | Collega un Radar Base a 60 GHz via USB, installa il firmware aperto con un clic, guarda i risultati dal vivo. | /app/
[[/cards]]

> Entrambi gli strumenti usano Web Serial: Chrome o Edge su computer. Sul telefono leggi queste guide, oppure apri una scheda Radar Base via Wi-Fi.

## Sensore di livello radar a 80 GHz

Un radar FMCW a 76–81 GHz per misurare senza contatto il livello di liquidi e solidi in serbatoi, silos, pozzetti e pozzi, con zona morta di 6 cm. Il firmware di livello è fisso; il kit è pensato per la misura di livello all'interno di serbatoi e contenitori chiusi.

![Kit di livello a 80 GHz in 3D: a sinistra la scheda 60 m con tromba e lente in PTFE, a destra la scheda 20 m con il radome a lente, smontati e montati.](img/level-kits-3d.webp)

- **Kit 20 m**: scheda radar + radome con lente, ±2 mm al nostro banco, UART a 3,3 V (adattatore USB-TTL incluso).
- **Unità completa 60 m**: grande lente in custodia in alluminio con display, ±4 mm, RS-485 Modbus RTU e 4–20 mA.
- **Kit sviluppatore 60 m**: stessa scheda e grande lente; la custodia la stampi tu. UART a 3,3 V.

[[cards]]
- **Guida al sensore di livello** | Quale versione scegliere, cablaggio UART e RS-485, contenuto della confezione. | level-sensor
- **Usare lo strumento livello** | Collegare, impostare la portata, apprendere i falsi echi, leggere Modbus, esportare CSV. | level-tool
[[/cards]]

## Radar a 60 GHz per presenza e gesti (Radar Base)

Rileva persone, gesti della mano e respiro con un radar a 60 GHz e vedi i risultati sul computer, sul telefono o in Home Assistant. Radar Base è la scheda ESP32-S3 del kit che lo rende possibile.

Radar Base collega un modulo radar mmWave a 60 GHz al tuo computer, al tuo telefono e alla tua smart home.
Il lavoro radar lo fa il radar sul proprio chip; Radar Base vi carica le app radar, trasforma i loro risultati in un
semplice formato JSON e li rende disponibili via USB e Wi-Fi.

![Moduli radar a 60 GHz in 3D, stessa scala: a sinistra la scheda con antenna PCB usata con Radar Base, a destra il modulo con antenna nel package (AiP).](img/radar-boards-3d.webp)

[[cards]]
- **Per iniziare** | Dalla scatola ai risultati dal vivo in circa 15 minuti: presenza, gesti, respirazione (sperimentale, non medico). | getting-started
- **Nel browser via USB** | Collega, apri l'app web in Chrome o Edge, fatto. Niente Wi-Fi. | usb
- **Sul Wi-Fi di casa** | Raggiungibile su http://kymradar.local da qualsiasi telefono o computer di casa. | wifi
- **Home Assistant ed ESPHome** | Rilevamento automatico MQTT, oppure il componente ESPHome. | home-assistant
- **La tua integrazione** | Leggi i risultati in JSON via USB o WebSocket da qualsiasi programma. | json-api
- **Download** | Radar Studio per Windows, firmware aperto, codice sorgente. | downloads
[[/cards]]

### Come si incastra tutto

[[diagram]]

| Parte | Cosa fa |
|---|---|
| Modulo radar | Esegue le app radar: ogni app svolge l'intera catena del segnale sul radar e riporta i risultati |
| Radar Base (ESP32-S3) | Carica le app radar, traduce i risultati in JSON, trasmette i dati grezzi, serve l'app web, si unisce al tuo Wi-Fi |
| App web | Scegli un'attività, guarda i risultati in tempo reale, cambia le impostazioni. Stessa app via Wi-Fi e via USB, in 11 lingue |
| Il tuo codice | Legge i risultati JSON via USB o WebSocket |
| Smart home | Home Assistant tramite MQTT (rilevamento automatico), componente ESPHome |

### Hardware testato

| Hardware | Stato |
|---|---|
| Kit di sviluppo Kymopsis Radar Base | Testato. Funziona subito; profilo scheda incluso |
| Montaggio DIY Kymopsis: ESP32-S3 DevKit e il modulo radar a 60 GHz sulla sua scheda portante, cablati come in [Per iniziare](getting-started) | Testato. Funziona subito; profilo scheda incluso |
| Altre schede e moduli radar | Non testato. Controlla tu l'assegnazione dei pin e il profilo scheda; l'app mostrerà allora «Scheda sconosciuta, angoli non calibrati» |

### Edizioni aperta e kit di sviluppo

| Funzione | Firmware aperto | Firmware del kit di sviluppo |
|---|---|---|
| Eseguire app radar dalla memoria del radar, viste in tempo reale | Sì | Sì |
| JSON via USB e Wi-Fi, app web in 11 lingue | Sì | Sì |
| Wi-Fi di casa, hotspot di riserva, Home Assistant (MQTT) | Sì | Sì |
| Flusso di dati grezzi, impostazioni e autotest | Sì | Sì |
| Scrivere un'app nella flash del radar, con backup | - | Sì |
| Scrittura in serie: PASS / FAIL, contatore, registro CSV | - | Sì |
| Profilo scheda impostato in fabbrica | - | Sì |

## Acquista l'hardware

| Kit | Dove |
|---|---|
| Kit sensore di livello radar a 80 GHz | [Pagina prodotto](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| Kit di sviluppo Radar Base a 60 GHz | [Pagina prodotto](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| Volumi, moduli pre-programmati o firmware personalizzato | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

Nessuno di questi strumenti richiede un account cloud. I tuoi dati radar restano sui tuoi dispositivi.
