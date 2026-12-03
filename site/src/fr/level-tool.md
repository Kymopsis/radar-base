---
title: Utiliser l'outil capteur de niveau
nav: Utiliser l'outil de niveau
group: Level sensor
description: Utiliser l'outil navigateur Kymopsis pour capteur de niveau : connexion UART ou RS-485, portée et zone morte, apprentissage des faux échos, registres Modbus, export CSV.
---
# Utiliser l'outil capteur de niveau

L'[outil capteur de niveau](/level/) fonctionne entièrement dans votre navigateur : rien n'est envoyé. Il faut **Chrome ou Edge** sur ordinateur (Web Serial). Sans matériel, appuyez sur **Données de démo** pour voir comment il fonctionne.

[[cards]]
- **Ouvrir l'outil capteur de niveau** | Chrome ou Edge sur ordinateur, sans installation. | /level/
- **Plutôt l'application Windows** | Mêmes fonctions, pour les PC sans Chrome ni Edge. | https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest
[[/cards]]

![L’outil de niveau avec ses données de démo : distance, courbe d’écho avec le pic marqué, et tendance de distance.](img/level-tool-demo.webp)

## Première mesure en UART

1. Câblez la carte comme dans le [guide du capteur de niveau](level-sensor) et branchez l'adaptateur USB-TTL sur l'ordinateur.
2. Ouvrez l'outil, choisissez **UART · carte radar**, 115200 bauds, puis **Connecter…** et sélectionnez le port série de l'adaptateur.
3. La distance s'affiche en mètres avec min, max, moyenne et écart type. La courbe d'écho montre chaque réflexion ; le pic le plus haut doit être votre surface.

## Réglages de mesure

| Réglage | Effet |
|---|---|
| Zone morte | Les échos plus proches sont ignorés (0,06 m par défaut) |
| Portée max | Distance la plus lointaine recherchée. Plus courte, la courbe d'écho est plus fine : 0,04 m par case jusqu'à 20 m, 0,16 m au-delà |
| Décalage capteur | Décale la distance indiquée, par exemple jusqu'à la bride de la cuve |
| Intervalle | Temps entre deux mesures, 100 ms ou plus |
| Flux de courbe d'écho | À couper si seule la distance vous intéresse |

Après connexion, appuyez sur **Lire tous les réglages de l'appareil** pour voir ce qui est enregistré dans la carte.

## Apprentissage des faux échos

Les objets fixes d'une cuve (échelles, soudures, arrivées) réfléchissent aussi. L'apprentissage les enregistre pour les ignorer :

1. Videz la cuve, ou amenez-la à un niveau connu sous la zone à apprendre.
2. Dans l'onglet **Apprentissage**, choisissez **Toute la portée**, une **Zone** ou la **Zone restante**, puis **Apprendre les faux échos**.
3. Passez **Afficher** sur **Courbe des faux échos** pour vérifier. Si de petits échos l'emportent encore, montez le seuil.

## RS-485 Modbus (unité complète 60 m)

Choisissez **RS-485 · Modbus RTU**, 9600 bauds, 8N1, adresse 1, profil **Kymopsis 60 m complete unit**, puis connectez. L'outil interroge distance, niveau et remplissage. Saisissez la hauteur de la cuve pour obtenir niveau et remplissage à partir de la distance. Le mode RS-485 est un maître Modbus RTU simple : pour un autre transmetteur de niveau, choisissez la fonction 03 ou 04, l'ordre des mots et les registres, ou collez un profil JSON sous **Registres personnalisés**.

## Onglet Appareil et CSV

- **Appareil** : régler l'adresse (1–247) et le niveau d'émission, lire la force du signal, redémarrer ou revenir aux réglages d'usine.
- **Exporter CSV** enregistre chaque mesure horodatée ; **Effacer** démarre une nouvelle série.

Un souci ? Consultez le [guide utilisateur](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/user-guide.md) ou écrivez à support@kymopsis.com.
