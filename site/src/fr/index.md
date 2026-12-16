---
title: Guides et outils radar dans le navigateur
nav: Vue d'ensemble
description: Guides et outils navigateur pour les kits de développement radar Kymopsis : Radar Base 60 GHz et capteur de niveau radar 80 GHz. Dans le navigateur, sans cloud.
---
# Guides et outils radar dans le navigateur

Guides de mise en route et outils navigateur pour les kits de développement radar Kymopsis : le **capteur de niveau radar 80 GHz** et le **Radar 60 GHz de présence et de gestes** (présence, gestes de la main, respiration). Tout fonctionne dans votre navigateur ou sur votre propre réseau.

## Outils navigateur

[[cards]]
- **Outil capteur de niveau** | Lire la distance, la courbe d'écho et les réglages du capteur de niveau 80 GHz en UART ou RS-485 Modbus. | /level/
- **Appli web Radar Base** | Connecter un Radar Base 60 GHz en USB, installer le firmware ouvert en un clic, suivre les résultats en direct. | /app/
[[/cards]]

> Les deux outils utilisent Web Serial : Chrome ou Edge sur ordinateur. Sur téléphone, lisez ces guides ou ouvrez une carte Radar Base en Wi-Fi.

## Capteur de niveau radar 80 GHz

Un radar FMCW 76–81 GHz pour mesurer sans contact le niveau de liquides et de solides dans les cuves, silos, puisards et puits, avec une zone morte de 6 cm. Le firmware de niveau est figé ; le kit est destiné à la mesure de niveau dans des cuves et récipients fermés.

![Kits de niveau 80 GHz en 3D : à gauche la carte 60 m avec cornet et lentille PTFE, à droite la carte 20 m avec son radôme lentille, démontés et assemblés.](img/level-kits-3d.webp)

- **Kit 20 m** : carte radar + radôme à lentille, ±2 mm sur notre banc, UART 3,3 V (adaptateur USB-TTL inclus).
- **Unité complète 60 m** : grande lentille dans un boîtier en aluminium avec afficheur, ±4 mm, RS-485 Modbus RTU et 4–20 mA.
- **Kit développeur 60 m** : même carte et grande lentille ; vous imprimez le boîtier. UART 3,3 V.

[[cards]]
- **Guide du capteur de niveau** | Quelle version choisir, câblage UART et RS-485, contenu du colis. | level-sensor
- **Utiliser l'outil de niveau** | Connexion, plage, apprentissage des faux échos, lecture Modbus, export CSV. | level-tool
[[/cards]]

## Radar 60 GHz de présence et de gestes (Radar Base)

Détectez la présence, les gestes de la main et la respiration avec un radar 60 GHz, et voyez les résultats sur votre ordinateur, votre téléphone ou dans Home Assistant. Radar Base est la carte ESP32-S3 du kit qui rend cela possible.

Radar Base relie un module radar mmWave 60 GHz à votre ordinateur, à votre téléphone et à votre maison connectée.
Le travail radar est fait par le radar sur sa propre puce ; Radar Base y charge des applis radar, transforme leurs
résultats en un format JSON simple et les diffuse en USB et en Wi-Fi.

![Modules radar 60 GHz en 3D, même échelle : à gauche la carte à antenne PCB utilisée avec Radar Base, à droite le module à antenne intégrée au boîtier (AiP).](img/radar-boards-3d.webp)

[[cards]]
- **Bien démarrer** | Du carton aux résultats en direct en 15 minutes environ : présence, gestes, respiration (expérimental, non médical). | getting-started
- **Dans le navigateur en USB** | Branchez, ouvrez l'appli web dans Chrome ou Edge, c'est tout. Pas besoin de Wi-Fi. | usb
- **Sur le Wi-Fi de la maison** | Accessible à http://kymradar.local depuis n'importe quel téléphone ou ordinateur de la maison. | wifi
- **Home Assistant et ESPHome** | Découverte automatique MQTT, ou le composant ESPHome. | home-assistant
- **Votre propre intégration** | Lire les résultats en JSON par USB ou WebSocket depuis n'importe quel programme. | json-api
- **Téléchargements** | Radar Studio pour Windows, firmware ouvert, code source. | downloads
[[/cards]]

### Comment tout s'articule

[[diagram]]

| Élément | Ce qu'il fait |
|---|---|
| Module radar | Exécute les applis radar : chaque appli fait toute la chaîne de traitement du signal sur le radar et envoie des résultats |
| Radar Base (ESP32-S3) | Charge les applis radar, traduit les résultats en JSON, diffuse les données brutes, sert l'appli web, rejoint votre Wi-Fi |
| Appli web | Choisissez une tâche, suivez les résultats en direct, modifiez les réglages. La même appli en Wi-Fi et en USB, en 11 langues |
| Votre propre code | Lit les résultats JSON via USB ou WebSocket |
| Maison connectée | Home Assistant via MQTT (découverte automatique), composant ESPHome |

### Matériel testé

| Matériel | État |
|---|---|
| Kit de développement Kymopsis Radar Base | Testé. Fonctionne dès la sortie de la boîte ; profil de carte inclus |
| Montage DIY Kymopsis : ESP32-S3 DevKit et le module radar 60 GHz sur sa carte porteuse, câblés comme dans [Prise en main](getting-started) | Testé. Fonctionne dès la sortie de la boîte ; profil de carte inclus |
| Autres cartes et modules radar | Non testé. Vérifiez vous-même l'attribution des broches et le profil de carte ; l'appli affiche alors « Carte inconnue, angles non calibrés » |

### Éditions ouverte et kit de développement

| Fonction | Firmware ouvert | Firmware du kit de développement |
|---|---|---|
| Exécuter des applis radar depuis la mémoire du radar, vues en direct | Oui | Oui |
| JSON via USB et Wi-Fi, appli web en 11 langues | Oui | Oui |
| Wi-Fi domestique, point d'accès de secours, Home Assistant (MQTT) | Oui | Oui |
| Flux de données brutes, réglages et autotest | Oui | Oui |
| Écrire une appli dans la flash du radar, avec sauvegarde | - | Oui |
| Flashage par lots : PASS / FAIL, compteur, journal CSV | - | Oui |
| Profil de carte défini en usine | - | Oui |

## Obtenir le matériel

| Kit | Où |
|---|---|
| Kit capteur de niveau radar 80 GHz | [Page produit](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| Kit de développement Radar Base 60 GHz | [Page produit](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| Volumes, modules préprogrammés ou firmware sur mesure | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

Aucun de ces outils ne demande de compte cloud. Vos données radar restent sur vos appareils.
