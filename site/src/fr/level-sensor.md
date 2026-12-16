---
title: Capteur de niveau radar 80 GHz
nav: Guide du capteur de niveau
group: Level sensor
description: Kit capteur de niveau radar 80 GHz Kymopsis : versions, caractéristiques, câblage UART 3,3 V et RS-485 Modbus RTU, outils gratuits.
---
# Capteur de niveau radar 80 GHz

Un radar FMCW 76–81 GHz qui mesure sans contact la distance jusqu'à une surface liquide ou solide : cuves, silos, IBC, puisards, puits et canaux ouverts. La carte fournit la distance en mètres, une courbe d'écho et la force du signal ; les outils de configuration fonctionnent dans Chrome ou Edge et sous Windows.

> Kit de développement pour ingénieurs, pas un transmetteur de niveau certifié. Le firmware de niveau est figé (non reprogrammable) et le kit est destiné à la mesure de niveau dans des cuves et récipients fermés.

## Quelle version

| | Kit 20 m | Unité complète 60 m | Kit développeur 60 m |
|---|---|---|---|
| Contenu | Carte radar, radôme à lentille, adaptateur USB-TTL et câbles | Carte derrière une grande lentille, boîtier en aluminium, afficheur intégré | Même carte et grande lentille ; boîtier à imprimer à partir de notre STL |
| Portée | 15 m typique, 20 m standard, jusqu'à 30 m avec la lentille | Jusqu'à 60 m | Selon votre boîtier et l'alignement |
| Précision (notre banc) | ±2 mm | ±4 mm | - |
| Faisceau | 100° × 80° carte nue, resserré par la lentille | 8° | 8° |
| Sortie | UART 3,3 V, 115200 bauds | RS-485 Modbus RTU, 4–20 mA, afficheur | UART 3,3 V, 115200 bauds |
| Alimentation | 3,3 V, 135 mA typique (alimentation de 1 A) | 22–24 VCC, 0,5 W max | 3,3 V |
| Montage | Radôme à lentille fileté | Filetage process G1½, IP67 | Filetage de lentille G1½ |

![Photos réelles, de gauche à droite : kit 20 m, kit développeur 60 m, appareil complet 60 m.](img/level-versions-photo.webp)

Prenez le kit 20 m pour des seaux, cuves et puisards de quelques mètres où le millimètre compte. Prenez une version 60 m pour les silos hauts et les puits : le faisceau étroit évite les échos des parois.

## Câblage

**Kit 20 m et kit développeur 60 m (UART).** Réglez l'adaptateur USB-TTL sur **3,3 V**, puis câblez :

| Adaptateur | Carte radar |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3,3 V (ou une alimentation 3,3 V séparée, 1 A) | 3,3 V |

Réglages : 115200 bauds, 8N1. Si rien n'arrive, vérifiez que TX et RX sont croisés et que l'adaptateur est en 3,3 V et non en 5 V.

**Unité complète 60 m (RS-485).** Alimentez l'unité en 22–24 VCC (24 VCC nominal). Reliez un adaptateur USB-RS-485 à la paire de gauche (485+, 485−) du bornier signal. Par défaut : 9600 bauds, 8N1, adresse 1. Pas de réponse : inversez 485+ et 485−. Distance, niveau et taux de remplissage sont des registres d'entrée float 32 bits (fonction Modbus 04) ; la table des registres est dans les [notes de protocole](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md). La sortie 4–20 mA porte le niveau sur sa propre paire de bornes. Menu d'affichage (langue, unités, mode d'affichage) : voir le [guide du menu d'affichage](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md) (en anglais).

L'unité 60 m est livrée non surmoulée : vous pouvez l'ouvrir et utiliser l'UART de la carte pour tous les réglages et la courbe d'écho.

## Outils et téléchargements

| Outil | Ce que c'est |
|---|---|
| [Outil capteur de niveau](/level/) | Outil navigateur pour Chrome ou Edge sur ordinateur, sans installation. UART et RS-485 Modbus, données de démo, CSV |
| [Application Windows](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Mêmes fonctions sous Windows 10/11, sans installation |
| [Guide utilisateur, protocole, fiches techniques](https://github.com/Kymopsis/radar-level-sensor-gui) | Dépôt GitHub avec la documentation et les fiches techniques PDF |

Suite : [Utiliser l'outil de niveau](level-tool).

## Conseils de montage

![Pourquoi la lentille compte : la carte seule émet un faisceau large (à gauche) ; cornet et lentille le resserrent à environ 8° (à droite), d’où moins de faux échos sur les parois et échelles.](img/beam-wide-vs-narrow-3d.webp)

- Montez le capteur perpendiculairement à la surface, loin du jet d'alimentation et de la paroi.
- Gardez échelles, agitateurs et soudures hors du faisceau si possible, puis faites un apprentissage des faux échos pour le reste.
- Mesurez d'abord la cuve vide et gardez la courbe d'écho comme référence.

Acheter le kit ou demander un prix en volume : [page produit](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
