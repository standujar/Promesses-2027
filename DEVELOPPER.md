# Faire évoluer Promesses 2027

Guide pratique pour toute modification du site, qu'elle soit faite par une personne ou par Claude. Les règles de fond (neutralité, chiffrage) sont dans [CLAUDE.md](CLAUDE.md) et [METHODOLOGIE.md](METHODOLOGIE.md) ; la revue périodique suit [.claude/skills/revue/SKILL.md](.claude/skills/revue/SKILL.md).

## 1. Le circuit d'une modification

1. Partir de `main` à jour et créer une branche : `git checkout -b sujet/court`.
2. Modifier **uniquement les sources** (`pipeline/`, `tests/`, documentation). Jamais `public/` ni le tableau du README à la main : ils sont générés.
3. Reconstruire et tester :
   ```
   python3 pipeline/run.py     # régénère public/ et le tableau du README
   python3 tests/smoke.py      # Playwright + Chromium
   ```
   Dans un conteneur Claude Code : `pip install playwright==$(node -e "console.log(require('playwright/package.json').version)")` puis lancer avec `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`.
4. Mettre à jour **les trois fichiers de suivi** (section 2), dans le même commit que le changement.
5. Commit, push, PR vers `main`. La CI vérifie que `public/` et le README correspondent aux sources. La fusion sur `main` redéploie le site (Cloudflare Pages).

Pour un changement de fond (chiffre, verdict, texte qui compare des candidats), faire relire la PR par une seconde personne ou une session Claude indépendante avant de fusionner.

## 2. À chaque changement : registre, historique, date

### Registre des manques et des points à trancher : `pipeline/data/suivi.json`
C'est la liste de ce qui manque, reste incertain ou attend une décision. Une routine (ou une personne) la reprend à chaque revue.

- **Ajouter un point** dès qu'on découvre un manque qu'on ne règle pas tout de suite : lien mort, source faible, mesure à reconfirmer, paramètre non publié, annonce attendue à une date, nouvelle mesure à chiffrer, ou **décision à prendre** (`a_trancher`).
- **Fermer un point** quand il est réglé : `statut: "resolu"`, `resolution` (ce qui a été fait, PR ou commit), `maj` à la date du jour, puis déplacement dans `pipeline/data/suivi-archive.json`. On ne supprime jamais un point. Un nouvel identifiant suit le plus grand des deux fichiers.
- **Mettre `derniere_revue`** à la date du jour après une revue.

Types : `lien_mort`, `source_faible`, `a_confirmer`, `non_chiffrable`, `annonce_attendue`, `a_ajouter`, `a_verifier`, `a_trancher`. Format complet : section « Format du registre » de la [skill revue](.claude/skills/revue/SKILL.md).

Règle d'or : **un changement qui demande un arbitrage** (méthode, interprétation, neutralité, changement important d'un total) **se tranche en appliquant les règles communes aux faits vérifiés** (délégation du porteur du projet, 27/10/2026). La décision, la règle appliquée et les sources sont notées dans le registre (`resolution`) et signalées dans la PR. Seul un choix sans règle applicable ni fait décisif reste un point `a_trancher`.

### Historique affiché sur le site : `D['changelog']` dans `pipeline/build.py`
- Tout changement **visible** sur le site (chiffre, texte, fonctionnalité) a une entrée.
- Une nouvelle entrée s'ajoute **après les autres lignes `D['changelog'].insert(0, …)`** : la dernière ajoutée s'affiche en haut.
- **Une seule entrée par sujet et par jour** : si le quiz change trois fois dans la journée, on complète l'entrée existante au lieu d'en empiler trois.
- Format : `{'date':'JJ/MM/AAAA','text':"Phrase courte, ce qui change pour le lecteur."}`. Pas de jargon interne, pas de nom de fichier.

### Date « Mis à jour le »
`D['asof']`, fixée dans le bloc daté de `pipeline/corrections.py` (ex. `D['asof']='27 octobre 2026'`). À changer dès que les données ou les textes changent. Elle alimente l'en-tête du site et le README.

## 3. Où modifier quoi

`pipeline/base.json` contient l'état consolidé au 2/01/2027. Les corrections suivantes s'écrivent dans un bloc daté de `corrections.py` avec ses outils (`val`, `texte`, `verdict`, `base`, `estimation`, `ajout`, `non_comptee`, `remplace_urls`), qui échouent si la valeur ou le texte attendu a changé. Les anciens blocs (revues 1 à 92) se lisent avec `git show avant-consolidation:pipeline/corrections.py`. Règles communes : [REGLES.md](REGLES.md).

