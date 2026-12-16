---
title: Sensore di livello radar a 80 GHz
nav: Guida al sensore di livello
group: Level sensor
description: Kit sensore di livello radar a 80 GHz Kymopsis: versioni, specifiche, cablaggio UART a 3,3 V e RS-485 Modbus RTU, strumenti gratuiti.
---
# Sensore di livello radar a 80 GHz

Un radar FMCW a 76–81 GHz che misura senza contatto la distanza da una superficie liquida o solida: serbatoi, silos, IBC, pozzetti, pozzi e canali aperti. La scheda fornisce la distanza in metri, una curva d'eco e l'intensità del segnale; gli strumenti di configurazione girano in Chrome o Edge e su Windows.

> Kit di sviluppo per ingegneri, non un trasmettitore di livello certificato. Il firmware di livello è fisso (non riprogrammabile) e il kit è pensato per la misura di livello all'interno di serbatoi e contenitori chiusi.

## Quale versione

| | Kit 20 m | Unità completa 60 m | Kit sviluppatore 60 m |
|---|---|---|---|
| Contenuto | Scheda radar, radome con lente, adattatore USB-TTL e cavi | Scheda dietro una grande lente, custodia in alluminio, display integrato | Stessa scheda e grande lente; stampi la custodia dal nostro STL |
| Portata | 15 m tipici, 20 m standard, fino a 30 m con la lente | Fino a 60 m | Dipende da custodia e allineamento |
| Precisione (nostro banco) | ±2 mm | ±4 mm | - |
| Fascio | 100° × 80° scheda nuda, più stretto con la lente | 8° | 8° |
| Uscita | UART a 3,3 V, 115200 baud | RS-485 Modbus RTU, 4–20 mA, display | UART a 3,3 V, 115200 baud |
| Alimentazione | 3,3 V, 135 mA tipici (usa un alimentatore da 1 A) | 22–24 VCC, max 0,5 W | 3,3 V |
| Montaggio | Radome con lente filettato | Filettatura di processo G1½, IP67 | Filettatura lente G1½ |

![Foto reali, da sinistra: kit 20 m, kit di sviluppo 60 m, unità completa 60 m.](img/level-versions-photo.webp)

Scegli il kit 20 m per secchi, serbatoi e pozzetti di pochi metri dove contano i millimetri. Scegli una versione 60 m per silos alti e pozzi: il fascio stretto tiene lontani gli echi delle pareti.

## Cablaggio

**Kit 20 m e kit sviluppatore 60 m (UART).** Imposta l'adattatore USB-TTL a **3,3 V**, poi collega:

| Adattatore | Scheda radar |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3,3 V (o un alimentatore 3,3 V separato, 1 A) | 3,3 V |

Impostazioni: 115200 baud, 8N1. Se non arriva nulla, verifica che TX e RX siano incrociati e che l'adattatore sia a 3,3 V e non a 5 V.

**Unità completa 60 m (RS-485).** Alimenta l'unità a 22–24 VCC (24 VCC nominali). Collega un adattatore USB-RS-485 alla coppia di sinistra (485+, 485−) della morsettiera di segnale. Predefinito: 9600 baud, 8N1, indirizzo 1. Nessuna risposta: scambia 485+ e 485−. Distanza, livello e riempimento sono registri di input float a 32 bit (funzione Modbus 04); la mappa dei registri è nelle [note di protocollo](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md). L'uscita 4–20 mA porta il livello su una propria coppia di morsetti. Menu del display (lingua, unità, modalità di visualizzazione): vedi la [guida al menu del display](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md) (in inglese).

L'unità 60 m è spedita non resinata: puoi aprirla e usare la UART della scheda per tutte le impostazioni e la curva d'eco.

## Strumenti e download

| Strumento | Cos'è |
|---|---|
| [Strumento livello](/level/) | Strumento da browser per Chrome o Edge su computer, senza installazione. UART e RS-485 Modbus, dati demo, CSV |
| [App per Windows](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Stesse funzioni su Windows 10/11, senza installazione |
| [Guida utente, protocollo, datasheet](https://github.com/Kymopsis/radar-level-sensor-gui) | Repository GitHub con la documentazione e i datasheet PDF |

Avanti: [Usare lo strumento livello](level-tool).

## Consigli di montaggio

![Perché conta la lente: la scheda nuda emette un fascio largo (sinistra); tromba e lente lo stringono a circa 8° (destra), così pareti e scale danno meno falsi echi.](img/beam-wide-vs-narrow-3d.webp)

- Monta il sensore perpendicolare alla superficie, lontano dal getto di carico e dalla parete.
- Tieni scale, agitatori e saldature fuori dal fascio quando puoi, poi usa l'apprendimento dei falsi echi per il resto.
- Misura prima il serbatoio vuoto e conserva la curva d'eco come riferimento.

Acquista il kit o chiedi un prezzo per volumi: [pagina prodotto](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
