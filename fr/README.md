# Stash-Plugins

[English](../README.md) · Français

Catalogue commun des plugins Stash de NewLouwa.

| Plugin | Catégorie | Fonction |
| --- | --- | --- |
| [Better Tag](https://github.com/NewLouwa/BetterTag) | Vidéo | Filtrer les scènes par taille et date d’ajout. |
| [BetterPlayer](../packages/multitrack-0.9.1.zip) | Vidéo | Choisir les pistes audio et les sous-titres, afficher les badges MKV et filtrer la bibliothèque. |
| [Giffy](https://github.com/NewLouwa/Giffy) | GIFs | Galerie de GIF et de WebM sans piste audio, sélection et diaporama. |
| [Stash Audio](https://github.com/NewLouwa/StashAudio) | Audio | MP3 et MP4 sans vidéo, pochettes et interprètes. |

## Installation

1. Dans **Paramètres → Plugins → Plugins disponibles**, ajouter une source nommée **NewLouwa** avec le chemin local **newlouwa**. Utiliser cette URL.

```text
https://newlouwa.github.io/Stash-Plugins/index.yml
```

2. Installer le plugin souhaité puis actualiser le navigateur. Éviter les doublons avec les installations manuelles.

### Option locale

1. Cloner le dépôt sur la machine qui exécute Stash. Lancer `python catalog.py serve` avec Python 3.10 ou supérieur. Le serveur écoute uniquement sur la boucle locale et ne sert que l’index et les paquets vérifiés. Le laisser actif pour l’installation et les mises à jour.
2. Dans **Paramètres → Plugins → Plugins disponibles**, ajouter la source `http://127.0.0.1:18081/index.yml` avec un chemin local distinct, par exemple `newlouwa`.
3. Installer le plugin voulu et actualiser le navigateur. Les mises à jour et la désinstallation se font dans **Plugins installés**. Éviter les doublons avec les installations manuelles.

Stash doit lui-même accéder à cette URL. Sous Docker, exécuter le serveur dans le même espace réseau que Stash ou servir uniquement `index.yml` et `packages/` sur un serveur privé de confiance accessible depuis Stash. Ne jamais inclure de jeton dans l’URL. Relancer le serveur après modification du catalogue.

## Ajouter un plugin

Chaque plugin conserve son dépôt. Le catalogue contient les ZIP validés, le registre et [l’index généré](../index.yml). Le ZIP doit avoir à sa racine un seul manifeste nommé selon l’identifiant du plugin, avec un nom et une version sémantique simples. Examiner les fichiers et comparer l’empreinte SHA-256 avec celle du mainteneur avant import.

```sh
python catalog.py add /chemin/plugin-1.0.0.zip --date "2026-12-17 14:00:00"
python catalog.py check
python -m unittest -v
```

Utiliser la date UTC réelle. Ne jamais réutiliser une version pour des contenus différents. Vérifier et enregistrer ensemble le ZIP, `plugins.json` et `index.yml`. Pour revenir à une version antérieure, restaurer son entrée dans le registre et lancer `python catalog.py build`. Réinstaller cette version si nécessaire.

Le contrôle automatisé fonctionne en lecture seule. L’import manuel vérifie une archive GitHub et son empreinte avant de créer une branche à relire. La fusion reste séparée. Voir la [procédure de publication](RELEASING.md).

Les outils du catalogue utilisent la [licence MIT](../LICENSE). Chaque plugin conserve sa licence.
