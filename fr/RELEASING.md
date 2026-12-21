# Vérifications avant diffusion

[English](../RELEASING.md)

1. Confirmer l’autorisation de diffusion de chaque plugin, archive, capture et licence. Examiner l’historique et écarter de la copie à diffuser tout élément non autorisé.
2. Vérifier le brouillon de version et ses empreintes sur une instance jetable, sans accès à la bibliothèque de production.
3. Le workflow Sync plugin sources vérifie toutes les trois heures les index et publications publics définis dans `sync.py`. MEGA utilise les quatre fichiers d’exécution d’un même commit de main. BetterPlayer reste publié directement ici. Pour tester la synchronisation, installer PyYAML et exécuter `python sync.py`, puis `python catalog.py check` et `python -m unittest`.
4. Incrémenter la version et la date UTC. Une modification à version identique, une régression ou une empreinte incorrecte interrompt la publication. Giffy et Photo Review peuvent inclure des préversions. La tâche peut aussi être lancée dans Actions.
5. Conserver les ID et les chemins des installations existantes. Sauvegarder les données locales avant toute migration. Stash propose les mises à jour selon la date du paquet. Le catalogue ne les installe pas.
