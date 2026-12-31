# Plugins Stash de NewLouwa

[English](../README.md) · Français

Repère les extraits en double, change de piste audio ou organise tes tags. Ajoute une seule source indépendante à Stash, puis installe les outils de ton choix.

[Catalogue](#catalogue) · [Installation](#installation) · [Prérequis](#prérequis) · [Dépannage](#dépannage) · [ZIP](#installation-manuelle-de-secours)

![Better Tag installé au-dessus de la source NewLouwa ouverte sur Discovery, Giffy et Movies Toolkit](../docs/manager.png)

*En haut, les plugins installés. En dessous, ouvre NewLouwa pour voir les autres outils disponibles.*

## Installation

Dans **Paramètres → Plugins → Plugins disponibles**, ajoute une source nommée **NewLouwa** avec le chemin local **newlouwa**. Colle cette URL.

```text
https://newlouwa.github.io/Stash-Plugins/index.yml
```

![Formulaire Add source avec le nom NewLouwa, l’URL de l’index et le chemin local](../docs/source.png)

*Clique sur Confirm. Si NewLouwa existe déjà, conserve le chemin actuel et saute cette étape.*

### Essai avec Better Tag

1. Déplie **NewLouwa**, coche **Better Tag** et clique sur **Installer**.
2. Actualise la page. Vérifie que **Better Tag** et sa version apparaissent dans les plugins installés.
3. Consulte le [guide Better Tag](https://github.com/NewLouwa/BetterTag) pour examiner tes tags.

**Mises à jour** · Dans les plugins installés, recherche les mises à jour. Vérifie les mentions bêta et RC, coche les versions souhaitées et clique sur **Mettre à jour**.

![Liste des mises à jour vide avec Show all à côté du filtre](../docs/installed.png)

*Aucune mise à jour disponible ? Clique sur Show all pour retrouver la liste complète.*

Test sur une instance Docker vide de Stash 0.31.1 avec Better Tag 0.8.0. Ajout de la source, installation, rechargement et recherche de mises à jour réussis. Aucune version plus récente à appliquer. Vérifie la compatibilité de chaque projet.

### Essai avec Giffy

Si tu souhaites essayer une préversion, coche **Giffy** seul. Il fonctionne sans dépendance supplémentaire. Après installation, ouvre **GIFs** dans la grille de navigation. Tu y retrouveras les GIF et WebM sans piste audio déjà indexés. Vérifie ensuite la version dans **Plugins installés**.

<details>
<summary>Voir la version installée et les commandes de mise à jour</summary>

![Source NewLouwa et Giffy dans la liste des plugins installés sur un Stash isolé](../assets/plugins.png)

**Essai en laboratoire** — Sur Stash 0.32.1 dans Docker, une copie isolée du catalogue a présenté 14 plugins. Le test a couvert l’installation de Giffy 0.4.1 depuis un index de test, sa mise à jour vers 1.0.0-rc.2 puis sa désinstallation. Les autres plugins n’ont pas été testés durant cet essai.

</details>

## Catalogue

**Compare des extraits** avec Partial Duplicate Checker. **Associe films et scènes** avec Movies Toolkit. **Parcours les boucles vidéo** avec Giffy. Vérifie les prérequis ci-dessous pour les outils côté serveur.

| Plugin | Catégorie | Fonction |
| --- | --- | --- |
| [Better Tag](https://github.com/NewLouwa/BetterTag) | Vidéo | Modifier les tags des scènes, examiner les doublons et filtrer les collections. |
| [BetterPlayer](https://github.com/NewLouwa/StashBetterPlayer) | Vidéo | Choisir les pistes audio et les sous-titres, afficher les badges MKV et filtrer la bibliothèque. |
| [Stash Discovery](https://github.com/NewLouwa/StashDiscovery) | Vidéo | Recommandations personnalisées, scènes similaires et bilan de visionnage. |
| [Giffy (RC)](https://github.com/NewLouwa/Giffy) | GIFs | Galerie de GIF et de WebM sans piste audio, sélection et diaporama. |
| [Stash Audio](https://github.com/NewLouwa/StashAudio) | Audio | MP3 et MP4 sans vidéo, pochettes et interprètes. |
| [Movies Toolkit](https://github.com/NewLouwa/stash-movies-toolkit) | Films | Identifier les films et rapprocher les scènes. |
| [Storage Bar (ZIP)](../packages/storage-bar-0.5.0.zip) | Stockage | Consulter l’espace occupé par volume dans les paramètres et explorer les fichiers par catégorie. Python 3.9 ou supérieur. |
| [Partial Duplicate Checker](https://github.com/NewLouwa/PartialDupChecker) | Vidéo | Comparer les extraits et doublons partiels. |
| [Reencode](https://github.com/NewLouwa/StashReencode) | Vidéo | Estimer les gains, comparer la qualité et créer des copies HEVC. |
| [Performer Duplicates](https://github.com/NewLouwa/StashPerformerDuplicates) | Performers | Trouver les performers en double et les fusionner après un aperçu complet. Stash 0.31 ou supérieur. |
| [Source Watermark Detector](https://github.com/NewLouwa/SourceWatermarkDetector) | OCR | Identifier les studios par filigrane. |
| [Photo Review](https://github.com/NewLouwa/StashPhotoReview) | Photos | Trier les images et galeries (bêta). |
| [MEGA Import](https://github.com/NewLouwa/Mega_Import_Plugin) | Import | Importer depuis MEGA. Installer les dépendances Python au préalable. |
| [Hide Donate](https://github.com/NewLouwa/StashHideDonate) | UI | Masquer le lien de don. |
| [Stash Ember](https://github.com/NewLouwa/StashEmber) | UI | Thème noir et orange, grille compacte et bannières de profils. Extensions facultatives. |
| [Stash Custom Links](https://github.com/NewLouwa/StashCustomLinks) | UI | Ajouter des raccourcis de navigation. |

[Voir la démonstration de Stash Discovery avec des données fictives](https://raw.githubusercontent.com/NewLouwa/StashDiscovery/v0.8.0/docs/wrapped-fr.gif)

## Dépannage

- **Source vide** — Vérifie l’accès à l’index et aux ZIP depuis le serveur ou le conteneur Stash.
- **Installation manuelle existante** — Sauvegarde les réglages et les fichiers avant de migrer. Évite les doubles installations.
- **Mise à jour absente** — Vérifie la source et la version installée. Une copie extraite à la main se met à jour manuellement.
- **Échec d’une tâche** — Consulte les journaux dans les paramètres et vérifie les dépendances ci-dessous. Retire les données privées avant tout partage.

## Prérequis

### Docker Alpine · option tout-en-un

Pour **MEGA Import**, **Source Watermark Detector** et **Partial Duplicate Checker**, une même image fournit les dépendances. Les plugins restent installables et actualisables depuis la source NewLouwa.

1. Télécharge le [dépôt](https://github.com/NewLouwa/Stash-Plugins/archive/refs/heads/main.zip), décompresse-le et lance cette commande depuis sa racine.

```sh
docker build -t stash-with-plugins:v0.32.1 docker
```

2. Sur un service Docker Compose utilisant déjà Stash officiel v0.32.1 Alpine, sauvegarde la configuration et la base. Remplace uniquement la valeur de `image` par `stash-with-plugins:v0.32.1`, garde tes volumes et recrée le service. Conserve la référence précédente pour revenir en arrière.
3. Installe les plugins dans Stash. Connecte ton compte MEGA uniquement dans le plugin. L’OCR utilise les données anglaises de Tesseract.

Testé sur Linux x86-64. Pour une autre version ou une image personnalisée, garde ton image de base et vérifie la compatibilité dans une instance isolée avant de changer de service. Le [Dockerfile](../docker/Dockerfile) accepte `--build-arg STASH_IMAGE=…` pour une base Alpine compatible. Reconstruis l’image en cas de changement de base ou de dépendances.

### Sans cette image

Installe les dépendances dans l’environnement qui exécute Stash.

- **MEGA Import** utilise Python, `mega.py`, Requests et PyCryptodome. Suis le [guide du plugin](https://github.com/NewLouwa/Mega_Import_Plugin/blob/main/INSTALL.md) pour la compatibilité avec Tenacity.
- **Source Watermark Detector** requiert Tesseract avec les langues utiles, Pillow, pytesseract et Requests.
- **Partial Duplicate Checker** utilise FFmpeg, FFprobe, Python, `requests`, Pillow et NumPy dans le conteneur Stash. Le NumPy fourni cible uniquement Alpine x86-64 avec CPython 3.12. Avec Python 3.14, installez les bibliothèques compatibles dans votre image. La [purge planifiée](https://github.com/NewLouwa/PartialDupChecker/blob/main/fr/HELP.md#purge-planifiée) reste facultative. Avant de changer de source, sauvegarde la base et son registre `.trash`.
- **Reencode** nécessite Python 3.10+, FFmpeg 8 avec libx265 et SSIM, et un dossier privé accessible en écriture hors bibliothèque.
- **BetterPlayer, Movies Toolkit et Photo Review** utilisent Python pour leurs fonctions serveur. Les services de métadonnées peuvent nécessiter leurs propres clés.

## Installation manuelle de secours

Dans [l’index](../index.yml), repère le champ `path` du plugin et télécharge le ZIP correspondant dans [packages](../packages). Vérifie son empreinte SHA-256, extrais le contenu dans un dossier dédié sous le répertoire des plugins de Stash puis clique sur **Recharger les plugins**. Les mises à jour de cette copie sont manuelles.

## Option locale

1. Cloner le dépôt sur la machine qui exécute Stash. Lancer `python catalog.py serve` avec Python 3.10 ou supérieur. Le serveur écoute uniquement sur la boucle locale et ne sert que l’index et les paquets vérifiés. Le laisser actif pour l’installation et les mises à jour.
2. Dans **Paramètres → Plugins → Plugins disponibles**, ajouter la source `http://127.0.0.1:18081/index.yml` avec un chemin local distinct, par exemple `newlouwa`.
3. Installer le plugin voulu et actualiser le navigateur. Les mises à jour et la désinstallation se font dans **Plugins installés**. Éviter les doublons avec les installations manuelles.

Stash doit lui-même accéder à cette URL. Sous Docker, exécuter le serveur dans le même espace réseau que Stash ou servir uniquement `index.yml` et `packages/` sur un serveur privé de confiance accessible depuis Stash. Ne jamais inclure de jeton dans l’URL. Relancer le serveur après modification du catalogue.

## Ajouter un plugin

Chaque plugin conserve son dépôt. Le catalogue contient les ZIP validés, le registre et [l’index généré](../index.yml). Le ZIP doit avoir un seul manifeste (dans un sous-dossier pour Movies Toolkit) nommé selon l’identifiant du plugin, avec un nom et une version sémantique simples. Examiner les fichiers et comparer l’empreinte SHA-256 avec celle du mainteneur avant import.

```sh
python catalog.py add /chemin/plugin-1.0.0.zip --date "2026-12-17 14:00:00"
python catalog.py check
python -m unittest -v
```

Utiliser la date UTC réelle. Ne jamais réutiliser une version pour des contenus différents. Vérifier et enregistrer ensemble le ZIP, `plugins.json` et `index.yml`. Pour revenir à une version antérieure, restaurer son entrée dans le registre et lancer `python catalog.py build`. Réinstaller cette version si nécessaire.

La synchronisation vérifie les publications toutes les trois heures. Les mises à jour restent à installer dans Stash. Voir la [procédure](RELEASING.md).

Les outils du catalogue utilisent la [licence MIT](../LICENSE). Chaque plugin conserve sa licence.
