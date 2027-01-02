# Promesses 2027

App de fact-checking et de chiffrage des programmes de la présidentielle 2027 (1er tour 11 avril 2027, 2d tour 25 avril 2027). 8 candidats : Le Pen, Mélenchon, Lisnard, Glucksmann, Philippe, Attal, Zemmour, Retailleau (ordre = moyenne des sondages, calculée depuis `pipeline/data/sondages.json`). Interface et contenus en français, mobile d'abord. Le porteur du projet écrit en français familier ; répondre en français.

## Règle n°1 : neutralité
Même traitement pour tous les candidats, toujours. Avant toute modification d'une mesure, d'un verdict, d'un texte ou d'une étude, chercher les mesures du même type chez les autres candidats et appliquer la même règle. Pas d'adjectifs de jugement, pas d'obstacle ou de formulation sévère réservé à un seul camp. Le site de campagne d'un candidat n'est jamais une source sur un autre. Agrégateurs et sites non officiels : marqués comme tels (`weak_domains`, `NOFF` dans `life.py`).

## Pipeline (source de vérité : `pipeline/`)
```
python3 pipeline/run.py     # corrections → totaux → build → public/index.html, public/data/promesses-2027.json
python3 tests/smoke.py      # Playwright + Chromium
```
- Ne jamais éditer `public/`, METHODOLOGIE.md ni le tableau du README à la main (générés par `run.py`) ; la CI vérifie qu'ils correspondent aux sources.
- **Guide de développement : [DEVELOPPER.md](DEVELOPPER.md)** (circuit d'une modification, où modifier quoi, liste de contrôle).
- **À chaque changement**, dans le même commit : registre `pipeline/data/suivi.json` (ajouter les manques et points à trancher ; un point réglé est fermé et déplacé dans `suivi-archive.json`, jamais supprimé), historique `D.changelog` (une entrée par sujet et par jour, ajoutée après les autres car la dernière s'affiche en haut), date `D['asof']` dans le bloc daté de `corrections.py`. Un arbitrage (méthode, interprétation, changement important d'un total) se tranche en appliquant les règles communes aux faits vérifiés (délégation du porteur du projet, 27/10/2026) : la décision, la règle appliquée et les sources sont notées dans le registre et signalées dans la PR. Seul un choix sans règle applicable ni fait décisif reste un point `a_trancher`.
- `pipeline/base.json` : état consolidé des programmes au 2/01/2027. `corrections.py` : outils, sondages, puis les corrections postérieures, datées par bloc (« review 93 »…), puis **les totaux sont calculés en dernier** (ne rien modifier après le bloc `# --- totaux`). Anciens blocs (revues 1 à 92) : `git show avant-consolidation:pipeline/corrections.py`.
- `build.py` : textes de la méthode (`D.method` ; METHODOLOGIE.md en est généré par `run.py`, ne pas l'éditer à la main) et historique (`D.changelog`, voir ci-dessus).
- `life.py` : volet vie quotidienne. `OVR` = même lecture d'une étude pour un même type de mesure ; `VFLIP` = même test « précis / intention » (un changement de droit nommé est précis) ; règle stable (2/01/2027) : au plus cinq propositions par thème, les précises confirmées en 2026 restent, seules des précises de 2026 (les plus récentes puis l’ordre du document, sans doublon) comblent les places libres ou remplacent les non reconfirmées (intentions d’abord), puis les intentions de 2026 ; `NIV` = niveau de chaque lecture. `OVR` et `NIV` restent contrôlés par le pipeline mais ne sont plus publiés (bloc « études » retiré le 8/11/2026) : le site n'affiche que les propositions et les sources qui les attribuent au candidat (`life-attribution.json`), sans avis d'études ni étiquette d'efficacité.
- `data/quiz_plain.json` : textes du quiz en langage courant (`[texte, concrètement]`) ; pas de coût, pas de faisabilité, pas de chiffre qui trahit le candidat. Une mesure sans entrée n'apparaît pas dans le quiz. Les propositions « Vie quotidienne » précises et reconfirmées y entrent aussi : clé `candidat.thème.n` (n-ième proposition du thème), valeur `[texte, concrètement, texte publié]` ; le pipeline échoue si la proposition publiée change.
- `data/quiz_effets.json` : constat, « Pour » et « Contre » de chaque proposition du quiz (format dans `pipeline/quizfx.py`). Même exigence pour toutes, sans fausse symétrie ; preuves et cas observés en France ; ni nom, ni coût, ni faisabilité, ni morale. Règles complètes : [REGLES.md](REGLES.md).
- `pages.py` : aperçu des liens partagés (WhatsApp, réseaux) et référencement de l'accueil (balises, plan du site, robots.txt) ; `static/` : fichiers copiés dans `public/` (image `og.png`, icônes, `_headers`).
- `template.html` : toute l'app (HTML/CSS/JS sans dépendance). Fonctionne en artifact claude.ai (`window.claude`) et en site autonome (`WEB` : fonctions `/api/report`, `/api/reports`).

## Règles de chiffrage
**Lire [REGLES.md](REGLES.md) avant tout changement de chiffre, de verdict, de simulateur ou de quiz** : valeurs communes, objectifs en niveau, budgets ligne à ligne, verdicts, plans de postes, simulateur. L'essentiel :
- Md€/an, effet sur le solde public, année pleine 2030, euros 2026 ; + améliore le solde. Médiane des chiffrages crédibles, sinon calcul ascendant ; pas d'effets macro de bouclage.
- Une même mesure vaut le même montant chez tous. Une recette, une économie ou une contrepartie ne compte que si elle est identifiée et chiffrable.
- Hors total : mesures non reconfirmées en 2026 (`a_confirmer`), paramètre clé non publié (`claude.nc`), doublons (`claude.exclude`).
- Le verdict porte sur la voie juridique et pratique, jamais sur le coût.
- Textes publiés : aucune note de travail ni identifiant `Sxxx` (`run.py` échoue sinon).

## À surveiller
Scrutin : 11 et 25 avril 2027 (décret attendu fin janvier, S482). État de la campagne, candidat par candidat, et règle des sondages : [VEILLE.md](VEILLE.md), à mettre à jour à chaque revue.

## Déploiement
Site : https://p2027.org (domaine personnalisé ; `promesses-2027.pages.dev` = adresse technique du projet). Cloudflare Pages, sortie `public/` + `functions/`, pas de build côté Cloudflare, pas de wrangler.toml (liaisons et secrets réglés dans le tableau de bord). Déploiement : `npx wrangler pages deploy public --project-name promesses-2027`, ou automatique via `.github/workflows/deploy.yml` une fois les secrets posés. Voir DEPLOY.md. Pas d'assistant IA (retiré le 27/10/2026). Secrets : `ADMIN_TOKEN`, `SALT` ; KV : `LIMITS`, `REPORTS`.
