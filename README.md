# Promesses 2027

Les programmes des candidats à la présidentielle française de 2027 (1er tour le 11 avril 2027, second tour le 25 avril), chiffrés mesure par mesure avec une méthode unique, confrontés aux estimations indépendantes publiées et aux obstacles juridiques. Simulateur personnel, quiz à l'aveugle, faisabilité, et un volet « vie quotidienne » (sécurité, santé, école, environnement, logement, libertés, économie, rayonnement).

**Site : [p2027.org](https://p2027.org)**

<!-- totaux:debut (généré par pipeline/run.py, ne pas modifier à la main) -->
Données à jour au 2 janvier 2027 : 8 candidats, 212 mesures.

| Candidat | Parti | Mesures chiffrées | Effet sur le déficit en 2030 (Md€/an) | Fourchette à 80 % |
| --- | --- | --- | --- | --- |
| Marine Le Pen | RN | 32 | −112,5 | −141,1 à −93,5 |
| Jean-Luc Mélenchon | LFI | 38 | −271,0 | −300,3 à −226,4 |
| David Lisnard | Nouvelle Énergie | 17 | −138,9 | −176,3 à −103,8 |
| Raphaël Glucksmann | PS-Place publique | 9 | −97,6 | −119,8 à −71,7 |
| Édouard Philippe | Horizons | 12 | −38,5 | −42,4 à −1,3 |
| Gabriel Attal | Renaissance | 11 | −72,9 | −84,5 à −68,4 |
| Éric Zemmour | Reconquête | 25 | −159,6 | −173,4 à −112,7 |
| Bruno Retailleau | LR | 24 | −27,6 | −35,1 à −15,1 |
<!-- totaux:fin -->

Un montant négatif creuse le déficit. Ces totaux supposent que toutes les mesures passent, y compris celles qui exigent une révision de la Constitution ou des traités. Les mesures non reconfirmées en 2026 et celles dont un paramètre clé n'est pas publié sont hors total.

## Structure

```
public/            le site, tel qu'il est servi (index.html autonome + data/promesses-2027.json)
functions/api/     fonctions Cloudflare Pages : report (signalements), reports (lecture admin)
lib/               code partagé des fonctions
pipeline/          la source de vérité
  base.json        programmes et chiffrages, état consolidé au 2/01/2027
  corrections.py   corrections datées postérieures, sondages, totaux (simulation à 20 000 tirages), résumés
  life.py          volet « vie quotidienne » : fusion, test « précis / intention », lecture commune des études
  build.py         méthode, historique, injection des données dans le gabarit
  template.html    l'app (HTML, CSS, JS sans dépendance)
  data/            vie quotidienne, quiz, sondages, repères officiels, registre de suivi
  run.py           lance tout et écrit public/
tests/smoke.py     test de bout en bout (Playwright)
```

## Construire

```
python3 pipeline/run.py        # reconstruit public/
python3 tests/smoke.py         # vérifie l'app (Playwright + Chromium)
```

Rien n'est à modifier à la main dans `public/` ni dans le tableau ci-dessus : on modifie `pipeline/`, puis on relance `run.py`. La CI GitHub vérifie que le site versionné correspond aux sources.

Pour faire évoluer le site (où modifier quoi, registre des manques, historique, liste de contrôle) : [DEVELOPPER.md](DEVELOPPER.md).

## Déployer

Voir [DEPLOY.md](DEPLOY.md) (Cloudflare Pages, déploiement automatique à chaque push).

## Méthode

Voir [METHODOLOGIE.md](METHODOLOGIE.md) et l'onglet « Méthode » de l'app.

## Contester un chiffre

Voir [CONTRIBUER.md](CONTRIBUER.md), ou le bouton « Signaler une erreur » sur chaque fiche. Toute correction acceptée est datée dans l'historique de l'app.

## Licences

Code : MIT. Données : CC BY 4.0 (citer « Promesses 2027 »). Les sources citées restent la propriété de leurs auteurs.