| Je veux… | Fichier | Règle |
|---|---|---|
| Corriger un chiffre, un verdict, une source, un texte de mesure | `pipeline/corrections.py`, **nouveau bloc daté** `# --- review N : objet (JJ/MM/AAAA)` placé avant `# --- quiz` | Jamais après `# --- totaux` (sauf les résumés, bloc `# --- résumés gabarit`). Chercher les mesures du même type chez les autres candidats et appliquer la même règle. |
| Remplacer un lien mort | `remplace_urls({ancien: nouveau})` dans le bloc daté | Le pipeline échoue si un remplacement ne sert pas. Une copie archivée est signalée « (copie archivée) ». |
| Volet vie quotidienne | `pipeline/data/life-*.json`, `pipeline/life.py` (`OVR`, `VFLIP`), `pipeline/data/life-attribution.json` | Même test « précis / intention » pour tous ; les lectures d'études (`OVR`, `NIV`) restent contrôlées mais ne sont plus publiées (bloc « études » retiré le 8/11/2026). Chaque proposition affichée a une source qui parle pour le candidat (lui-même, son site ou son parti, un média reconnu qui le cite) ; une proposition ajoutée ou réécrite a son entrée, texte exact, dans `life-attribution.json`. |
| Quiz : texte d'une proposition | `pipeline/data/quiz_plain.json` (`[texte, concrètement]`) | Pas de coût, pas de faisabilité, pas de chiffre qui trahit le candidat. Sans entrée, la mesure n'est pas dans le quiz. Proposition « Vie quotidienne » (précise et reconfirmée seulement) : clé `candidat.thème.n`, valeur `[texte, concrètement, texte publié]`. |
| Quiz : « Pour » et « Contre » | `pipeline/data/quiz_effets.json` (format dans `pipeline/quizfx.py`) | Un constat (la réalité française mesurée visée par la proposition, chiffre officiel, sans cause ni jugement), puis le meilleur argument réel de chaque côté (100 caractères environ, sans pays) : un fait que la mesure ne dit pas d'elle-même (effet mesuré, ordre de grandeur, effet de bord), jamais la mesure redite à l'envers, même test des deux côtés ; la force des preuves de chacun, 0 à 3 cas réels sourcés par côté. Même méthode pour toutes les mesures, sans fausse symétrie : rien d'inventé pour équilibrer, aucun exemple faible ou obscur (pertinent, observé, source reconnue, non isolé). Mêmes cas pour les mesures du même type ; aucune source qui nomme un candidat (titre, adresse ou contenu). |
| Simulateur : paramètres d'un candidat | clé `sim` du candidat, dans `pipeline/corrections.py` (blocs « simulateur ») | Un gain publié et confirmé en 2026 compte (compté ou non dans le total, au montant minimal d'une fourchette, sans le financement) ; aucun gain pour une mesure non confirmée ou sans montant publié (une note) ; mêmes hypothèses pour une même mesure ; les pertes comptées comme les gains, sous la même forme. |
| Simulateur : droit actuel | `D['statu_quo']`, dans le bloc daté de `pipeline/corrections.py` | Valeur et source officielle (service-public.gouv.fr, Insee…). |
| Simulateur ou quiz : calcul, affichage | `pipeline/template.html` | Ajouter un contrôle dans `tests/smoke.py` pour tout nouveau réglage ou toute nouvelle règle. |
| Sondages et ordre des candidats | `pipeline/data/sondages.json` (calcul et départage des égalités dans le bloc « sondages » de `corrections.py`) | Dernière vague de chaque institut dont le terrain s'est achevé dans les 15 jours, 15e jour compris (changer `date`), fourchette [bas, haut] des hypothèses publiées, chaque score vérifié sur la notice de la Commission des sondages ; ne pas saisir de score pour un candidat non testé (moyenne sur les seuls instituts qui le testent) ; avant de remplacer les vagues, recopier l'ordre affiché dans `ordre_precedent` (il départage les égalités exactes) ; la moyenne et l'ordre sont recalculés seuls. |
| Aperçu des liens partagés, référencement | `pipeline/pages.py` (balises, plan du site, robots.txt ; adresse du site : `SITE_URL`, par défaut https://p2027.org), `pipeline/static/` (copié dans `public/` : image d'aperçu `og.png` 1200 × 630, icônes, `_headers`) | Image sans chiffre ni sondage (elle ne vieillit pas) ; moins de 600 Ko pour WhatsApp. |
| Texte de méthode | `D['method']` dans `pipeline/build.py` | `METHODOLOGIE.md` en est généré par `run.py` (ne pas l'éditer à la main ; la CI vérifie qu'il est à jour). |
| Déploiement | `DEPLOY.md` | — |

## 4. Avant de pousser : liste de contrôle

- [ ] `python3 pipeline/run.py` et `python3 tests/smoke.py` passent.
- [ ] Même règle appliquée aux mesures du même type chez tous les candidats ; aucun mot de jugement ; le site d'un candidat n'est source que sur lui-même.
- [ ] Toute URL ajoutée a été ouverte et dit bien ce qu'on lui fait dire.
- [ ] Registre `suivi.json` à jour (points ouverts, résolus, à trancher).
- [ ] Entrée d'historique (une par sujet et par jour, ajoutée en dernier) et date `asof` à jour.
- [ ] Méthode (`D['method']`, d'où METHODOLOGIE.md est généré) à jour si une règle change.
- [ ] Rien d'édité à la main dans `public/` ni dans le tableau du README.

## 5. Tests automatiques (`tests/smoke.py`)

Ils vérifient notamment : pas d'erreur JS ni de débordement à 360 px (clair et sombre) ; version ordinateur (1100, 1440 et 1920 px : colonnes, fiches sur trois colonnes, barre des candidats fixe, total immobile entre les onglets, sans débordement ; téléphone : candidats sur deux lignes en haut, bande d'une ligne qui glisse en haut de l'écran en descendant ; à partir de 1100 px, styles dans le bloc « ordinateur » de `template.html`, enveloppes transparentes sur mobile) ; quiz équilibré (20 duels, 5 apparitions par candidat), sans proposition répétée, chaque proposition avec ses deux explications ; résultat du quiz (une pastille par proposition vue, chiffre et classement identiques au calcul, thème marqué compté double, égalités jamais départagées, texte copié fidèle, pas de débordement) ; thèmes choisis à l'accueil plus présents sans casser l'équilibre ; sondages affichés égaux à la moyenne des instituts et candidats rangés selon elle ; aperçu des liens partagés et référencement (balises, image 1200 × 630, plan du site, robots.txt) ; simulateur sans montant absurde ni texte invalide, chaque réglage qui change au moins un résultat, pas de saut brutal pour +100 € de salaire (seule exception : au-delà du dernier montant publié d'un gain donné en quelques points, où la baisse ne dépasse pas ce montant), une ligne « Salaire enseignant » chez chaque candidat dont une fiche « enseignants » est comptée, gel limité aux prestations nommées, gain publié en un ou quelques points du salaire appliqué entre ces points, au prorata sous le premier, et rien au-delà du dernier (avec une note) sauf quand le mécanisme vaut pour tous les salaires (au prorata au-delà aussi), impôt sur le revenu des gains de salaire calculé de la même façon pour tous (rien sous le seuil d'imposition, montants égaux au calcul de référence à 1 € près) ; SMIC relevé et point d'indice non additionnés pour un agent public ; gain publié qui remplace une baisse déjà calculée sans s'y ajouter (Lisnard) ; barème publié de baisse de CSG appliqué à chaque salaire et plafonné au-delà du dernier seuil, SMIC « baisse de CSG comprise » sans addition (Glucksmann) ; minimum social au barème publié et réduction d'impôt sur les intérêts d'emprunt affichée « jusqu'à » son plafond (Retailleau) ; suppression de la CSG sur les salaires au prorata, plafonnée au gain publié par écrit (270 € par mois), sans addition du « droit au brut » (Attal) ; prime d'activité étudiante, part publiée des revenus dans la limite du plafond publié (Le Pen) ; minimum vieillesse non reconfirmé absent des notes ; service obligatoire des jeunes lu dans les données de chaque candidat ; profil AAH (hausse, perte selon la condition des minima, gel) ; profil « en couple » (impôt du foyer égal au calcul de référence, réformes du quotient de chaque candidat, fin du quotient conjugal) ; minimum vieillesse (hausse, perte selon la condition des minima ou la condition propre au minimum vieillesse quand le candidat la publie, aides « réservées aux Français » Européens compris, hors UE déjà soumis à dix ans, gel nommé, couple jugé par personne) ; cantine gratuite (frais indiqués, note sans frais) ; droits d'inscription des étudiants étrangers (« jusqu'à », non ajoutés ; note sans montant) ; nouveaux réglages sans débordement à 360 px ; impôt des retraités (fin de l'abattement de 10 %, rien sous le seuil) ; durée du chômage dans les deux sens ; notes des mesures comptées que le simulateur ne calcule pas ; « Qu'est-ce qui peut passer ? » et répartition des verdicts sur les seules mesures retenues ; sites faibles repérés par leur nom d'hôte exact (franceinfo.fr n'est pas un agrégateur), et chaque thème de la Vie quotidienne avec une source qui n'en est pas un ; date de la moyenne des sondages affichée ; nombres et unités insécables (résumé de Glucksmann à 360 px). Le pipeline vérifie aussi qu'une source a une seule année (`run.py`) et, pour la Vie quotidienne (`life.py`), que chaque lecture a un niveau, qu'aucune entrée de `NIV` ni de `VFLIP` ne reste sans usage, et que chaque proposition affichée a au moins une source qui parle pour le candidat, affichée, qui n'est ni un agrégateur, ni un site non officiel, ni une étude (`life-attribution.json`). Un nouveau comportement s'accompagne d'un nouveau contrôle.
