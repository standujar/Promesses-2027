"""Fusionne la dimension « vie quotidienne » dans D (D.life, D.baseline).
Entrées : data/life-a.json, data/life-b.json, data/life-eco.json, data/life-social.json, data/baseline.json, data/evidence_levels.json,
data/life-attribution.json (pour chaque proposition affichée, les sources qui parlent pour le candidat : contrôle du bloc « review 34 »)
Même test « vérifiable » appliqué à toutes les propositions, quel que soit le candidat."""
import json, re, os
H = os.path.dirname(os.path.abspath(__file__))
J = lambda f: json.load(open(os.path.join(H, 'data', f)))
VERIF = re.compile(r"\d|\b(loi|décret|référendum|ordonnance|article|révision constitutionnelle|proposition de loi|projet de loi|directive|règlement européen)\b", re.I)
THEMES = ['securite', 'sante', 'ecole', 'environnement', 'logement', 'libertes', 'economie', 'social', 'rayonnement']

import html
OLD = re.compile(r"\s*\((non reconfirm[ée]e?s? en 2026|programme 2022|2022)\)", re.I)
def norm_prop(p):
    t = p['text'] if isinstance(p, dict) else p
    t = html.unescape(re.sub(r"\s+", " ", t)).strip().rstrip('.')
    old = bool(OLD.search(t)); t = OLD.sub('', t).strip()
    v = p.get('verifiable') if isinstance(p, dict) else None
    if not isinstance(v, bool): v = bool(VERIF.search(t))
    return {'text': t, 'verifiable': v, 'old': old}

# Même type de mesure → même lecture des études, chez tous les candidats.
IPP_PP = {'label': 'IPP – Note n°105 peines planchers', 'year': 2024, 'url': 'https://www.ipp.eu/wp-content/uploads/2024/03/Note_IPP_105_peines_planchers.pdf'}
PP = "Peines planchers (2007-2014) : pas d'effet dissuasif immédiat, récidive ciblée −13 % à quatre ans, ≈ 4 000 années de détention en plus par an (IPP, 2024)."
OVR = {
 ('le-pen', 'securite'): {'evidence': PP + " Nouvelles places de prison vite comblées (Sénat, 2023).", 'evidence_level': 'mitigee', 'add': [IPP_PP]},
 ('philippe', 'securite'): {'evidence': PP + " Bracelet plutôt que courte prison : récidive −6 à 7 points (Henneguelle, 2016).", 'evidence_level': 'mitigee', 'add': [IPP_PP]},
 ('retailleau', 'securite'): {'evidence': PP, 'evidence_level': 'mitigee'},
 ('philippe', 'economie'): {'evidence': "Heures sup défiscalisées (TEPA) : pas d'effet significatif sur les heures travaillées (IPP, 2012). Chômage plus court de 12 %, mais emplois peu durables (Dares, 2025). Impôts de production : baisse de 2021 sans effet mesurable sur l'investissement (IPP, 2025).", 'evidence_level': 'mitigee', 'add': [{'label': 'IPP, impôts de production', 'year': 2025, 'url': 'https://www.ipp.eu/wp-content/uploads/2025/10/FS_ImpotsProductions-9.pdf'}]},
 ('zemmour', 'securite'): {'evidence': "Expulsions après arrestation (États-Unis) : pas d'effet observable sur la criminalité (Miles & Cox, 2014). " + PP, 'evidence_level': 'non_demontree'},
}

# Sites non officiels d'un candidat, et agrégateurs : toute la liste D['weak_domains'] (fixée par merge), testée sur le nom d'hôte exact
# ou un sous-domaine, jamais sur une sous-chaîne de l'adresse (même test que l'app : franceinfo.fr n'est pas « info.fr ») ; review 32 (31/10/2026)
from urllib.parse import urlparse
NONOFF = ('wikiglucksmann.fr', 'lisnard.cards')
WEAKD = []
def host_in(u, doms):
    h = (urlparse(u).hostname or '').lower()
    return bool(h) and any((h == d or h.endswith('.' + d)) if '.' in d else d in h.split('.') for d in doms)
def NOFF(u, lab):
    if 'non officiel' in lab or 'agrégateur' in lab: return ''
    if host_in(u, NONOFF): return ' (non officiel)'
    if host_in(u, WEAKD): return ' (agrégateur)'
    return ''


RENO = "Rénovation énergétique : économies réelles de 5 à 6,6 %, environ 42 % des gains théoriques (Insee-SDES, 2026)."
SRU = "Loi SRU : son article 55 explique près de la moitié des logements sociaux construits dans les communes visées (CGDD, 2014) ; pas d'évaluation d'une suppression."
EPR = "Cour des comptes (2025) : prolonger les réacteurs reste moins cher que le neuf ; coût des six premiers EPR2 +30 % (67,4 Md€), risque d'échec."
RTE = "RTE (2021) : neutralité carbone impossible sans développement significatif des renouvelables ; nouveaux réacteurs économiquement pertinents."
VED = "Rapport Védrine (2012) : effets du retour dans le commandement intégré de l'OTAN mitigés ; une nouvelle sortie réduirait les leviers d'influence de la France."
UEU = "Baisser la contribution à l'UE demande l'unanimité."
HEN = " Bracelet plutôt que courte prison : récidive −6 à 7 points (Henneguelle, 2016)."
HEN_S = {'label': 'Journal of Law and Economics, bracelet', 'year': 2016, 'url': 'https://chicagounbound.uchicago.edu/jle/vol59/iss3/6/'}
# Reprises d'agence (AFP, via connaissancedesenergies.org) remplacées par l'original officiel, chez tous les candidats qui les citent (registre S027, 29/10/2026)
EPR_S = {'label': "Cour des comptes, « La filière EPR : une dynamique nouvelle, des risques persistants »", 'year': 2025, 'url': 'https://www.ccomptes.fr/fr/publications/la-filiere-epr-une-dynamique-nouvelle-des-risques-persistants'}
MAINT_S = {'label': "Cour des comptes, « La maintenance du parc électronucléaire d'EDF en France »", 'year': 2025, 'url': 'https://www.ccomptes.fr/fr/publications/la-maintenance-du-parc-electronucleaire-dedf-en-france'}
HCC_S = {'label': "Haut Conseil pour le climat, rapport annuel 2026", 'year': 2026, 'url': 'https://www.hautconseilclimat.fr/publications/dangers-climatiques-la-france-face-a-ses-responsabilites/'}
RTE_S = {'label': "RTE, Futurs énergétiques 2050, résumé exécutif (vie-publique.fr)", 'year': 2021, 'url': 'https://vie-publique.fr/files/rapports/fichiers_joints/282232-resume-executif.pdf'}
ORIG = {'connaissancedesenergies.org/afp/programme-depr-': EPR_S, 'connaissancedesenergies.org/afp/prolonger-jusqua-60-ans-': MAINT_S,
        'connaissancedesenergies.org/afp/climat-la-france-nest-pas-prete-': HCC_S, 'connaissancedesenergies.org/afp/il-serait-pertinent-': RTE_S,
        'connaissancedesenergies.org/afp/futurs-energetiques-2050-': RTE_S}
OVR.update({
 ('le-pen', 'logement'): {'evidence': SRU + " " + RENO, 'evidence_level': 'mitigee'},
 ('lisnard', 'logement'): {'evidence': SRU, 'evidence_level': 'mitigee'},
 ('melenchon', 'logement'): {'evidence': RENO + " Cour des comptes : la crise exige d'accroître durablement l'offre.", 'evidence_level': 'mitigee'},
 ('attal', 'logement'): {'evidence': RENO, 'evidence_level': 'mitigee'},
 ('zemmour', 'logement'): {'evidence': RENO, 'evidence_level': 'mitigee'},
 ('lisnard', 'environnement'): {'evidence': EPR, 'evidence_level': 'mitigee', 'add': [EPR_S]},
 ('attal', 'environnement'): {'evidence': EPR + " HCC 2026 : émissions −2,1 % en 2025, un rythme qui doit au moins doubler ; leasing social et MaPrimeRénov' jugés sous-dimensionnés.", 'add': [EPR_S]},
 ('zemmour', 'environnement'): {'evidence': EPR + " " + RTE, 'evidence_level': 'mitigee', 'add': [MAINT_S, RTE_S]},
 # écart RTE : « de l'ordre de 10 milliards d'euros par an » (valeur de référence du résumé exécutif), 20 dans certaines variantes (registre S027)
 ('melenchon', 'environnement'): {'evidence': "RTE : scénarios sans nouveau nucléaire plus coûteux, de l'ordre de 10 Md€/an (jusqu'à 20 dans certaines variantes). HCC 2026 : baisse requise >4 %/an, contre −2,1 % en 2025."},
 # gain promis cité avec ses dates (site du candidat, 16/10/2026) ; lisnard.cards, site non officiel, retiré de ce thème (registre S069)
 ('lisnard', 'economie'): {'indicator': "250 à 400 €/mois net selon les interventions (250 € pour 2 500 € de revenu), estimation du camp", 'drop': ['lisnard.cards'],
     'add': [{'label': "Nouvelle Énergie, « Le programme de David Lisnard est-il chiffré ? »", 'year': 2026, 'url': 'https://www.unenouvelleenergie.fr/questions/le-programme-de-david-lisnard-est-il-chiffre/'}]},
 ('retailleau', 'securite'): {'evidence': PP + HEN, 'evidence_level': 'mitigee', 'add': [HEN_S]},
 ('zemmour', 'sante'): {'evidence': "Médecins salariés par l'État et obligation de garde : pas d'évaluation française identifiée.", 'evidence_level': 'pas_d_etude', 'drop': ['csem.org']},
 ('le-pen', 'rayonnement'): {'evidence': VED + " " + UEU, 'evidence_level': 'mitigee'},
 ('melenchon', 'rayonnement'): {'evidence': VED, 'evidence_level': 'mitigee'},
 ('zemmour', 'rayonnement'): {'evidence': "Banque de Finlande (2025) : multiplicateur des dépenses de défense d'environ 0,6 à 1,0. " + VED, 'evidence_level': 'mitigee'},
 ('philippe', 'logement'): {'evidence_level': 'non_demontree'},
 ('philippe', 'sante'): {'evidence_level': 'pas_d_etude'},
})
# école : même lecture d'une étude pour un même type de mesure (petites classes, salaires, examen de fin de cycle), études du quiz (registre S058)
DD = "Petites classes en CP-CE1 : gains nets en CP ; en 6e, aucun en français, petit gain en maths après la 1re génération (DEPP, 2026)."
DD_S = [{'label': 'DEPP, Synthèse n° 8, réduction de la taille de classe en éducation prioritaire', 'year': 2026, 'url': 'https://www.education.gouv.fr/sites/default/files/document/r-duction-de-la-taille-de-classe-en-ducation-prioritaire-que-nous-apprennent-les-donn-es-de-la-depp--478949.pdf'},
        {'label': 'DEPP, effets à long terme des classes réduites (cohortes 2023-2024), via professeurs-des-ecoles.com', 'year': 2026, 'url': 'https://www.professeurs-des-ecoles.com/2026/10/14/classes-reduites-en-rep-un-effet-positif-en-maths-encore-visible-en-6e-selon-la-depp/'}]
SAL = "Salaires : hausse générale non évaluée ; prime REP+ doublée, +3 points de premiers vœux (Insee, 2023)."
SAL_S = [{'label': 'Insee Analyses n° 87, prime REP+ et vœux de mutation des enseignants', 'year': 2023, 'url': 'https://www.insee.fr/fr/statistiques/7658358'}]
EXAM_S = [{'label': 'Jürges, Schneider, Büchel, examens centraux et acquis des élèves (CESifo WP 939)', 'year': 2005, 'url': 'https://www.ifo.de/DocDL/cesifo_wp939.pdf'},
          {'label': 'Cnesco – redoublement', 'year': 2014, 'url': 'https://www.cnesco.fr/wp-content/uploads/2014/08/280814CNESCO_redoublement.pdf'}]
EXAM = "Examen de fin de cycle : un tiers d'année gagné en maths (Allemagne, 2005), mais redoubler après un échec réduit les chances de diplôme (Cnesco, 2014)."
NOAEF = ['media.ac-normandie.fr']  # copies de presse qui ne répondent plus : remplacées par la note DEPP officielle
OVR.update({
 ('le-pen', 'ecole'): {'evidence': "Uniforme : climat amélioré selon 36% des directeurs, effet quasi nul sur les résultats (ministère, 2026). " + DD + " " + SAL, 'add': SAL_S + DD_S, 'drop': NOAEF},
 ('melenchon', 'ecole'): {'evidence': DD + " Petites écoles : regroupements suivis d'une baisse passagère des résultats (Danemark, 2018) ou d'un léger gain (Pays-Bas, 2016).",
     'add': [{'label': "Beuchert et al., regroupements d'écoles au Danemark (CESifo WP 6082, Economics of Education Review)", 'year': 2018, 'url': 'https://www.ifo.de/en/cesifo/publications/2016/working-paper/short-term-effects-school-consolidation-student-achievement'},
             {'label': "de Haan, Leuven, Oosterbeek, regroupements d'écoles aux Pays-Bas (JLEO)", 'year': 2016, 'url': 'https://dare.uva.nl/id/e4bce2db-c078-4bfc-b20d-0cf53a47b7ba'}] + DD_S, 'drop': NOAEF},
 ('glucksmann', 'ecole'): {'evidence': DD + " " + SAL + " Mixité à Paris : objectif atteint dans 2 secteurs sur 3, évitement du privé de 24 % à 16 % dans l'un (IPP, 2021) ; condition imposée au privé non évaluée.",
     'add': SAL_S + [{'label': 'IPP, évaluation des secteurs multi-collèges à Paris (via Banque des territoires)', 'year': 2021, 'url': 'https://www.banquedesterritoires.fr/bilan-mitige-pour-les-experimentations-en-faveur-de-la-mixite-sociale-dans-des-colleges-parisiens'}] + DD_S, 'drop': NOAEF},
 ('philippe', 'ecole'): {'evidence': DD + " " + SAL + " Amendes aux parents d'absentéistes : sans lien avec le niveau d'absences (pays de Galles, 2018) ; pas d'évaluation française.",
     'add': SAL_S + [{'label': 'Gouvernement gallois (ICF), évaluation des amendes pour absentéisme scolaire', 'year': 2018, 'url': 'https://www.gov.wales/sites/default/files/statistics-and-research/2019-06/180508-evaluation-fixed-penalty-notices-issued-regular-non-attendance-school-en.pdf'}] + DD_S, 'drop': NOAEF},
 ('retailleau', 'ecole'): {'evidence': "Examen de fin de cycle : un tiers d'année gagné en maths (Allemagne, 2005). Redoublement : effet proche de zéro à court terme, négatif à long terme, chances de diplôme réduites (Cnesco, 2014). Établissements publics autonomes : progrès de collèges en difficulté (Angleterre, 2019), aucun gain dans des écoles primaires (Angleterre, 2017).",
     'evidence_level': 'mitigee', 'add': EXAM_S[:1] + [{'label': 'Eyles, Machin, académies en Angleterre (JEEA)', 'year': 2019, 'url': 'https://researchonline.lse.ac.uk/id/eprint/88581/'},
             {'label': 'Eyles, Machin, McNally, écoles primaires autonomes en Angleterre (CEP DP 1455)', 'year': 2017, 'url': 'https://researchonline.lse.ac.uk/id/eprint/69027'}]},
 ('attal', 'ecole'): {'evidence': DD + " " + SAL + " " + EXAM, 'add': SAL_S + EXAM_S + DD_S, 'drop': NOAEF},
 ('lisnard', 'ecole'): {'evidence': EXAM + " " + SAL + " Assouplissement de la carte scolaire (2007) : effets globaux faibles, mais fuite accélérée des collèges défavorisés et ségrégation accrue (DEPP, 2013).", 'evidence_level': 'mitigee', 'add': EXAM_S + SAL_S},
 ('zemmour', 'ecole'): {'evidence': EXAM + " Groupes de niveau : pas d'amélioration des résultats, et les élèves faibles risquent de perdre l'effet des pairs selon l'OCDE (PISA 2022).", 'evidence_level': 'mitigee', 'add': EXAM_S},
})
# S117 (29/10) : une même proposition n'est affichée que dans un thème, le plus précis (énergie et nucléaire : « environnement »)
# --- review 23 : « casseur-payeur » et propositions oubliées (29/10/2026) ; registre S097 à S119
# Au plus 5 propositions par thème. Règle stable du 2/01/2027 (S106) : une précise de 2026 reste, même si une annonce est plus récente.
# Seules des précises de 2026 complètent un thème et remplacent les non reconfirmées (intentions d’abord), puis les intentions de 2026.
# Date de l’annonce, puis ordre du document pour départager les entrantes ; pas de doublon, même dans un autre thème, ni de simple détail.
# Une version précise remplace sa version antérieure. Le statut affiché ne change que sur source de 2026. Hors affichage : registre S106.
# Les listes ci-dessous remplacent celles de data/life-*.json pour ces thèmes (même forme que norm_prop : text, verifiable, old).
# texte raccourci le 29/10 pour tous, même contenu (décision du porteur ; avant : « l'auteur et les parents d'un mineur doivent déjà réparer ;
# recours de l'État (2019) jamais utilisé ; dégâts à sa charge : 4,1 M€ par an en moyenne ; effet dissuasif non évalué »)
CASSE = ("Casseur-payeur : réparation déjà due (auteur, parents d'un mineur) ; l'État en paie 4,1 M€/an, recours (2019) inutilisé ; "
         "dissuasion non évaluée.")
CASSE_S = [{'label': "Sénat, projet de loi n° 952 sur la réparation des dommages (exposé des motifs, étude d'impact)", 'year': 2026, 'url': 'https://www.senat.fr/leg/pjl25-952.pdf'},
           {'label': 'LCP, projet de loi adopté au Sénat le 28/10', 'year': 2026, 'url': 'https://lcp.fr/actualites/projet-de-loi-casseurs-payeurs-le-texte-transmis-a-l-assemblee-apres-son-adoption-au'}]
PLACES = "Nouvelles places de prison vite comblées (Sénat, 2023)."
EXPUL = "Expulsions après arrestation (États-Unis) : pas d'effet observable sur la criminalité (Miles & Cox, 2014)."
RESEAUX = "En Inde, les coupures de réseaux vont de pair avec davantage d'actions violentes (Rydzak, 2019). Conseil d'État 2025 : le blocage de TikTok en Nouvelle-Calédonie jugé illégal."
IA = "DG Trésor (2024) : aucun effet macroéconomique significatif de l'IA mesuré à ce stade."
IA_S = {'label': "DG Trésor, enjeux de l'IA", 'year': 2024, 'url': 'https://www.tresor.economie.gouv.fr/Articles/65035441-140e-4e2f-b1a0-2c5abceb6cc7/files/337f850a-3329-4803-b509-e5276c04ab30'}
# RTE_S : source officielle (résumé exécutif), définie plus haut avec les originaux des reprises d'agence (registre S027)
def _p(t, v=True, old=False): return {'text': t, 'verifiable': v, 'old': old}
def _s(label, url): return {'label': label, 'year': 2026, 'url': url}
def _upd(cid, th, props, add=(), drop=(), **kw):
    o = OVR.setdefault((cid, th), {}); o['proposals'] = props; o.update(kw)
    if add: o['add'] = o.get('add', []) + [s for s in add if s['url'] not in {x['url'] for x in o.get('add', [])}]
    if drop: o['drop'] = o.get('drop', []) + list(drop)
# sécurité : casseur-payeur (même texte « évidence » pour tous, CASSE), propositions ajoutées ; lectures communes PP, PLACES, HEN
OVR[('le-pen', 'securite')] = {'evidence': PP + " " + PLACES + " " + CASSE, 'evidence_level': 'mitigee', 'add': [IPP_PP] + CASSE_S + [
    _s('franceinfo, Le Pen et les casseurs (21/10)', 'https://www.franceinfo.fr/politique/marine-le-pen/nous-sommes-confrontes-a-un-etat-qui-s-effondre-estime-marine-le-pen_8246899.html'),
    _s('Capital, Le Pen et les casseurs (21/10)', 'https://www.capital.fr/economie-politique/marine-le-pen-veut-faire-payer-a-vie-les-casseurs-et-solidairement-ceux-qui-ne-partent-pas-apres-les-sommations-1531173'),
    _s('Contre-budget 2027 du groupe RN', 'https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf')],
  'indicator': '30 000 places de prison de plus (contre-budget 2027)',
  'proposals': [_p('Faire payer les dégâts aux casseurs : responsabilité solidaire, prélèvement sur allocations ou salaire, parents pour les mineurs'),
                _p('Construire 30 000 places de prison'), _p('Rétablir les peines planchers, supprimer les remises de peine', True, True),
                _p("Présomption de légitime défense pour les forces de l'ordre", True, True)]}
OVR[('philippe', 'securite')] = {'evidence': PP + HEN + " " + CASSE, 'evidence_level': 'mitigee', 'add': [IPP_PP] + CASSE_S + [
    _s('Capital, plan contre les casseurs (29/10)', 'https://www.capital.fr/economie-politique/prison-des-la-premiere-casse-et-salaire-ponctionne-le-plan-dedouard-philippe-contre-les-casseurs-1531388'),
    _s("L'Express via Orange, entretien au Point (27/10)", 'https://actu.orange.fr/politique/presidentielle-2027-edouard-philippe-veut-diviser-l-immigration-legale-par-deux-face-a-l-echec-de-l-integration-l-express-via-6medias-CNT000002tpDKM.html')],
  'proposals': [_p('Courtes peines de prison dès la première infraction'), _p("Peines planchers pour violences contre dépositaires de l'autorité publique et professeurs"),
                _p('Faire payer les dégâts aux casseurs : prélèvement sur leurs salaires ou prestations sociales'), _p("Supprimer le juge d'application des peines")]}
OVR[('retailleau', 'securite')] = {'evidence': PP + HEN + " " + CASSE, 'evidence_level': 'mitigee', 'add': [HEN_S] + CASSE_S + [
    _s('Capital, Retailleau et les casseurs (RCF, 27/10)', 'https://www.capital.fr/economie-politique/les-aides-ce-nest-pas-un-du-bruno-retailleau-veut-saisir-le-rsa-les-apl-et-les-allocations-des-casseurs-1531316'),
    _s('franceinfo, déchéance de nationalité (19/10)', 'https://www.franceinfo.fr/societe/mobilisation-du-17-octobre/violences-du-17-octobre-bruno-retailleau-denonce-une-convergence-entre-l-extreme-gauche-et-des-racailles-issues-de-l-immigration_8245450.html')],
  'proposals': [_p('Faire payer les dégâts aux casseurs : présomption de responsabilité dans un attroupement violent, aides sociales remises en cause'),
                _p('Majorité pénale abaissée à 15 ans, courtes peines de 15 jours en centres dédiés'),
                _p("Déchéance de nationalité des binationaux auteurs de pillages ou de violences contre les forces de l'ordre"),
                _p('Peines minimales obligatoires pour agressions de policiers, gendarmes et pompiers'), _p("Suppression du juge d'application des peines")]}
OVR[('zemmour', 'securite')] = {'evidence': EXPUL + " " + PP + " " + CASSE, 'evidence_level': 'non_demontree', 'add': [IPP_PP] + CASSE_S + [
    _s('Europe 1, Zemmour et les casseurs (7/10)', 'https://www.europe1.fr/politique/blocus-des-lycees-eric-zemmour-veut-faire-payer-les-casseurs-et-leurs-parents-jusqua-la-nuit-des-temps-1129292'),
    _s('Entrevue, déclarations sur CNews (18/10)', 'https://entrevue.fr/medias/une-horde-de-barbares-maghrebins-et-africains-eric-zemmour-provoque/'),
    _s('Entrevue, émission du 25/10', 'https://entrevue.fr/politique/on-va-vers-une-guerre-civile-eric-zemmour-alerte-sur-le-chaos-en-france/')],
  'proposals': [_p("Rétablir les peines planchers, supprimer le juge de l'application des peines"), _p('Construire très vite 100 000 places de prison'),
                _p('Faire payer les dégâts aux casseurs et à leurs parents, y compris sur leurs allocations ; rétablir la loi anticasseurs de 1970'),
                _p('Déchéance de nationalité puis départ des binationaux auteurs des violences'),
                _p('Expulser les détenus étrangers, estimés à 25 % de la population carcérale')]}
OVR[('attal', 'securite')] = {'evidence': RESEAUX + " " + CASSE, 'evidence_level': 'non_demontree',
  'drop': ['plus-grande-reforme-institutionnelle'], 'add': CASSE_S + [
    _s("attalpresident.fr, rétablir l'ordre (BFM TV, 19/10)", 'https://attalpresident.fr/actualites/gabriel-attal-retablir-ordre-mettre-fin-impunite'),
    _s('attalpresident.fr, entretien sur RTL (19/10)', 'https://attalpresident.fr/actualites/gabriel-attal-rtl-retablir-ordre-jeunesse-avenir-france'),
    _s('attalpresident.fr, France 2 (23/10)', 'https://attalpresident.fr/actualites/gabriel-attal-retablir-ordre-pacte-avenir-jeunesse'),
    _s('RFI, porte-parole de campagne (22/10)', 'https://www.rfi.fr/fr/podcasts/invit%C3%A9-politique/20261022-manifestations-il-faut-faire-payer-ceux-qui-cassent-soutient-c%C3%A9line-g%C3%A9raud-porte-parole-de-gabriel-attal')],
  'proposals': [_p('Faire payer les dégâts aux casseurs (« Tu casses, tu répares ») : responsabilité automatique des deux parents d\'un mineur'),
                _p("Comparution immédiate dès 16 ans et fin de l'excuse de minorité automatique pour les mineurs récidivistes"),
                _p('Reconnaissance faciale et IA pour identifier les casseurs ; militaires et réservistes pour la garde statique des bâtiments publics'),
                _p('Bloquer temporairement et de façon ciblée certains réseaux sociaux pendant les émeutes', False),
                _p("Supprimer le juge d'application des peines", True, True)]}
OVR[('lisnard', 'securite')] = {'evidence': PLACES + " " + CASSE, 'evidence_level': 'non_demontree', 'add': CASSE_S + [
    _s('Europe 1, Objectif Élysée 2027 (27/10)', 'https://www.europe1.fr/politique/en-direct-emeutes-parcoursup-primaire-a-droite-ce-quil-faut-retenir-de-linterview-de-david-lisnard-dans-objectif-elysee-2027-1186743'),
    _s('Nouvelle Énergie, programme « Sécurité »', 'https://www.unenouvelleenergie.fr/notre-programme/securite/'),
    _s('Nouvelle Énergie, entretien au Point (23/10)', 'https://www.unenouvelleenergie.fr/quand-macron-a-parle-pas-un-casseur-na-tremble/')],
  'proposals': [_p('Majorité pénale à 16 ans, excuse de minorité réduite (de 50 % à 20 % de la peine), établissements disciplinaires fermés'),
                _p("Faire payer les dégâts aux casseurs : déduits de leurs aides sociales s'ils ne sont pas solvables"),
                _p('Fichier des casseurs avec obligation de pointer pendant les manifestations ; cagoule interdite, circonstance aggravante'),
                _p('Construire 20 000 places de prison'), _p('Perpétuité réelle et fin du non-cumul des peines pour crimes graves')]}
# libertés
_upd('le-pen', 'libertes', [_p('Élire les députés à la proportionnelle avec prime majoritaire'), _p('Inscrire la « communauté nationale » dans la Constitution'),
                            _p("Instaurer le référendum d'initiative citoyenne", True, True)],
     add=[_s("Europe 1, discours d'Orléans (25/10)", 'https://www.europe1.fr/politique/congres-du-rn-a-orleans-ce-quil-faut-retenir-du-premier-discours-de-campagne-de-marine-le-pen-1181118')])
_upd('melenchon', 'libertes', [_p('Convoquer une Constituante pour une 6e République'), _p('Droit de vote à 16 ans'), _p("Proportionnelle à l'Assemblée et RIC", True, True),
                               _p('Abolir le 49.3', True, True)],
     add=[_s("L'Express via Orange, meeting de Clermont-Ferrand (11/10)", 'https://actu.orange.fr/politique/presidentielle-2027-suppression-de-parcoursup-droit-de-vote-a-16-ans-jean-luc-melenchon-multiplie-les-propositions-pour-les-jeunes-magic-CNT000002sCYOg.html')])
_upd('retailleau', 'libertes', [_p('Référendum législatif étendu à tout le champ de la loi (article 11)'), _p('Seuil du RIP abaissé à environ 2,5 millions de signatures'),
                                _p('Surmonter une censure du Conseil constitutionnel par référendum ou Congrès'),
                                _p('Inscrire le droit à la sécurité dans la Constitution, à égalité avec les libertés fondamentales'),
                                _p('Cour disciplinaire de la magistrature à la place du CSM, avec des citoyens tirés au sort')],
     add=[_s('avecretailleau.fr, droit à la sécurité dans la Constitution', 'https://www.avecretailleau.fr/projet/mesure/inscrire-le-droit-a-la-securite-dans-la-constitution'),
          _s('Les Républicains, cour disciplinaire de la magistrature (6/06)', 'https://republicains.fr/actualites/2026/06/06/il-faut-creer-une-cour-disciplinaire-de-la-magistrature/')])
_upd('lisnard', 'libertes', [_p('Rétablir le septennat'), _p("Article 11 sans limite thématique et référendum d'initiative populaire à seuil atteignable"),
                             _p("Interdire les Frères musulmans et le voile à l'université"), _p('Contrôle du Conseil constitutionnel limité à la lettre de la Constitution', False)],
     add=[_s('Nouvelle Énergie, programme « Sécurité »', 'https://www.unenouvelleenergie.fr/notre-programme/securite/')])
# école
_upd('melenchon', 'ecole', [_p('Supprimer Parcoursup et MonMaster'), _p('Transport scolaire limité à 15 minutes, écoles à classe unique maintenues'),
                            _p("Scolarité obligatoire jusqu'à 18 ans", True, True), _p('Réduire les effectifs par classe, priorité maternelle et REP', False, True)],
     add=[_s('LFI, note sur les comptes publics (14/10)', 'https://melenchon2027.fr/wp-content/uploads/2026/10/Comment-nous-allons-remettre-de-l-ordre-dans-les-comptes-publics.pdf'),
          _s("L'Express via Orange, meeting de Clermont-Ferrand (11/10)", 'https://actu.orange.fr/politique/presidentielle-2027-suppression-de-parcoursup-droit-de-vote-a-16-ans-jean-luc-melenchon-multiplie-les-propositions-pour-les-jeunes-magic-CNT000002sCYOg.html')])
_upd('glucksmann', 'ecole', [_p('Loi de programmation éducation sur cinq ans : bâti, salaires, effectifs'), _p('Conditionner les aides au privé (10 Md€/an) à la mixité sociale'), _p('Abroger Parcoursup'),
                             _p("Baisser le nombre d'élèves par classe en primaire", False)],
     add=[_s('franceinfo, propositions à Matignon (22/10)', 'https://www.franceinfo.fr/societe/mobilisation-du-17-octobre/reunion-des-partis-a-matignon-sebastien-lecornu-a-fait-perdre-du-temps-au-pays-denonce-manuel-bompard_8249335.html')])
_upd('retailleau', 'ecole', [_p("Sélection à l'entrée de l'université et nouvelle plateforme d'admission au mérite à la place de Parcoursup"),
                             _p("Rétablir un examen d'entrée en sixième"), _p('Fin du passage automatique de classe, décidé par le conseil de classe'),
                             _p('Créer 1 000 établissements publics « libres » autonomes'),
                             _p("Au moins un internat disciplinaire par académie, affectation décidée par le rectorat après des exclusions répétées")],
     add=[_s("Public Sénat, sélection à l'université (14/10)", 'https://www.publicsenat.fr/actualites/politique/crise-lyceenne-bruno-retailleau-veut-une-selection-a-luniversite'),
          _s('avecretailleau.fr, internats disciplinaires', 'https://www.avecretailleau.fr/projet/mesure/retablir-l-evaluation-qui-dit-la-verite-et-la-selection-au')])
_upd('lisnard', 'ecole', [_p("Chèque-éducation progressif (même financement public, école publique ou privée) ; nouveaux enseignants recrutés comme contractuels"),
                          _p("Certificat de fin de primaire conditionnant l'entrée au collège"), _p('Hausse de 20 % des salaires enseignants en cinq ans, contre réorganisation'),
                          _p('Supprimer la carte scolaire en ville')],
     add=[_s('Nouvelle Énergie, programme « Éducation »', 'https://www.unenouvelleenergie.fr/notre-programme/education/'),
          _s('Europe 1, Objectif Élysée 2027 (27/10)', 'https://www.europe1.fr/politique/en-direct-emeutes-parcoursup-primaire-a-droite-ce-quil-faut-retenir-de-linterview-de-david-lisnard-dans-objectif-elysee-2027-1186743')])
_upd('zemmour', 'ecole', [_p("Retour à la dictée, au calcul mental et à la récitation ; autonomie des chefs d'établissement ; concurrence entre public et privé", False),
                          _p("Certificat d'études en fin de primaire", True, True), _p('Classes de niveau au collège', True, True),
                          _p("Interdire toute propagande idéologique à l'école", False, True)],
     add=[_s('Entrevue, émission du 25/10', 'https://entrevue.fr/politique/on-va-vers-une-guerre-civile-eric-zemmour-alerte-sur-le-chaos-en-france/')])
# environnement
_upd('philippe', 'environnement', [_p("Fonds unique d'adaptation au climat de 2 Md€ par an"), _p('Produire un « Canadair français » durant le quinquennat'),
                                   _p("Instaurer une journée nationale d'alerte"), _p("Mêmes aides pour une voiture électrique d'occasion que pour une neuve")],
     add=[_s('Site Édouard Philippe, « Pour une France plus conquérante »', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-conquerante')])
_upd('zemmour', 'environnement', [_p("Six EPR d'ici 2035 et quatorze d'ici 2045"), _p('Abroger le marché carbone européen sur les carburants et le chauffage (SEQE 2) avant 2028'),
                                  _p("Fin des financements français et européens à l'éolien", True, True), _p("Abroger l'interdiction des voitures thermiques neuves en 2035", True, True)],
     add=[_s('Reconquête, pétition sur les carburants', 'https://www.stop-hausse-carburant.fr/')])
# économie
OVR[('le-pen', 'economie')] = {'evidence': "IPP (2025) : la baisse CVAE/CFE de 2021 n'a eu aucun effet mesurable sur l'investissement et un impact limité sur la masse salariale. " + RTE,
  'evidence_level': 'mitigee', 'add': [RTE_S, _s('Contre-budget 2027 du groupe RN', 'https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf'), _s("LCP, règle d'or (tribune du 1/10)", 'https://lcp.fr/actualites/budget-comment-fonctionnerait-la-regle-d-or-que-marine-le-pen-veut-faire-adopter-par')],
  'proposals': [_p('Supprimer les subventions aux renouvelables : 5 Md€ dès la 1re année'), _p('Supprimer plus de 120 taxes'),
                _p("Règle d'or budgétaire par référendum : déficit de 4,9 % du PIB en 2027 à 2,4 % en 2033"), _p('Supprimer la CFE, la CVAE et la C3S')]}
_upd('philippe', 'economie', [_p('Heures au-delà de 35 h défiscalisées, zéro cotisation patronale au-delà de 37 h'), _p('Indemnisation chômage ramenée de 18 à 12 mois avant 50 ans'),
                              _p("Règle d'or budgétaire par référendum : déficit à 2 % du PIB en fin de quinquennat"), _p("Supprimer 50 Md€ d'impôts de production contre 50 Md€ d'aides aux entreprises en moins")],
     add=[_s('Site Édouard Philippe, « Pour une France plus prospère »', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-prospere'),
          _s('Public Sénat, « deal » de 50 Md€', 'https://www.publicsenat.fr/actualites/economie/entreprises-un-deal-a-250-milliards-deuros-sur-un-quinquennat-que-represente-la-proposition-dedouard-philippe')])
_upd('glucksmann', 'economie', [_p('Taxer le 1 % des plus gros héritages pour hausser les salaires nets'), _p("État d'urgence industriel pour les secteurs menacés par la Chine", False),
                                _p('« Buy European Act » : préférence européenne dans les marchés publics', False, True)],
     add=[_s('LCP, premier meeting (13/06)', 'https://lcp.fr/actualites/gagner-en-2027-raphael-glucksmann-lance-sa-campagne-et-veut-ramener-la-gauche-au-pouvoir')])
OVR[('attal', 'economie')] = {'evidence': IA, 'evidence_level': 'mitigee', 'add': [
    _s('attalpresident.fr, programme « Travail & salaires »', 'https://attalpresident.fr/programme/travail-salaires'),
    _s('AFP via Orange, conférence économique (28/10)', 'https://actu.orange.fr/politique/attal-veut-une-economie-quot-liberale-quot-mais-quot-planifiee-quot-pour-financer-un-quot-capitalisme-de-l-innovation-quot-CNT000002tqRW2.html'),
    _s('attalpresident.fr, lettre aux Français (15/10)', 'https://attalpresident.fr/actualites/gabriel-attal-lettre-aux-francais-plan-finances-publiques')],
  'proposals': [_p('Remplacer le Code du travail par une « Constitution du travail » de quelques principes, le reste négocié par branche et par entreprise'),
                _p("Loi de stabilité fiscale et normative de cinq ans votée dès l'été 2027 ; un quart de la charge administrative des entreprises supprimé"),
                _p("Former 20 millions de Français à l'IA d'ici 2030"),
                _p("Plan de 200 Md€ pour la puissance de calcul et l'IA")]}
_upd('retailleau', 'economie', [_p('Supprimer les impôts de production, dans 30 Md€ de baisses pour les entreprises'),
                                _p("Code du travail refondé sur 50 principes, le reste supplétif et renvoyé aux accords d'entreprise ou de branche"),
                                _p('Exonérer de cotisations sociales les heures supplémentaires', False)],
     add=[_s('avecretailleau.fr, code du travail sur 50 principes', 'https://www.avecretailleau.fr/projet/mesure/refonder-le-code-du-travail-sur-50-principes-rendre-le')])
_upd('lisnard', 'economie', [_p('Baisser de 40 Md€ les impôts de production, en commençant par la C3S'), _p('TVA unique à 25 % en douze ans pour baisser les charges'),
                             _p('Contrat de travail unique pour les nouveaux emplois, fusionnant CDI et CDD, indemnités de licenciement progressives'),
                             _p("Interdire de modifier un impôt à la hausse plus d'une fois par législature")],
     add=[_s('Nouvelle Énergie, programme « Réussir une nouvelle ambition française »', 'https://www.unenouvelleenergie.fr/notre-programme/reussir-une-nouvelle-ambition-francaise/'),
          _s('Nouvelle Énergie, « Changer de logiciel fiscal » (16/04)', 'https://www.unenouvelleenergie.fr/changer-de-logiciel-fiscal/')])
_upd('zemmour', 'economie', [_p("Former à l'IA dès l'école ; faire de la France la troisième puissance mondiale de l'IA", False),
                             _p('Baisser de 30 Md€ supplémentaires les impôts de production', True, True), _p("Prime « zéro charge » jusqu'à trois mois de salaire", True, True),
                             _p("Orienter 20 % du Livret A vers l'investissement stratégique", True, True)],
     evidence="IPP (2025) : la baisse des impôts de production de 2021 n'a eu aucun effet mesurable sur l'investissement et un impact limité sur la masse salariale. " + IA,
     add=[IA_S, _s('CNews, discours de rentrée (13/09)', 'https://www.cnews.fr/france/2026-09-13/presidentielle-2027-remigration-intelligence-artificielle-ce-quil-faut-retenir-du')])
# rayonnement
_upd('attal', 'rayonnement', [_p('Part européenne du calcul mondial : de 3 % à 20 %'),
                              _p("Taxes ciblées sur l'acier, les voitures électriques et les panneaux solaires chinois vendus à perte ; contrôle strict des investissements chinois dans les ports, télécoms et centres de données")],
     add=[_s('attalpresident.fr, programme « Frontières »', 'https://attalpresident.fr/programme/frontieres')])
_upd('retailleau', 'rayonnement', [_p('Schengen réservé aux Européens : visas limités au pays qui les délivre, comme règle de droit commun'),
                                   _p("Réduire la contribution française au budget de l'UE par la négociation", False), _p('Intégrer les dépenses de défense dans le calcul de cette contribution', False)],
     add=[_s('Les Républicains, entretien au JDD (2/08)', 'https://republicains.fr/actualites/2026/08/02/lespace-schengen-doit-etre-reserve-aux-europeens/')])

# --- review 24 : études des propositions ajoutées le 29/10 (29/10/2026) ; registre S107 (2), S108, S109, S126 à S132
# Une lecture par type de proposition, le même texte chez tous les candidats qui proposent ce type de mesure (règle n°1), dans l'ordre des
# propositions affichées ; chaque lecture aussi courte que possible (lecture « casseur-payeur » raccourcie pour tous : CASSE plus haut), mais
# aucune lecture n'est retirée pour tenir une longueur : le texte grandit avec le nombre de types de propositions affichées (bloc replié, S142).
# La faisabilité juridique (décision n° 2025-886 DC sur la justice des mineurs) n'entre pas dans ces textes, qui portent sur l'efficacité : S126.
def _ev(cid, th, ev, add=(), drop=(), level=None):
    o = OVR.setdefault((cid, th), {}); o['evidence'] = ev
    if level: o['evidence_level'] = level
    if drop:
        o['drop'] = o.get('drop', []) + list(drop)
        o['add'] = [s for s in o.get('add', []) if not any(d in s['url'] for d in drop)]
    if add: o['add'] = o.get('add', []) + [s for s in add if s['url'] not in {x['url'] for x in o.get('add', [])}]
def _src(label, year, url): return {'label': label, 'year': year, 'url': url}
# sécurité
MIN = "Mineurs jugés comme des adultes : récidive +34 % (États-Unis, 2007)."
MIN_S = _src("CDC, Task Force on Community Preventive Services : transfert des mineurs vers la justice des adultes (MMWR 56, RR-9)", 2007, 'https://www.cdc.gov/mmwr/preview/mmwrhtml/rr5609a1.htm')
CEF = "Centres éducatifs fermés : au moins 41 % des jeunes de nouveau poursuivis dans l'année (DPJJ, 2024) ; efficacité non évaluée (Cour des comptes, 2023)."
CEF_S = _src("Assemblée nationale, rapport d'information n° 1566 sur les centres éducatifs fermés (Cour des comptes 2023, étude DPJJ 2024)", 2025, 'https://www.assemblee-nationale.fr/dyn/17/rapports/cion_fin/l17b1566_rapport-information.pdf')
DECH = "Déchéance de nationalité : effet non évalué."
DECH_S = _src("Ministère de l'Intérieur, réponse à la question écrite n° 19446 sur la déchéance de nationalité (JO du 19/04/2022)", 2022, 'https://questions.assemblee-nationale.fr/dyn/15/questions/QANR5L15QE19446.pdf')
FICH = "Cagoule en manifestation : délit depuis 2019 ; pointage non évalué."
FICH_S = _src("Conseil constitutionnel, décision n° 2019-780 DC, loi « anticasseurs » (délit de dissimulation du visage)", 2019, 'https://www.conseil-constitutionnel.fr/decision/2019/2019780DC.htm')
RECO = "Reconnaissance faciale a posteriori : ≈ 616 000 recherches en 2021 (Sénat, 2022) ; effet non évalué."
RECO_S = _src("Sénat, rapport d'information n° 627 (2021-2022), la reconnaissance biométrique dans l'espace public", 2022, 'https://www.senat.fr/rap/r21-627/r21-6271.pdf')
# RESEAUX et EXPUL raccourcies, même contenu
RESEAUX = "Coupures de réseaux : plus d'actions violentes (Inde, 2019) ; blocage de TikTok en Nouvelle-Calédonie jugé illégal (Conseil d'État, 2025)."
EXPUL = "Expulsions après arrestation : pas de baisse observable de la criminalité (États-Unis, 2014)."
GILL = "Police de proximité : baisse limitée de la délinquance (Gill, 2014), sentiment d'insécurité réduit."
# justice des mineurs (MIN) : même lecture pour Attal, Lisnard et Retailleau ; HEN (courtes peines des adultes) reste chez Philippe et sort
# de la sécurité de Retailleau, dont la proposition porte sur les mineurs ; déchéance de nationalité (DECH) : Retailleau et Zemmour ;
# Miles et Cox vaut pour le « départ » et les expulsions de Zemmour, pas pour la déchéance elle-même
_ev('attal', 'securite', CASSE + " " + MIN + " " + RECO + " " + RESEAUX, add=[MIN_S, RECO_S])
_ev('lisnard', 'securite', MIN + " " + CEF + " " + CASSE + " " + FICH + " " + PLACES, add=[MIN_S, CEF_S, FICH_S])
_ev('retailleau', 'securite', CASSE + " " + MIN + " " + DECH + " " + PP, add=[MIN_S, DECH_S], drop=['chicagounbound.uchicago.edu/jle/vol59/iss3/6'])
_ev('zemmour', 'securite', PP + " " + PLACES + " " + CASSE + " " + DECH + " " + EXPUL, add=[DECH_S, _s('Les Incorrectibles, émission du 25/10', 'https://lesincorrectibles.substack.com/p/eric-zemmour-la-france-face-au-chaos-1'),
    {'label': 'Sénat – rapport plan 15 000 places', 'year': 2023, 'url': 'https://www.senat.fr/rap/r23-037/r23-037_mono.html'}])
_ev('melenchon', 'securite', GILL + " Régulation carcérale : pas d'évaluation française identifiée.")
_ev('glucksmann', 'securite', GILL + " Vidéosurveillance : utile dans 1,1 % des enquêtes (Gormand, gendarmerie).")
# école : Parcoursup (PARC) pour Mélenchon, Glucksmann et Retailleau (suppression comme sélection portent sur l'admission dans le supérieur) ;
# internats disciplinaires (INT, Retailleau) ; chèque-éducation (CHEQ, Lisnard ; pas pour la « concurrence public-privé » de Zemmour, sans mécanisme)
PARC = "Parcoursup : fin du tirage au sort, classements peu transparents, quotas de boursiers peu efficaces (Cour des comptes, 2020)."
PARC_S = _src("Cour des comptes, Un premier bilan de l'accès à l'enseignement supérieur dans le cadre de la loi ORE", 2020, 'https://www.ccomptes.fr/system/files/2020-03/20200227-rapport-premier-bilan-loi-ORE-3.pdf')
INT = "Établissements pour élèves exclus (2010) : résultats souvent décevants, abandonnés (inspection, 2012)."
INT_S = _src("Ministère de l'Éducation nationale, réponse à la question écrite n° 85814 (rapport d'inspection de 2012 sur les établissements de réinsertion scolaire)", 2016, 'https://www.assemblee-nationale.fr/dyn/14/questions/QANR5L14QE85814.pdf')
CHEQ = "Chèque-éducation : niveau en hausse (Suède, 2015) ou en baisse (Louisiane, 2018), tri social accru (Chili, 2006) ; contractuels non évalués."
CHEQ_S = [_src("Böhlmark, Lindahl, écoles indépendantes et chèque scolaire en Suède (IZA DP 6683, Economica 2015)", 2015, 'https://econpapers.repec.org/RePEc:iza:izadps:dp6683'),
          _src("Abdulkadiroglu, Pathak, Walters, chèque scolaire en Louisiane (NBER w21839, AEJ Applied 2018)", 2018, 'https://www.nber.org/papers/w21839'),
          _src("Hsieh, Urquiola, chèque scolaire généralisé au Chili (NBER w10008, Journal of Public Economics 2006)", 2006, 'https://www.nber.org/papers/w10008')]
PETITES = "Petites écoles : regroupements suivis d'une baisse passagère des résultats (Danemark, 2018) ou d'un léger gain (Pays-Bas, 2016)."
# lectures propres à un candidat, raccourcies sans changer leur contenu
MIXITE = "Mixité au privé : non évaluée ; secteurs communs à Paris : évitement du privé de 24 % à 16 % dans l'un (IPP, 2021)."
CARTE = "Carte scolaire assouplie : effet global faible, fuite des collèges défavorisés (DEPP, 2013)."
EX1 = EXAM[:EXAM.index(', mais')] + "."  # première moitié de EXAM, à l'identique
RED = "Redoublement : effet quasi nul, puis négatif à long terme (Cnesco, 2014)."
AUTO = "Autonomie : progrès de collèges en difficulté (Angleterre, 2019), aucun en primaire (2017)."
# Mélenchon : la note du 14/10 reprend la baisse des effectifs (19 élèves par classe en un mandat, « le secondaire public est prioritaire ») ;
# précise et de 2026, elle passe devant le transport scolaire (9/10) ; même date que Parcoursup (même note), qui garde sa place (registre S107)
OVR[('melenchon', 'ecole')]['proposals'] = [_p('Supprimer Parcoursup et MonMaster'),
    _p('Se rapprocher en un mandat de 19 élèves par classe (moyenne européenne), priorité au secondaire public'),
    _p('Transport scolaire limité à 15 minutes, écoles à classe unique maintenues'), _p("Scolarité obligatoire jusqu'à 18 ans", True, True)]
_ev('melenchon', 'ecole', PARC + " " + DD + " " + PETITES, add=[PARC_S])
_ev('glucksmann', 'ecole', DD + " " + SAL + " " + MIXITE + " " + PARC, add=[PARC_S])
_ev('retailleau', 'ecole', PARC + " " + EX1 + " " + RED + " " + AUTO + " " + INT, add=[PARC_S, INT_S])
_ev('lisnard', 'ecole', CHEQ + " " + EXAM + " " + SAL + " " + CARTE, add=CHEQ_S)
# économie : règle d'or (OR, Le Pen et Philippe ; mêmes études que le quiz attal.regle_or), code du travail réduit à des principes (CODE,
# Attal et Retailleau), stabilité fiscale (STAB, Attal et Lisnard), contrat unique (CU, Lisnard) ; impôts de production et heures sup :
# un seul texte pour tous les candidats qui les proposent (IPROD, TEPA)
OR = ("Règle d'or : effet modéré sur les déficits, plus faible avec les meilleures méthodes (30 études, ZEW, 2016) ; "
      "Allemagne, dette de 81 % à 58 % du PIB (2010-2019), 60 Md€ d'emprunts annulés (2023).")
OR_S = [_src("Heinemann, Moessinger, Yeter, règles budgétaires : méta-analyse de 30 études (ZEW DP 16-027)", 2016, 'https://www.zew.de/PU77836'),
        _src("Eurostat, dette publique en % du PIB (gov_10dd_edpt1), Allemagne", 2026, 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10dd_edpt1?geo=DE&unit=PC_GDP&sector=S13&na_item=GD&time=2010&time=2019&time=2024'),
        _src("Cour constitutionnelle fédérale allemande, communiqué n° 101/2023", 2023, 'https://www.bundesverfassungsgericht.de/SharedDocs/Pressemitteilungen/EN/2023/bvg23-101.html')]
IPROD = "Impôts de production : baisse de 2021 sans effet mesurable sur l'investissement (IPP, 2025)."
TEPA = "Heures sup défiscalisées (TEPA) : pas d'effet significatif sur les heures travaillées (IPP, 2012)."
CODE = "Code du travail réduit à des principes : non évalué ; ordonnances de 2017, effet sur l'emploi non mesuré (France Stratégie, 2021)."
CODE_S = [_src("France Stratégie, comité d'évaluation des ordonnances travail, rapport 2021 (présentation, via Le Monde du Droit)", 2021, 'https://www.lemondedudroit.fr/publications/248-etudes-et-documents/78930-comite-evaluation-des-ordonnances-travail-publie-aujourd-hui-son-rapport-d-evaluation-2021.html'),
          _src("France Stratégie, appel à projets de recherche pour évaluer l'effet des ordonnances travail sur l'emploi", 2022, 'https://www.strategie-plan.gouv.fr/files/2025-06/apr_-_ordonnances_travail-presentation_generale.pdf')]
STAB = "Incertitude politique : moins d'investissement et d'emploi (12 pays, 2016) ; règle de stabilité fiscale non évaluée."
STAB_S = _src("Baker, Bloom, Davis, Measuring Economic Policy Uncertainty (NBER w21633, QJE 2016)", 2016, 'https://www.nber.org/papers/w21633')
CU = "CDI à indemnités progressives (Italie, 2015) : 8 % des embauches en CDI dues au licenciement moins coûteux (2018) ; contrat unique non évalué."
CU_S = _src("Sestito, Viviano, coût du licenciement et embauches : la réforme italienne de 2015 (Economic Policy)", 2018, 'https://ideas.repec.org/a/oup/ecpoli/v33y2018i93p101-130..html')
_ev('le-pen', 'economie', RTE + " " + OR + " " + IPROD, add=OR_S)
_ev('philippe', 'economie', TEPA + " Chômage plus court de 12 %, mais emplois peu durables (Dares, 2025). " + OR + " " + IPROD, add=OR_S)
_ev('attal', 'economie', CODE + " " + STAB + " " + IA, add=CODE_S + [STAB_S], drop=['connaissancedesenergies.org/afp/programme-depr-'])  # EPR en « environnement » (S117)
_ev('retailleau', 'economie', IPROD + " " + CODE + " " + TEPA, add=CODE_S)
_ev('lisnard', 'economie', IPROD + " CEPII (2007) : TVA sociale, emplois modestes si ciblée sur les bas salaires, pouvoir d'achat réduit. " + CU + " " + STAB, add=[CU_S, STAB_S])
_ev('zemmour', 'economie', IA + " " + IPROD)
# rayonnement : droits de douane ciblés (mêmes études que le quiz glucksmann.industrie) ; Schengen ; contribution à l'UE (UEU, comme Le Pen) ;
# dépenses de défense (Banque de Finlande, même texte pour Lisnard et Zemmour)
DOUANE = "Droits de douane américains de 2018 : prix des lave-linge +12 %, emploi industriel −1,4 % avec les représailles (États-Unis, 2019)."
DOUANE_S = [_src("Université de Chicago, sur Flaaen, Hortaçsu et Tintelnot (étude publiée dans l'American Economic Review, 2020)", 2019, 'https://news.uchicago.edu/story/what-washing-machines-can-teach-us-about-cost-tariffs'),
            _src("Flaaen et Pierce, Réserve fédérale, FEDS n° 2019-086", 2019, 'https://www.federalreserve.gov/econres/feds/files/2019086pap.pdf')]
SCH = "Visa limité au pays qui le délivre : non évalué ; assouplir les visas accroît l'afflux de touristes de 5 à 25 % (France Stratégie, 2016)."
SCH_S = _src("France Stratégie, Note d'analyse n° 39, Les conséquences économiques d'un abandon des accords de Schengen", 2016, 'https://www.strategie-plan.gouv.fr/files/files/Publications/2016/NA%2039/note_danalyse_ndeg39.pdf')
FIN = "Banque de Finlande (2025) : multiplicateur des dépenses de défense d'environ 0,6 à 1,0 ; effets durables surtout si investissement et R&D."
_ev('attal', 'rayonnement', "Pas d'évaluation publique de cet objectif. " + IA + " " + DOUANE, add=DOUANE_S, level='mitigee')
_ev('retailleau', 'rayonnement', SCH + " " + UEU, add=[SCH_S])
_ev('lisnard', 'rayonnement', FIN)
_ev('zemmour', 'rayonnement', FIN + " " + VED)
# libertés : référendum (même texte pour Attal, Retailleau et Lisnard), seuil du RIP (Retailleau et Lisnard), discipline des magistrats
# (Retailleau et Philippe), droit à la sécurité (Retailleau), vote à 16 ans (Mélenchon), voile et dissolutions (Lisnard)
RIP = "RIP ADP (2019) : environ 1 million de soutiens pour 4,7 millions requis."
RIP_S = _src('Public Sénat – RIP ADP', 2019, 'https://www.publicsenat.fr/actualites/politique/referendum-sur-adp-le-cap-du-million-de-signatures-atteint-148123')
SUISSE = "Suisse : l'usage du référendum va de pair avec une satisfaction démocratique un peu plus forte, sans effet sur le bien-être (2012)."
SECU = "Sécurité : déjà « droit fondamental » dans la loi depuis 1995 (code de la sécurité intérieure) ; effet non évalué."
SECU_S = _src("Conseil constitutionnel, commentaire de la décision n° 2020-889 QPC (droit à la sécurité, loi du 21 janvier 1995)", 2021, 'https://www.conseil-constitutionnel.fr/sites/default/files/as/root/bank_mm/decisions/2020889qpc/2020889qpc_ccc.pdf')
CSM = "Discipline des magistrats : 254 plaintes de justiciables en 2025, une seule renvoyée devant le conseil de discipline (CSM, 2026)."
CSM_S = _src("Conseil supérieur de la magistrature, rapport d'activité 2025 (chiffres clés)", 2026, 'https://www.conseil-superieur-magistrature.fr/sites/default/files/pdf/CSM_RA_2025_Web_compress%C3%A9_0.pdf')
VOTE16 = "Vote à 16 ans : les 16-17 ans votent plus que les 18-20 ans en Autriche (Vienne 2010 : 64 % contre 56 %) et en Écosse (2014) ; effet durable peu mesuré."
VOTE16_S = [_src("Zeglovits, Aichholzer, vote à 16 ans en Autriche (Journal of Elections, Public Opinion and Parties)", 2014, 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4864896/'),
            _src("J. Curtice, What Scotland Thinks : participation des 16-17 ans au référendum de 2014 (sondage ICM pour la Commission électorale)", 2014, 'https://www.whatscotlandthinks.org/2014/12/many-16-17-year-olds-voted/')]
VOILE = ("Voile interdit à l'école : diplômes des filles de culture musulmane en hausse après 1994 (IZA, 2019) ; après 2004, effet nul ou négatif "
         "selon les études (APSR, 2020) ; aucune étude sur l'université ni sur les dissolutions.")
VOILE_S = [_src("Maurin, Navarrete, l'interdiction du voile à l'école (IZA DP 12645)", 2019, 'https://docs.iza.org/dp12645.pdf'),
           _src("Abdelgadir, Fouka, la loi de 2004 sur le voile et l'intégration (American Political Science Review)", 2020, 'https://ideas.repec.org/a/cup/apsrev/v114y2020i3p707-723_10.html')]
RIC = "RIC : peu d'études causales. En Suisse, initiatives rarement adoptées mais qui structurent le débat ; risque d'usage restrictif des libertés signalé (AMU, 2024)."
_ev('attal', 'libertes', SUISSE)
_ev('retailleau', 'libertes', RIP + " " + SUISSE + " " + SECU + " " + CSM, add=[SECU_S, CSM_S])
_ev('lisnard', 'libertes', RIP + " " + SUISSE + " " + VOILE, add=[RIP_S] + VOILE_S)
_ev('philippe', 'libertes', "Aucune évaluation empirique identifiée de l'effet des ordonnances ou du lien parquet-exécutif sur l'efficacité de l'action publique. " + CSM, add=[CSM_S])
_ev('melenchon', 'libertes', VOTE16 + " " + RIC, add=VOTE16_S)
# environnement : aides aux voitures électriques des ménages modestes (VE : Philippe, Attal, Glucksmann) ; SEQE 2 (Zemmour) ;
# lectures de la Cour des comptes (EPR) et de RTE : même texte pour tous les candidats qui proposent ce type de mesure
SEQE = "Marché carbone des carburants : +10 à 15 c€ par litre (Institut Montaigne, 2025) ; taxe carbone suédoise : émissions des transports −11 % (2019)."
SEQE_S = [_src("Institut Montaigne, Transition des mobilités : anatomie d'une impasse (note d'éclairage, octobre 2025)", 2025, 'https://institutmontaigne.org/ressources/pdfs/publications/note-transition-des-mobilites-anatomie-d-une-impasse.pdf'),
          _src("Andersson, Carbon Taxes and CO2 Emissions: Sweden as a Case Study (AEJ: Economic Policy)", 2019, 'https://www.aeaweb.org/articles?id=10.1257/pol.20170144')]
VE = ("Leasing social 2024 : 47 000 ménages aidés, sans bilan CO₂ publié. Aide aux ménages modestes pour un véhicule électrique neuf ou d'occasion : "
      "demande très sensible au prix (Californie, 2022).")
VE_S = [_src("Muehlegger, Rapson, aides aux véhicules électriques des ménages modestes en Californie (NBER w25359, Journal of Public Economics 2022)", 2022, 'https://www.nber.org/papers/w25359'),
        _src('Connaissance des énergies, bilan leasing', 2025, 'https://www.connaissancedesenergies.org/leasing-social-un-levier-perenne-pour-aider-les-menages-les-plus-modestes')]
_ev('zemmour', 'environnement', EPR + " " + SEQE + " " + RTE, add=SEQE_S)
_ev('philippe', 'environnement', "HCC 2026 : France « pas prête », plan d'adaptation sous-financé, risque de « maladaptation ». Aucune évaluation d'un fonds unique d'adaptation. " + VE,
    add=VE_S, level='mitigee')
_ev('attal', 'environnement', EPR + " HCC 2026 : émissions −2,1 % en 2025, un rythme qui doit au moins doubler ; leasing social et MaPrimeRénov' jugés sous-dimensionnés. " + VE, add=VE_S)
_ev('glucksmann', 'environnement', VE + " RTE : scénarios combinant nouveaux réacteurs et renouvelables les plus compétitifs.", add=VE_S[:1])
_ev('le-pen', 'environnement', RTE)
_ev('retailleau', 'environnement', EPR + " " + RTE)

# --- review 25 : veille d'actualité du 15 au 29/10 et registre du 29/10 (29/10/2026) ; registre S106, S107, S116, S130 et suivants
# Règles (décisions du porteur du 29/10) : seule une source qui parle pour le candidat compte (une seule reprise de presse sans citation :
# registre) ; une demande au Gouvernement en place d'utiliser un outil existant n'est pas une proposition de programme (Attal : garde statique
# des bâtiments publics retirée) ; au plus 5 propositions par thème, d'abord celles de 2026, puis les précises, puis les plus récentes,
# l'ordre affiché étant gardé à égalité ou à date inconnue (une proposition ajoutée prend sa place selon la règle, sans réordonner les autres) ;
# une proposition redite ou précisée remplace son texte. Même lecture pour un même type de proposition : voile (VOILE0), Parcoursup (PARC),
# groupes de niveau et fin du collège unique (GN, Attal, Retailleau, Lisnard, Zemmour), peines planchers (PP), règle d'or (OR),
# contribution à l'UE (UEU). Pas de lecture tant qu'aucune étude n'est vérifiée (exclusion d'élèves, régularisation, prix agricoles,
# garantie des loyers, prix de l'électricité, DPE, formation des médecins, évaluation des formations) : registre.
VOILE0 = VOILE[:VOILE.index(' ; aucune étude')]
assert VOILE0 + " ; aucune étude sur l'université ni sur les dissolutions." == VOILE
GN = "Groupes de niveau : pas d'amélioration des résultats, et les élèves faibles risquent de perdre l'effet des pairs selon l'OCDE (PISA 2022)."
GN_S = {'label': "L'Etudiant – groupes de niveau et recherche", 'year': 2024, 'url': 'https://www.letudiant.fr/educpros/enquetes/lefficacite-des-groupes-de-niveau-contestee-par-les-chercheurs.html'}
assert OVR[('zemmour', 'ecole')]['evidence'] == EXAM + " " + GN  # lecture déjà écrite chez Zemmour, reprise mot pour mot
EU1510 = 'https://www.europe1.fr/politique/en-direct-interdiction-du-voile-ia-exclusion-des-eleves-responsables-de-degradations-ce-quil-faut-retenir-de-linterview-de-marine-le-pen-dans-objectif-elysee-2027-1151948'
ATT_BB = 'https://attalpresident.fr/actualites/gabriel-attal-debat-avec-les-francais-a-blois-et-a-bourges'
# Le Pen : voile (15/10), exclusion des élèves qui dégradent et réforme de Parcoursup (15/10) ; indicateur de déficit précisé (S107, point 5)
_upd('le-pen', 'libertes', [_p('Élire les députés à la proportionnelle avec prime majoritaire'), _p('Inscrire la « communauté nationale » dans la Constitution'), _p("Interdire progressivement le voile, d'abord à l'université, dans les fédérations sportives et les bâtiments publics, par référendum"), _p("Instaurer le référendum d'initiative citoyenne", True, True)])
_ev('le-pen', 'libertes', VOILE0 + " ; aucune étude sur l'université, le sport ni les bâtiments publics. " + RIC, add=VOILE_S + [_s('Europe 1, Objectif Élysée 2027 (15/10)', EU1510)], level='mitigee')
_upd('le-pen', 'ecole', [_p('Exclure de leur lycée ou de leur université les élèves de plus de 16 ans qui dégradent ou menacent'), _p('Réformer Parcoursup : vœux à la fin du 2e trimestre, critères de chaque formation rendus publics'), _p('Uniforme obligatoire du primaire à la troisième', True, True), _p('Dédoublement étendu à tous les CP et grandes sections', True, True), _p('Salaires des enseignants +3 % par an', True, True)])
_ev('le-pen', 'ecole', PARC + " " + OVR[('le-pen', 'ecole')]['evidence'], add=[PARC_S, _s('Europe 1, Objectif Élysée 2027 (15/10)', EU1510),
    _s('CNews, Le Pen et la jeunesse (15/10)', 'https://www.cnews.fr/france/2026-10-15/parcoursup-aides-pour-les-transports-que-propose-concretement-marine-le-pen-en')])
o = OVR[('le-pen', 'economie')]; o['indicator'] = "Déficit public sous 3 % du PIB en 2030 (objectif ; plafond de sa règle d'or : 3,9 %)"
o['add'].append(_s('Europe 1, objectif de déficit (6/10)', 'https://www.europe1.fr/politique/budget-2027-marine-le-pen-promet-140-milliards-deuros-nets-deconomies-dici-2032-pour-eviter-a-la-france-le-defaut-de-paiement-1126400'))
# Mélenchon : contribution à l'UE comme levier (deux médias reconnus, sans citation : intention ; les 5 Md€ restent à confirmer, S001)
_upd('melenchon', 'rayonnement', [_p("Sortir de l'OTAN, en commençant par son commandement intégré"), _p("Créer un pôle public de l'armement, acheter du matériel français", False), _p("Aucune intervention militaire sans mandat de l'ONU", False), _p("Se servir de la contribution française au budget de l'UE comme levier de négociation", False)],
     add=[_s("LCP, contribution de la France à l'UE (24/10)", 'https://lcp.fr/actualites/taxer-les-multinationales-pour-financer-l-europe-le-debat-est-relance-444232'),
          _s("Toute l'Europe, futur budget de l'UE (16/10)", 'https://www.touteleurope.eu/fonctionnement-de-l-ue/chronique-radio-pourquoi-le-futur-budget-de-l-ue-suscite-t-il-autant-de-debats/')])
_ev('melenchon', 'rayonnement', VED + " " + UEU)
# Philippe : orientation et islamisme (site officiel) ; propositions de sécurité du 27/10 connues par une seule reprise sans citation : registre
_upd('philippe', 'ecole', [_p('+20 % de rémunération moyenne des enseignants sur le quinquennat'), _p('Réduire les effectifs des classes grâce à la baisse démographique', False), _p('Amende de responsabilisation scolaire des parents, prononcée par le maire'), _p("Refonder l'orientation en fin de collège et au lycée", False)],
     add=[_s('Site Édouard Philippe, « Pour une France plus attentive à ses enfants »', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-attentive-a-ses-enfants')])
_upd('philippe', 'libertes', [_p("Une vingtaine d'ordonnances, session extraordinaire en juillet 2027"), _p('Instructions individuelles du garde des Sceaux aux procureurs'), _p('Réviser la composition du CSM, « devoir de redevabilité » envers les victimes', False), _p("Combattre l'islamisme et les organisations affiliées aux Frères musulmans", False)])
# Glucksmann : Parcoursup précisé (26/10) ; régularisation des travailleurs sans papiers des secteurs en tension (intention, sans nombre : S113)
_upd('glucksmann', 'ecole', [_p('Loi de programmation éducation sur cinq ans : bâti, salaires, effectifs'), _p('Conditionner les aides au privé (10 Md€/an) à la mixité sociale'), _p("Supprimer Parcoursup et le remplacer après des états généraux de l'orientation"), _p("Baisser le nombre d'élèves par classe en primaire", False)],
     add=[_s('LCP, Parcoursup et les candidats (26/10)', 'https://lcp.fr/actualites/parcoursup-suppression-remplacement-reforme-ce-que-proposent-les-candidats-a-la')])
_upd('glucksmann', 'economie', [_p('Taxer le 1 % des plus gros héritages pour hausser les salaires nets'), _p("État d'urgence industriel pour les secteurs menacés par la Chine", False), _p("Régulariser les travailleurs sans papiers des secteurs qui manquent de main-d'œuvre", False), _p('« Buy European Act » : préférence européenne dans les marchés publics', False, True)],
     add=[_s('France Inter, Franc-jeu (30/08)', 'https://www.radiofrance.fr/franceinter/podcasts/franc-jeu/franc-jeu-du-dimanche-30-aout-2026-6196033')])
# Attal : groupes de niveau ajoutés à la ligne du « Choc des savoirs », évaluation des formations du supérieur, Parcoursup (intention, 10/10),
# formation des médecins, garantie des loyers, prix de l'électricité, prix agricoles ; garde statique retirée (demande au Gouvernement en place)
_upd('attal', 'ecole', [_p('Moins de 20 élèves par classe en primaire'), _p("Enseignants : +200 € net par mois, jusqu'à 500 € en milieu de carrière"), _p("Groupes de niveau et méthode de Singapour ; certificat d'études pour entrer au collège, brevet obligatoire pour entrer au lycée"), _p('Évaluer licences et masters tous les trois ans (décrochage, insertion) ; réorienter ou fermer les filières les moins performantes'), _p('Réformer Parcoursup (mentorat, tutorat, stages), sans retour au tirage au sort', False)])
_ev('attal', 'ecole', DD + " " + SAL + " " + GN + " " + EXAM + " " + PARC, add=[GN_S, PARC_S,
    _s('attalpresident.fr, face aux lycéens (6/10)', 'https://attalpresident.fr/actualites/gabriel-attal-face-aux-lyceens-il-faut-un-president-qui-comprenne-la-jeunesse'),
    _s('attalpresident.fr, mesures pour la jeunesse (10/10)', 'https://attalpresident.fr/actualites/gabriel-attal-presente-ses-mesures-pour-la-jeunesse-et-l-avenir-de-la-france'),
    _s('attalpresident.fr, France Info (15/10)', 'https://attalpresident.fr/actualites/gabriel-attal-france-info-ecouter-la-jeunesse')])
_upd('attal', 'sante', [_p("Porter à 20 000 le nombre de médecins formés « dans les années qui viennent », sans régulation de l'installation"), _p('Élargir les compétences des pharmaciens et autres soignants non médecins', False), _p("Assistant médical fondé sur l'IA accessible à tous les Français", False), _p('Plan massif pour la santé mentale et la psychiatrie', False)],
     add=[_s('attalpresident.fr, Blois et Bourges (5/10)', ATT_BB)])
_upd('attal', 'logement', [_p('Loi de programmation sur cinq ans pour la rénovation énergétique'), _p('Intégrer le logement intermédiaire dans les quotas SRU des communes'), _p('Garantie universelle des loyers et nouvelles résidences universitaires pour les étudiants et les jeunes actifs'), _p('Simplifier le ZAN pour faciliter la construction', False)],
     add=[_s('attalpresident.fr, Blois et Bourges (5/10)', ATT_BB)])
_upd('attal', 'environnement', [_p('Sécuriser 14 EPR et viser un réacteur par an'), _p("Tripler le rythme de baisse des émissions : 5 % par an d'ici 2030"), _p("Leasing social étendu aux voitures électriques d'occasion"), _p("Garantir la stabilité des prix de l'électricité pendant dix ans", False)],
     add=[_s('attalpresident.fr, chez Mistral AI (28/10)', 'https://attalpresident.fr/actualites/gabriel-attal-recu-chez-mistral-ai-arthur-mensch-intelligence-artificielle')])
_upd('attal', 'economie', [_p('Remplacer le Code du travail par une « Constitution du travail » de quelques principes, le reste négocié par branche et par entreprise'), _p("Loi de stabilité fiscale et normative de cinq ans votée dès l'été 2027 ; un quart de la charge administrative des entreprises supprimé"), _p("Former 20 millions de Français à l'IA d'ici 2030"), _p("Plan de 200 Md€ pour la puissance de calcul et l'IA"), _p('Prix agricoles : coûts de production établis et indexés par filière, vente en dessous interdite')],
     add=[_s('attalpresident.fr, Blois et Bourges (5/10)', ATT_BB)])
_upd('attal', 'securite', [_p("Faire payer les dégâts aux casseurs (« Tu casses, tu répares ») : responsabilité automatique des deux parents d'un mineur"), _p("Comparution immédiate dès 16 ans et fin de l'excuse de minorité automatique pour les mineurs récidivistes"), _p('Reconnaissance faciale et IA pour identifier les casseurs'), _p('Bloquer temporairement et de façon ciblée certains réseaux sociaux pendant les émeutes', False), _p("Supprimer le juge d'application des peines", True, True)])
# Retailleau : fin du collège unique (examen d'entrée et groupes de niveau, même mesure du programme), laïcité (programme constitutionnel
# présenté le 3/09 : la cour disciplinaire de la magistrature, 6/06, la moins récente, sort de l'affichage, S106), électricité, DPE,
# règle d'or de 2011 par référendum dans les cent jours (12/10) et négociations agricoles (11/09)
_upd('retailleau', 'ecole', [_p("Sélection à l'entrée de l'université et nouvelle plateforme d'admission au mérite à la place de Parcoursup"), _p("Fin du collège unique : examen d'entrée en sixième et groupes de niveau"), _p('Fin du passage automatique de classe, décidé par le conseil de classe'), _p('Créer 1 000 établissements publics « libres » autonomes'), _p('Au moins un internat disciplinaire par académie, affectation décidée par le rectorat après des exclusions répétées')])
_ev('retailleau', 'ecole', PARC + " " + EX1 + " " + GN + " " + RED + " " + AUTO + " " + INT, add=[GN_S,
    _s('Public Sénat, HEC Débats (27/10)', 'https://www.publicsenat.fr/actualites/politique/nous-allons-vivre-un-moment-historique-bruno-retailleau-appelle-la-jeunesse-a-prendre-part-a-la-pre')])
_upd('retailleau', 'libertes', [_p('Référendum législatif étendu à tout le champ de la loi (article 11)'), _p('Seuil du RIP abaissé à environ 2,5 millions de signatures'), _p('Surmonter une censure du Conseil constitutionnel par référendum ou Congrès'), _p('Inscrire le droit à la sécurité dans la Constitution, à égalité avec les libertés fondamentales'), _p('Laïcité définie dans la Constitution ; neutralité du service public étendue aux usagers par la loi')])
_ev('retailleau', 'libertes', RIP + " " + SUISSE + " " + SECU, drop=[CSM_S['url'], 'republicains.fr/actualites/2026/06/06/il-faut-creer-une-cour-disciplinaire'],
    add=[_s('avecretailleau.fr, laïcité dans la Constitution', 'https://www.avecretailleau.fr/projet/mesure/inscrire-la-laicite-et-nos-racines-dans-la-constitution')])
_upd('retailleau', 'environnement', [_p('Commander huit EPR2 supplémentaires dans les deux premières années'), _p('Fin des subventions aux nouvelles installations éoliennes et photovoltaïques'), _p("Mobiliser jusqu'à 4 GW de nouvelles capacités hydroélectriques"), _p("Prix de l'électricité indexé sur les coûts du nucléaire : contrat pour différence entre EDF et les fournisseurs (prix fixé par la CRE)")],
     add=[_s("avecretailleau.fr, prix de l'électricité", 'https://www.avecretailleau.fr/projet/mesure/stabiliser-le-prix-de-l-electricite')])
_upd('retailleau', 'logement', [_p('Un million de logements supplémentaires en cinq ans'), _p("Intérêts d'emprunt déductibles à 50, 75 ou 100 % selon le nombre d'enfants"), _p("Supprimer le ZAN et l'encadrement des loyers"), _p('Supprimer les interdictions de louer liées au DPE (classes G, F puis E), le DPE devenant informatif')],
     add=[_s('avecretailleau.fr, interdictions de louer liées au DPE', 'https://www.avecretailleau.fr/projet/mesure/lever-les-interdictions-de-louer-liees-au-dpe')])
_upd('retailleau', 'economie', [_p('Supprimer les impôts de production, dans 30 Md€ de baisses pour les entreprises'), _p("Code du travail refondé sur 50 principes, le reste supplétif et renvoyé aux accords d'entreprise ou de branche"), _p("Référendum dans les cent jours sur la règle d'or de 2011 : plafond de dépenses annuel inscrit dans la Constitution"), _p("Négociations agricoles : part des matières premières non négociable, date butoir au 31 décembre, enseignes responsables de leurs centrales d'achat"), _p('Exonérer de cotisations sociales les heures supplémentaires', False)])
_ev('retailleau', 'economie', IPROD + " " + CODE + " " + OR + " " + TEPA, add=OR_S + [
    _s('Fiches presse « Rétablir l\'ordre dans les comptes publics » (12/10), fiche 15', 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'),
    _s('avecretailleau.fr, négociations commerciales agricoles', 'https://www.avecretailleau.fr/projet/mesure/encadrer-les-negociations-et-controler-les-importations')])
# Lisnard : peines planchers (23/10 ; « Perpétuité réelle et fin du non-cumul des peines », la moins récente, sort de l'affichage, S106),
# préambule de la Constitution (citation directe, Europe 1, 27/10 : S107, point 3), collège unique (intention, même lecture GN), Mercosur
_upd('lisnard', 'securite', [_p('Majorité pénale à 16 ans, excuse de minorité réduite (de 50 % à 20 % de la peine), établissements disciplinaires fermés'), _p("Faire payer les dégâts aux casseurs : déduits de leurs aides sociales s'ils ne sont pas solvables"), _p('Fichier des casseurs avec obligation de pointer pendant les manifestations ; cagoule interdite, circonstance aggravante'), _p('Rétablir les peines planchers pour les récidivistes'), _p('Construire 20 000 places de prison')])
_ev('lisnard', 'securite', MIN + " " + CEF + " " + CASSE + " " + FICH + " " + PP + " " + PLACES, add=[IPP_PP,
    _s('Nouvelle Énergie, entretien au Figaro Magazine (23/10)', 'https://www.unenouvelleenergie.fr/stop-a-lincompetence-et-a-la-pretention-dune-technocratie-depassee')])
_upd('lisnard', 'libertes', [_p('Rétablir le septennat'), _p("Article 11 sans limite thématique et référendum d'initiative populaire à seuil atteignable"), _p("Interdire les Frères musulmans et le voile à l'université"), _p("Le préambule de la Constitution ne pourrait plus servir à censurer une loi ; s'il est invoqué, référendum")],
     add=[_s('Europe 1, loi « casseurs-payeurs » (27/10)', 'https://www.europe1.fr/politique/loi-casseurs-payeurs-la-societe-na-plus-a-subventionner-ceux-qui-la-detruisent-fustige-david-lisnard-1187322')])
_upd('lisnard', 'ecole', [_p('Chèque-éducation progressif (même financement public, école publique ou privée) ; nouveaux enseignants recrutés comme contractuels'), _p("Certificat de fin de primaire conditionnant l'entrée au collège"), _p('Hausse de 20 % des salaires enseignants en cinq ans, contre réorganisation'), _p('Supprimer la carte scolaire en ville'), _p("Revenir sur le collège unique et repenser l'orientation", False)])
_ev('lisnard', 'ecole', CHEQ + " " + EXAM + " " + SAL + " " + CARTE + " " + GN, add=[GN_S])
_upd('lisnard', 'rayonnement', [_p("Réviser l'article 55 de la Constitution sur la primauté du droit européen"), _p('Hausser le budget des armées, combat aérien souverain autour du Rafale F5', False), _p("Revenir sur l'accord franco-algérien de 1968"), _p("Accord UE-Mercosur : en exclure l'élevage ou imposer des clauses miroirs", False)],
     add=[_s("Nouvelle Énergie, grand entretien de l'écologie (27/10)", 'https://www.unenouvelleenergie.fr/lenergie-doit-reconcilier-lindustrie-et-lecologie/')])
# Zemmour : examens d'entrée en sixième et en seconde (13/10, version de 2026 du certificat de fin de primaire), exclusion des élèves violents
_upd('zemmour', 'ecole', [_p("Examen d'entrée en sixième et en seconde ; « véritable baccalauréat »"), _p("Exclure les élèves violents, sans obligation pour l'État de les rescolariser"), _p("Retour à la dictée, au calcul mental et à la récitation ; autonomie des chefs d'établissement ; concurrence entre public et privé", False), _p('Classes de niveau au collège', True, True), _p("Interdire toute propagande idéologique à l'école", False, True)],
     add=[_s('CNews, Zemmour et le niveau scolaire (13/10)', 'https://www.cnews.fr/france/2026-10-13/niveau-scolaire-francais-que-propose-eric-zemmour-pour-retablir-la-meilleure')])
# S130 : leasing social, chiffre officiel du Gouvernement (« environ 50 000 commandes ») à la place des 47 000 ménages d'un site d'information,
# même phrase pour Philippe, Attal et Glucksmann
VE0 = VE; VE = VE.replace("47 000 ménages aidés", "environ 50 000 voitures commandées"); assert VE != VE0
LEAS_S = _src("Assemblée nationale, question écrite n° 810, réponse du Gouvernement (JO, 15/07/2025)", 2025, 'https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE810')
for _c in ('philippe', 'attal', 'glucksmann'):
    _e = OVR[(_c, 'environnement')]['evidence']; assert _e.count(VE0) == 1, _c
    _ev(_c, 'environnement', _e.replace(VE0, VE), add=[LEAS_S], drop=['connaissancedesenergies.org/leasing-social'])

# --- review 30 : registre du 31/10 (31/10/2026) ; décisions du porteur du 31/10, chaque étude et chaque citation relues à la source le 31/10
# Propositions ajoutées (règle d'ordre : celles de 2026 d'abord, les précises avant les intentions, puis les plus récentes ; 5 au plus par thème ;
# ce qui sort : registre S106) : Glucksmann, plan de sortie de crise du 22/10 (document du candidat publié par le compte officiel de Place
# publique) ; Philippe, interdiction de paraître et pointage, reconnaissance faciale (deux sources chacune, S136) ; Le Pen, allocations familiales
# des familles de délinquants récidivistes (pétition du RN, octobre 2026). Attal : blocage des réseaux sociaux retiré (demande d'utiliser un outil
# présenté par le camp comme existant, règle S134 ; S135) ; la reconnaissance faciale, qui exige une loi nouvelle, reste, avec la même lecture que
# chez Philippe. Lectures nouvelles, le même texte pour toutes les propositions du même type : Egalim (Attal, Retailleau), formation des médecins
# (Attal, Lisnard, Philippe), orientation (Philippe, Lisnard), régularisation par le travail (Glucksmann), SMIC (Glucksmann, comme Mélenchon),
# pointage (Philippe, Lisnard), services numériques (Glucksmann). Lectures corrigées après lecture du texte intégral (S128 : STAB, OR, VOILE ;
# S127 : INT « mitigés »), sources primaires (GN : OCDE ; CODE : rapport de France Stratégie ; DD : document de travail de la DEPP ; CEF, SECU).
def _jev(cid, th):
    """Texte « évidence » d'un thème tel que lu dans data/life-*.json (dernier fichier qui le contient, comme merge)."""
    ev = None
    for f in ('life-a.json', 'life-b.json', 'life-eco.json'):
        for t in J(f)['life'].get(cid, []):
            if t['theme'] == th: ev = html.unescape(t.get('evidence') or '')
    assert ev, (cid, th); return ev
def _rep(cid, th, old, new):
    o = OVR[(cid, th)]; assert o['evidence'].count(old) == 1, (cid, th, old); o['evidence'] = o['evidence'].replace(old, new)
GPLAN_S = _s('Place publique, plan de sortie de crise du candidat (22/10)', 'https://bsky.app/profile/placepublique.bsky.social/post/3myhxt47cic2k')
# sécurité
POINT = "Pointage lors des manifestations : non évalué."
FICH2 = "Cagoule en manifestation : délit depuis 2019. " + POINT  # FICH coupée en deux phrases, même contenu ; la seconde vaut aussi pour Philippe
assert FICH == "Cagoule en manifestation : délit depuis 2019 ; pointage non évalué."
_rep('lisnard', 'securite', FICH, FICH2)
CEF_S2 = _src("Cour des comptes, Les centres éducatifs fermés et les établissements pénitentiaires pour mineurs (observations définitives S2023-0733)", 2023, 'https://www.ccomptes.fr/sites/default/files/2023-10/20231016-S2023-0733-Centres-educatifs-fermes-etablissements-penitentiaires-pour-mineurs.pdf')
_ev('lisnard', 'securite', OVR[('lisnard', 'securite')]['evidence'], add=[CEF_S2])
o = OVR[('philippe', 'securite')]; assert [p['text'] for p in o['proposals']][-1] == "Supprimer le juge d'application des peines"
o['proposals'] = o['proposals'][:-1] + [_p("Interdire à des casseurs de paraître dans certains lieux et les obliger à pointer au commissariat avant les manifestations"),
                                        _p("Autoriser la reconnaissance faciale et des techniques de marquage pour identifier les casseurs")]
_ev('philippe', 'securite', o['evidence'] + " " + POINT + " " + RECO, add=[RECO_S,
    _s("Site Édouard Philippe, réaction aux émeutes (BFMTV-Le Figaro, 19/10)", 'https://www.edouardphilippe.fr/actualites/edouard-philippe-reagit-aux-emeutes-sur-bfmtv'),
    _s('Journal du Net, Philippe à Charleville-Mézières (22/10)', 'https://www.journaldunet.com/business/action-publique/1557005-edouard-philippe-presente-ses-propositions-pour-les-familles-et-defend-ses-positions-securitaires/')])
o = OVR[('attal', 'securite')]; t0 = [p['text'] for p in o['proposals']]
assert t0[3] == 'Bloquer temporairement et de façon ciblée certains réseaux sociaux pendant les émeutes' and t0[2] == 'Reconnaissance faciale et IA pour identifier les casseurs'
o['proposals'] = o['proposals'][:3] + o['proposals'][4:]
_rep('attal', 'securite', " " + RESEAUX, "")
_ev('attal', 'securite', o['evidence'], drop=['lesactusdunet.com', 'papers.ssrn.com/abstract=3330413', 'next.ink/178412'])
o = OVR[('le-pen', 'securite')]; assert len(o['proposals']) == 4 and o['proposals'][2]['old'] and not o['proposals'][1]['old']
o['proposals'] = o['proposals'][:2] + [_p('Suspendre les allocations familiales des familles de délinquants récidivistes')] + o['proposals'][2:]
o['add'].append(_s('Rassemblement national, pétition « Face au chaos, la France en ordre » (octobre)', 'https://rassemblementnational.fr/petition/face-au-chaos-la-france-en-ordre'))
DSA = "Plateformes : amendes jusqu'à 6 % du chiffre d'affaires mondial et suspension temporaire du service déjà prévues par le règlement européen sur les services numériques ; effet non évalué."
DSA_S = _src("Commission européenne, le cadre d'application de la législation sur les services numériques (règlement de 2022)", 2022, 'https://digital-strategy.ec.europa.eu/fr/policies/dsa-enforcement')
assert OVR[('glucksmann', 'securite')]['evidence'] == GILL + " Vidéosurveillance : utile dans 1,1 % des enquêtes (Gormand, gendarmerie)."
_upd('glucksmann', 'securite', [_p("Mettre fin aux armes mutilantes dans les manifestations et réformer la doctrine du maintien de l'ordre"),
                                _p("Plateformes : retrait en temps réel des contenus appelant à la destruction, sous peine d'amendes jusqu'à 6 % du chiffre d'affaires ou de suspension"),
                                _p("Responsabilité de l'État pour les dégâts, avec recours contre les auteurs ; indemnisation accélérée des commerçants, artisans et particuliers"),
                                _p('Police de proximité modernisée, équipes mobiles de prévention', False, True), _p('Doubler les Maisons du droit et de la justice', True, True)])
_ev('glucksmann', 'securite', DSA + " " + CASSE + " " + GILL, add=[GPLAN_S, DSA_S] + CASSE_S, drop=['police.be/5337/node/19373'])
# santé : formation des médecins (MED) ; Glucksmann, dépistage (plan du 22/10, sans étude)
MED = "Former plus de médecins : des études qui durent jusqu'à 12 ans, et une hausse qui ne garantit pas leur répartition sur le territoire (Cour des comptes, 2024)."
MED_S = _src("Cour des comptes, L'accès aux études de santé, quatre ans après la réforme", 2024, 'https://www.ccomptes.fr/sites/default/files/2024-12/20241211-Lacces-aux-%C3%A9tudes-de-sante.pdf')
_ev('attal', 'sante', MED + " " + _jev('attal', 'sante'), add=[MED_S])
_ev('lisnard', 'sante', MED + " " + _jev('lisnard', 'sante'), add=[MED_S])
_ev('philippe', 'sante', _jev('philippe', 'sante').replace(" Propositions non chiffrées.", " " + MED + " Propositions non chiffrées."), add=[MED_S])
assert MED in OVR[('philippe', 'sante')]['evidence']
_upd('glucksmann', 'sante', [_p('Consultations gratuites de dépistage en santé à 16 et à 20 ans'),
                             _p('Maisons de santé, permanences mobiles, centres de petites urgences', False, True),
                             _p('Fin de la T2A : financement hospitalier global pluriannuel', True, True),
                             _p('Plan de prévention hors ONDAM : cancers, cardiovasculaire, diabète', True, True)], add=[GPLAN_S])
# école : orientation (ORIENT, Philippe et Lisnard) ; groupes de niveau (GN) : source primaire de l'OCDE à la place de la reprise de presse ;
# classes dédoublées (DD) : document de travail officiel de la DEPP ajouté ; internats disciplinaires (INT) : « mitigés », texte des inspections
ORIENT = "Orientation : des réunions avec le chef d'établissement pour les élèves faibles de 3e et leurs parents ont réduit redoublement et décrochage de 25 à 40 % (essai aléatoire, France, 2017)."
ORIENT_S = _src("Goux, Gurgand, Maurin, réunions d'orientation en fin de collège, essai aléatoire dans l'académie de Versailles (Economic Journal)", 2017, 'https://www.parisschoolofeconomics.eu/publications-hal/adjusting-your-dreams-high-school-plans-and-dropout-behaviour')
_ev('philippe', 'ecole', OVR[('philippe', 'ecole')]['evidence'] + " " + ORIENT, add=[ORIENT_S])
_ev('lisnard', 'ecole', OVR[('lisnard', 'ecole')]['evidence'] + " " + ORIENT, add=[ORIENT_S])
GN_S2 = _src("OCDE, Résultats du PISA 2022 (volume II), chapitre 4, p. 158-159 : groupes de niveau", 2023, 'https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/12/pisa-2022-results-volume-ii_222a5ef6/a97db61c-en.pdf')
for _c in ('attal', 'retailleau', 'lisnard', 'zemmour'):
    assert GN in OVR[(_c, 'ecole')]['evidence'], _c
    _ev(_c, 'ecole', OVR[(_c, 'ecole')]['evidence'], add=[GN_S2], drop=['letudiant.fr/educpros/enquetes/lefficacite-des-groupes-de-niveau'])
DD_DT = _src("DEPP, document de travail n° 2026-E01, effets à long terme des classes réduites, première cohorte (p. 9)", 2026, 'https://www.education.gouv.fr/sites/default/files/document/les-effets-long-terme-de-la-r-duction-de-la-taille-de-classe-en-ducation-prioritaire-sur-les-performances-des-l-ves-478865.pdf')
_dd = [c for (c, th), o in OVR.items() if th == 'ecole' and DD in o.get('evidence', '')]
assert sorted(_dd) == ['attal', 'glucksmann', 'le-pen', 'melenchon', 'philippe'], _dd
for _c in _dd: _ev(_c, 'ecole', OVR[(_c, 'ecole')]['evidence'], add=[DD_DT])
INT2 = "Établissements pour élèves exclus (2010) : résultats mitigés, un quart des élèves sans solution en 2012, abandonnés (inspections, 2012)."
_rep('retailleau', 'ecole', INT, INT2)
_ev('retailleau', 'ecole', OVR[('retailleau', 'ecole')]['evidence'], add=[_src("Inspections générales (IGEN-IGAENR), Rapport annuel 2012, « Les établissements de réinsertion scolaire : bilan et perspectives » (p. 41-47)", 2012, 'https://www.vie-publique.fr/files/rapport/pdf/144000010.pdf')])
# économie : SMIC (même lecture que Mélenchon) et régularisation par le travail (Glucksmann) ; Egalim (Attal, Retailleau) ;
# règle d'or (OR : chiffre au lieu de « modéré ») ; incertitude politique (STAB : 12 pays, production et chômage, sans preuve causale)
SMICX = "Experts SMIC (2025) : risque pour l'emploi peu qualifié, SMIC à 62,5 % du médian."
assert _jev('melenchon', 'economie').startswith(SMICX)
SMICX_S = _src("Groupe d'experts sur le SMIC, rapport 2025", 2025, 'https://www.vie-publique.fr/files/rapport/pdf/301429_0.pdf')
REGUL = ("Régularisation liée à un contrat de travail (Espagne, 2005, ≈ 600 000 personnes) : cotisations +4 000 € par personne et par an, salaires des natifs "
         "peu qualifiés du secteur déclaré en hausse, pas d'afflux d'immigration mesuré, retour partiel au travail non déclaré (2025) ; délinquance des régularisés −0,6 point (Italie, 2017).")
REGUL_S = [_src("Elias, Monras, Vázquez-Grenno, titres de travail accordés aux sans-papiers en Espagne en 2005 (Journal of Labor Economics ; présentation de l'université de Barcelone)", 2025, 'https://www.ub.edu/school-economics/news/understanding-the-effects-of-granting-work-permits-to-undocumented-immigrants/'),
           _src("Pinotti, régularisation des immigrés et délinquance en Italie (American Economic Review ; présentation de l'université Bocconi)", 2017, 'https://clean.unibocconi.eu/research/criminal-and-illegal-behavior/clicking-on-heaven-door.-the-effect-of-immigrant-legalization-on-crime')]
o = OVR[('glucksmann', 'economie')]; assert [p['text'] for p in o['proposals']][0] == 'Taxer le 1 % des plus gros héritages pour hausser les salaires nets' and len(o['proposals']) == 4
o['proposals'] = [_p('Porter le SMIC à 1 700 € net')] + o['proposals']
_ev('glucksmann', 'economie', SMICX + " " + _jev('glucksmann', 'economie') + " " + REGUL, add=[GPLAN_S, SMICX_S] + REGUL_S, level='mitigee')
EGALIM = "Lois Egalim : efficacité économique difficile à établir, contrats écrits peu appliqués ; part agricole du prix au détail en hausse en 2021-2023 (Assemblée nationale, 2025)."
EGALIM_S = _src("Assemblée nationale, rapport d'information n° 1014 sur l'évaluation de la loi Egalim 2 (commission des affaires économiques)", 2025, 'https://www.assemblee-nationale.fr/dyn/17/rapports/cion-eco/l17b1014_rapport-information.pdf')
OR2 = ("Règle d'or : déficit réduit de 1,2 à 1,5 point de PIB selon un sous-groupe d'études, effet plus faible avec les meilleures méthodes (30 études, ZEW, 2016) ; "
       "Allemagne, dette de 81 % à 58 % du PIB (2010-2019), 60 Md€ d'emprunts annulés (2023).")
STAB2 = "Incertitude politique : suivie de moins d'investissement (États-Unis), de production et d'emploi (12 pays), sans preuve de causalité (2016) ; règle de stabilité fiscale non évaluée."
for _c in ('le-pen', 'philippe', 'retailleau'): _rep(_c, 'economie', OR, OR2)
for _c in ('attal', 'lisnard'): _rep(_c, 'economie', STAB, STAB2)
_rep('retailleau', 'economie', OR2 + " " + TEPA, OR2 + " " + EGALIM + " " + TEPA)
_ev('retailleau', 'economie', OVR[('retailleau', 'economie')]['evidence'], add=[EGALIM_S])
_ev('attal', 'economie', OVR[('attal', 'economie')]['evidence'] + " " + EGALIM, add=[EGALIM_S])
CODE_S2 = _src("France Stratégie, comité d'évaluation des ordonnances travail, rapport 2021 (p. 17 et 24)", 2021, 'https://www.vie-publique.fr/files/rapport/pdf/283002.pdf')
for _c in ('attal', 'retailleau'):
    _ev(_c, 'economie', OVR[(_c, 'economie')]['evidence'], add=[CODE_S2], drop=['lemondedudroit.fr/publications/248-etudes-et-documents/78930'])
# libertés : voile (« nul » : IZA 2019 ; « négatif » : APSR 2020) ; droit à la sécurité : texte de l'article L. 111-1 attesté par le dossier officiel
_vo, _vn = "après 2004, effet nul ou négatif selon les études (APSR, 2020)", "après 2004, aucun gain de plus (IZA, 2019) ou scolarité des filles en baisse (APSR, 2020)"
for _c in ('lisnard', 'le-pen'): _rep(_c, 'libertes', _vo, _vn)
_ev('retailleau', 'libertes', OVR[('retailleau', 'libertes')]['evidence'], add=[_src("Conseil constitutionnel, dossier documentaire de la décision n° 2020-889 QPC (texte de l'article L. 111-1 du code de la sécurité intérieure)", 2021, 'https://www.conseil-constitutionnel.fr/sites/default/files/as/root/bank_mm/decisions/2020889qpc/2020889qpc_doc.pdf')])
# environnement : SEQE 2 en place en 2028 (Commission européenne) ; Glucksmann, marges des carburants (plan du 22/10, sans coût public direct)
_rep('zemmour', 'environnement', SEQE, "Marché carbone des carburants (en place en 2028) : +10 à 15 c€ par litre à son entrée en vigueur (Institut Montaigne, 2025) ; taxe carbone suédoise : émissions des transports −11 % (2019).")
_ev('zemmour', 'environnement', OVR[('zemmour', 'environnement')]['evidence'], add=[_src("Commission européenne, ETS2 : bâtiments, transport routier et autres secteurs (en place en 2028)", 2026, 'https://climate.ec.europa.eu/eu-action/carbon-markets/ets2-buildings-road-transport-and-additional-sectors_en')])
_upd('glucksmann', 'environnement', [_p('Leasing social : 1 million de voitures électriques à 100 €/mois'),
                                     _p('Encadrer les marges de raffinage et de distribution des carburants pour baisser de 20 centimes le prix à la pompe'),
                                     _p("Loi climat : −90 % d'émissions en 2040", True, True),
                                     _p('Garder le nucléaire, construire de nouvelles unités, plan régional renouvelables', False)], add=[GPLAN_S])

# --- review 32 : simulateur et affichage, relecture du 31/10 (31/10/2026)
# (18) Nucléaire neuf : les deux lectures, Cour des comptes (EPR) et RTE, pour toute proposition de nouveaux réacteurs, chez tous (Le Pen,
# Glucksmann, Attal, Retailleau, Lisnard, Zemmour) ; dans l'ordre des propositions affichées. Mélenchon (sortie du nucléaire) garde la lecture
# RTE des scénarios sans nouveau nucléaire.
_ev('le-pen', 'environnement', RTE + " " + EPR, add=[EPR_S, RTE_S])
assert OVR[('attal', 'environnement')]['evidence'].startswith(EPR + " HCC 2026")
_ev('attal', 'environnement', EPR + " " + RTE + OVR[('attal', 'environnement')]['evidence'][len(EPR):], add=[RTE_S])
_ev('lisnard', 'environnement', EPR + " " + RTE, add=[RTE_S])
GLU_RTE = "RTE : scénarios combinant nouveaux réacteurs et renouvelables les plus compétitifs."
assert OVR[('glucksmann', 'environnement')]['evidence'] == VE + " " + GLU_RTE
_ev('glucksmann', 'environnement', VE + " " + EPR + " " + RTE, add=[EPR_S, RTE_S])
# (17) AME supprimée (Zemmour, santé) : même texte que l'état des études du quiz pour toutes les fiches AME (Le Pen, Retailleau, Lisnard, Zemmour)
_QE = J('quiz_effets.json')
AME = _QE['zemmour.ame']['etudes']
assert all(_QE[k]['etudes'] == AME for k in ('le-pen.ame', 'retailleau.ame', 'lisnard.ame'))
# Sources de l'état des études AME prises dans le quiz : depuis le 11/11/2026, le quiz ne garde que les sources citées (cas français) ;
# la lecture n'est plus publiée (bloc « études » retiré le 8/11), elle garde les sources qui restent.
AME_S = [_src(s['l'], s['a'], s['u']) for s in _QE['zemmour.ame']['src'] if any(x in s['u'] for x in ('271649', 'eecrev', 'journal.pone'))]
_ev('zemmour', 'sante', OVR[('zemmour', 'sante')]['evidence'] + " " + AME, add=AME_S)
# (2, 20) Contribution à l'UE : la lecture UEU s'appuie sur la source primaire (art. 311 du traité sur le fonctionnement de l'UE, décrit par le
# rapport de l'Assemblée nationale n° 3781 : décision « adoptée à l'unanimité par le Conseil […] puis approuvée par les États membres »),
# la même chez les trois candidats qui ont cette lecture ; chez Retailleau, la page d'un agrégateur (PGE) sur le contre-budget du RN est retirée.
UEU_S = _src("Assemblée nationale, rapport n° 3781 sur la décision relative aux ressources propres de l'UE (art. 311 du traité sur le fonctionnement de l'UE)", 2021,
             'https://www.assemblee-nationale.fr/dyn/15/rapports/cion_afetr/l15b3781_rapport-fond.pdf')
for _c in ('le-pen', 'melenchon', 'retailleau'):
    assert UEU in OVR[(_c, 'rayonnement')]['evidence'], _c
    _ev(_c, 'rayonnement', OVR[(_c, 'rayonnement')]['evidence'], add=[UEU_S], drop=(['planetegrandesecoles.com'] if _c == 'retailleau' else []))
# (29) Retailleau : heures supplémentaires = seuil « zéro cotisation » chiffré (1 623 h par an, livret « Le travail gagnant », p. 20) : précise
_p0 = OVR[('retailleau', 'economie')]['proposals']
assert _p0[-1] == _p('Exonérer de cotisations sociales les heures supplémentaires', False)
_p0[-1] = _p("Seuil « zéro cotisation » : heures travaillées au-delà de 1 623 h par an exonérées de toutes les cotisations sociales")
OVR[('retailleau', 'economie')]['add'].append(_src("Livret « Le travail gagnant »", 2026, 'https://www.avecretailleau.fr/api/media/file/Livret_Travail.pdf'))
# (32) Une année (de publication) et un titre par source, chez tous : article de Public Sénat du 6/11/2025 sur le « deal » de Philippe ;
# page de PGE sur le contre-budget du RN (même titre que dans la fiche de Le Pen)
TITRE_S = {'https://www.publicsenat.fr/actualites/economie/entreprises-un-deal-a-250-milliards-deuros-sur-un-quinquennat-que-represente-la-proposition-dedouard-philippe': ('Public Sénat / Rexecode', 2025),
           'https://www.planetegrandesecoles.com/budget-marine-le-pen-2027-mesures-contre-budget-rn': ('Planète Grandes Écoles (contre-budget RN)', 2026)}

# --- review 33 : liens rouverts le 31/10 (31/10/2026) ; registre S027, S193
# PDF du discours de Saint-Raphaël de D. Lisnard : fichier retiré du stockage du parti → compte rendu officiel du meeting là où il dit la même
# chose (20 000 places de prison ; collège unique et carte scolaire) ; logement : le compte rendu ne détaille pas l'article 55 de la loi SRU,
# le ZAN ni les terrains publics, le lien mort est seulement retiré (source officielle à retrouver, S193).
STR_OLD = 'Discours-de-David-Lisnard-a-Saint-Raphael.pdf'
STR_CR = _src('Nouvelle Énergie, compte rendu du meeting de Saint-Raphaël (3/07/2026)', 2026, 'https://www.unenouvelleenergie.fr/a-saint-raphael-david-lisnard-lance-sa-campagne-pour-faire-gagner-la-france-qui-fait/')
for _th, _add in (('securite', [STR_CR]), ('ecole', [STR_CR]), ('logement', [])):
    _o = OVR.setdefault(('lisnard', _th), {})
    _o['drop'] = _o.get('drop', []) + [STR_OLD]
    _o['add'] = [s for s in _o.get('add', []) if STR_OLD not in s['url']] + _add

# --- review 34 : une source qui parle pour le candidat, chaque proposition (31/10/2026) ; registre S193
# Règle d'attribution (la même pour les 8, décisions du porteur du 31/10) : une proposition affichée est attribuée au candidat par au moins une
# source qui parle pour lui : lui-même (discours, entretien, tribune, réseau officiel) ou son site de campagne ; un document officiel de son parti
# ou de son groupe publié après sa désignation, ou repris par lui ; une personne au rôle officiel dans sa campagne ; un média reconnu qui le cite
# (citation, ou propos rapportés précisément et datés), ou deux médias reconnus indépendants qui rapportent la même proposition ; pour une
# proposition de 2022, une analyse d'une institution reconnue (Institut Montaigne) ou d'un média reconnu qui décrit son programme officiel.
# Ne suffisent pas seuls : un agrégateur, un site non officiel, une seule reprise de presse sans citation, une étude. Une source qui parle pour le
# candidat remplace l'agrégateur ou le site non officiel qui portait la même proposition (sinon il reste, signalé) ; un lien mort est retiré.
# Reconfirmation : une proposition est « de 2026 » si une source qui parle pour le candidat la porte en 2026 (site de campagne, document du parti
# publié après la désignation, entretien cité) ; sinon elle est marquée « non reconfirmée », chez tous ; une page sans date ne reconfirme pas,
# sauf sur le site de campagne du candidat, ouvert pour cette élection (pétition contre le SEQE 2 : non). Une proposition dont une partie
# seulement est redite en 2026 est scindée (la partie de 2026, la partie non reconfirmée), et la règle d'ordre (2026 d'abord, précises, plus
# récentes, 5 au plus) s'applique ; une proposition sans source qui parle pour le candidat sort de l'affichage (registre S106), et une lecture
# d'étude ne sort que si plus aucune proposition de ce type n'est affichée dans le thème.
# Contrôle (merge) : chaque proposition affichée a, dans data/life-attribution.json, au moins une source qui parle pour le candidat, affichée
# dans le thème, qui n'est ni un agrégateur ni un site non officiel (même test de nom d'hôte que l'app) ni une étude (ATTR_OK ci-dessous).
def _cur(cid, th):
    """Propositions d'un thème telles qu'elles seraient affichées : liste réécrite plus haut (OVR), sinon dernier fichier data/life-*.json."""
    o = OVR.get((cid, th))
    if o and 'proposals' in o: return [dict(p) for p in o['proposals']]
    ps = None
    for f in ('life-a.json', 'life-b.json', 'life-eco.json', 'life-social.json'):
        for t in J(f)['life'].get(cid, []):
            if t['theme'] == th: ps = [norm_prop(p) for p in t.get('proposals', []) if (p['text'] if isinstance(p, dict) else p).strip()]
    assert ps is not None, (cid, th); return ps
def _put(cid, th, ps): OVR.setdefault((cid, th), {})['proposals'] = ps
def _rem(cid, th, *texts):
    """Retire de l'affichage (registre S106, avec la raison)."""
    ps = _cur(cid, th); T = [p['text'] for p in ps]
    for t in texts: assert t in T, (cid, th, t)
    _put(cid, th, [p for p in ps if p['text'] not in texts])
def _txt(cid, th, old, new=None, v=None, o=None):
    """Texte corrigé à la source, test « précis » (v) ou marque « non reconfirmée » (o), à sa place."""
    ps = _cur(cid, th); T = [p['text'] for p in ps]; assert old in T, (cid, th, old); i = T.index(old)
    ps[i] = dict(ps[i], text=new or old, **({} if v is None else {'verifiable': v}), **({} if o is None else {'old': o}))
    _put(cid, th, ps)
def _so(cid, th, add=(), drop=()):
    """Sources : retire (sous-chaîne de l'adresse, dans les données comme dans les ajouts) puis ajoute."""
    o = OVR.setdefault((cid, th), {})
    if drop:
        o['drop'] = o.get('drop', []) + list(drop)
        o['add'] = [s for s in o.get('add', []) if not any(d in s['url'] for d in drop)]
    if add: o['add'] = o.get('add', []) + [s for s in add if s['url'] not in {x['url'] for x in o.get('add', [])}]
AGG = ['votons-2027.fr', 'repere2027.fr', 'monvote2027.fr', 'france-vote.fr', 'planetegrandesecoles.com', 'lisnard.cards', 'wikiglucksmann.fr']

# Le Pen : sources officielles du RN (22 mesures pour 2022, livret « L'école » 2022) à la place de Votons 2027 ; peines planchers redites en 2026
# (« des peines minimales », pétition du RN d'octobre) séparées des remises de peine (2022 seulement, non reconfirmées) : la présomption de
# légitime défense (2022), 6e et à égalité avec les remises de peine, sort de l'affichage (S106) ; montants alignés sur le contre-budget
# (5,6 Md€ en 2027) et sur la candidate (contribution « nette », 14/10) ; FED, EDIP, SAFE : aucune source qui parle pour la candidate (S106).
RN22 = _src('Rassemblement national, « 22 mesures pour 2022 » (programme présidentiel de 2022)', 2022, 'https://rassemblementnational.fr/22-mesures')
RN_ECOLE = _src("Rassemblement national, livret « L'école » (programme présidentiel de 2022)", 2022, 'https://rassemblementnational.fr/documents/projet/projet-l-ecole.pdf')
LCP2410 = _s("LCP, contribution de la France à l'UE (24/10)", 'https://lcp.fr/actualites/taxer-les-multinationales-pour-financer-l-europe-le-debat-est-relance-444232')
assert [p['text'] for p in _cur('le-pen', 'securite')][3:] == ['Rétablir les peines planchers, supprimer les remises de peine', "Présomption de légitime défense pour les forces de l'ordre"]
_put('le-pen', 'securite', _cur('le-pen', 'securite')[:3] + [_p('Peines minimales (peines planchers) et comparution immédiate des interpellés'),
     _p('Supprimer les remises de peine', True, True)])
_so('le-pen', 'securite', add=[RN22], drop=AGG)
for _th in ('sante', 'environnement', 'libertes'): _so('le-pen', _th, add=[RN22], drop=AGG)
_so('le-pen', 'ecole', add=[RN22, RN_ECOLE], drop=AGG)
_so('le-pen', 'environnement', drop=['Les-Echos-11-02-2026-Page-7.pdf'], add=[_s('Les Echos, RN et PPE (11/02), copie du Syndicat des énergies renouvelables', 'https://www.syndicat-energies-renouvelables.fr/wp-content/uploads/2026/02/Les-Echos-11-02-2026-Page-7.pdf')])
_txt('le-pen', 'economie', 'Supprimer les subventions aux renouvelables : 5 Md€ dès la 1re année', 'Supprimer les tarifs préférentiels des renouvelables intermittentes : 5,6 Md€ en 2027')
_so('le-pen', 'economie', drop=AGG, add=[_s('Acteurs publics, contre-budget du RN (6/10)', 'https://acteurspublics.fr/articles/la-reforme-de-letat-et-des-collectivites-au-coeur-des-economies-programmees-par-le-rn/')])
_txt('le-pen', 'rayonnement', "Plafonner la contribution française au budget de l'UE à 5 Md€", "Plafonner la contribution nette de la France au budget de l'UE à 5 Md€ par an")
_rem('le-pen', 'rayonnement', 'Refuser les instruments européens de défense : FED, EDIP, SAFE')
_so('le-pen', 'rayonnement', drop=AGG + ['institut-sciences-strategiques.org'], add=[
    _s('Euronews, conférence de presse à Bruxelles (14/10)', 'https://www.euronews.com/2026/10/14/le-pen-lands-in-brussels-lashing-out-at-the-european-commission'), LCP2410,
    _s('Reuters via The Star, entretien sur BFMTV (22/05)', 'https://www.thestar.com.my/news/world/2026/05/23/le-pen-says-france-should-quit-nato-command-structure')])
del TITRE_S['https://www.planetegrandesecoles.com/budget-marine-le-pen-2027-mesures-contre-budget-rn']  # plus citée dans la Vie quotidienne

# Mélenchon (désigné le 3/05/2026) : documents de son site de campagne publiés depuis (synthèse des contributions du 17/07, plan « BTP et
# logement » du 24/09) → police de proximité, « sécurité sociale intégrale », 200 000 logements publics et meublés touristiques à 60 jours sont de
# 2026 ; le démantèlement des BAC (programme de 2022) n'y est pas redit : séparé, non reconfirmé. Propositions de 2022 : fiches de l'Institut
# Montaigne (programme officiel, « rendre public un bilan annuel » compris), profession de foi, amendement cosigné (2021). Livre-programme de 2025
# (lien mort, renvoie à l'accueil) retiré ; scolarité obligatoire à 18 ans : rien dans le programme de 2022 consultable (S106). Police de
# proximité seule : intention, même test que chez Glucksmann (« Police de proximité modernisée ») ; démantèlement des BAC : précis.
MONT_JLM = _src('Institut Montaigne, propositions du candidat (présidentielle 2022)', 2022, 'https://www.institutmontaigne.org/presidentielle-2022/jean-luc-melenchon')
SYN = 'https://melenchon2027.fr/programme/synthese-des-contributions/'
_put('melenchon', 'securite', [_p('Rétablir la police de proximité', False), _p("Dissoudre la BRAV-M, interdire LBD et grenades, remplacer l'IGPN"), _p('Démanteler les BAC', True, True),
                               _p('Mécanisme contraignant de régulation carcérale contre la surpopulation', True, True)])
_so('melenchon', 'securite', drop=AGG, add=[_s('Mélenchon 2027, synthèse des contributions, chapitre 4 (17/07)', SYN + 'chapitre-4-etendre-le-domaine-de-la-liberte/'),
    _s('Mélenchon 2027, synthèse des contributions, chapitre 7 (17/07)', SYN + 'chapitre-7-la-force-de-lentraide-2/'), MONT_JLM,
    _src('Assemblée nationale, amendement n° 23 du groupe LFI cosigné par J.-L. Mélenchon (16/03/2021)', 2021, 'https://www.assemblee-nationale.fr/dyn/15/amendements/3973/AN/23.pdf')])
_txt('melenchon', 'sante', '« 100 % Sécu » : soins prescrits remboursés intégralement', o=False)
_so('melenchon', 'sante', drop=AGG, add=[_s('Mélenchon 2027, synthèse des contributions (17/07)', 'https://melenchon2027.fr/synthese-des-contributions/'),
    _src('Profession de foi du candidat, version FALC (présidentielle 2022)', 2022, 'https://melenchon.fr/wp-content/uploads/2022/04/PF_Jean-Luc-Melenchon_FALC.pdf')])
_rem('melenchon', 'ecole', "Scolarité obligatoire jusqu'à 18 ans")
_so('melenchon', 'ecole', drop=AGG)
_so('melenchon', 'environnement', drop=AGG, add=[MONT_JLM])
for _t in ('200 000 logements publics par an pendant cinq ans', 'Plafonner les meublés touristiques à 60 jours par an'): _txt('melenchon', 'logement', _t, o=False)
_so('melenchon', 'logement', add=[_s('Mélenchon 2027, plan « BTP et logement » (24/09)', 'https://melenchon2027.fr/programme/plans-investissement/btp-logement/')])
_so('melenchon', 'libertes', drop=AGG + ['melenchon2027.fr/programme2025/livre/'], add=[_s('Mélenchon 2027, synthèse des contributions, chapitre 1 (17/07)', SYN + 'chapitre-1-le-pouvoir-au-peuple/'), MONT_JLM])

# Philippe : site de campagne à la place de Repère 2027 et de Votons 2027 ; Echos Plus (site non identifié comme média) retiré ; pays sûrs : même
# texte que ses deux sources (liste votée chaque année par le Parlement, site du candidat ; liste commune de l'UE, Euronews, 9/10).
_so('philippe', 'sante', drop=AGG, add=[_s('Site Édouard Philippe, « Pour une France plus prospère »', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-prospere')])
_so('philippe', 'environnement', add=[_s('Site de campagne, France plus sûre', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-sure')])
_so('philippe', 'logement', drop=['echosplus.com'], add=[_s('Site Édouard Philippe, « Pour une France plus attentive à ses enfants »', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-attentive-a-ses-enfants')])
_so('philippe', 'libertes', drop=AGG)
_txt('philippe', 'rayonnement', "Liste européenne commune de pays sûrs, sans droit d'asile", "Liste de pays sûrs votée chaque année par le Parlement et liste commune de l'UE, sans droit d'asile pour leurs ressortissants", v=True)
_so('philippe', 'rayonnement', add=[_s('Site de campagne, France plus sûre', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-sure')])

# Glucksmann (candidature déclarée le 23/08/2026) : « Acte I » de Place publique (juin 2025, co-dirigé et présenté par lui) à la place de
# WikiGlucksmann (non officiel) ; ses propositions restent non reconfirmées, sauf l'encadrement des loyers, redit dans son plan du 22/10 ;
# nouveau nucléaire redit en 2026 (LCP, 25/08), plans régionaux pour les renouvelables seulement dans l'Acte I : séparés, non reconfirmés.
# Aides au privé : « 10 Md€/an » n'est attribué au candidat que par WikiGlucksmann → retiré, la proposition devient une intention.
ACTE1 = _src('Place publique, « Acte I : notre vision pour la France » (juin 2025)', 2025, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf')
for _th in ('securite', 'sante', 'environnement', 'logement', 'libertes', 'economie'): _so('glucksmann', _th, drop=AGG, add=[ACTE1])
_txt('glucksmann', 'ecole', 'Conditionner les aides au privé (10 Md€/an) à la mixité sociale', 'Conditionner les aides au privé sous contrat à la mixité sociale', v=False)
_so('glucksmann', 'ecole', drop=AGG, add=[_s('LCP, premières lignes du programme', 'https://lcp.fr/actualites/presidentielle-raphael-glucksmann-devoile-les-premieres-lignes-de-son-possible-programme'),
    _s('France Inter, Franc-jeu (30/08)', 'https://www.radiofrance.fr/franceinter/podcasts/franc-jeu/franc-jeu-du-dimanche-30-aout-2026-6196033'),
    _s('LCP, dernier débat de la primaire (5/10)', 'https://lcp.fr/actualites/glucksmann-face-a-royal-divisions-sur-lfi-lycees-ce-qu-il-faut-retenir-du-dernier-debat'), GPLAN_S])
_put('glucksmann', 'environnement', [p if not p['text'].startswith('Garder le nucléaire') else _p('Garder le nucléaire, construire de nouvelles unités', False)
                                     for p in _cur('glucksmann', 'environnement')] + [_p('Plans régionaux d\'investissement dans les renouvelables', False, True)])
assert [p['text'] for p in OVR[('glucksmann', 'environnement')]['proposals']].count('Garder le nucléaire, construire de nouvelles unités') == 1
_so('glucksmann', 'environnement', add=[_s('LCP, « les 100 jours de la révolution écologique » (25/08)', 'https://lcp.fr/actualites/presidentielle-2027-s-il-gagne-raphael-glucksmann-engagera-les-100-jours-de-la')])
_txt('glucksmann', 'logement', 'Encadrement des loyers en zones tendues', o=False)
_so('glucksmann', 'logement', add=[GPLAN_S])
_so('glucksmann', 'rayonnement', drop=AGG)

# Attal : pages de son site à la place de MonVote2027 et de Votons 2027 ; suppression du JAP redite en 2026 (JDD, 2/08) ; prix de l'électricité
# stables cinq ans (et non dix) ; délai de deux mois pour répondre aux porteurs de projets. Logement intermédiaire dans les quotas SRU et ZAN
# simplifié : une seule reprise sans citation (Batirama ; Investies est un blog, pas un média reconnu), rien sur son site → S106.
_txt('attal', 'securite', "Supprimer le juge d'application des peines", o=False)
_so('attal', 'securite', drop=AGG, add=[_s('attalpresident.fr – réforme institutionnelle', 'https://attalpresident.fr/actualites/dans-le-jdd-gabriel-attal-veut-proposer-la-plus-grande-reforme-institutionnelle-depuis-1958')])
_so('attal', 'sante', drop=AGG, add=[_s('attalpresident.fr, mesure « assistant médical IA »', 'https://attalpresident.fr/programme/mesures/assistant-medical-ia'),
    _s('attalpresident.fr, mesures pour la jeunesse (10/10)', 'https://attalpresident.fr/actualites/gabriel-attal-presente-ses-mesures-pour-la-jeunesse-et-l-avenir-de-la-france')])
_txt('attal', 'environnement', "Garantir la stabilité des prix de l'électricité pendant dix ans", "Garantir la stabilité des prix de l'électricité pendant cinq ans")
_so('attal', 'environnement', drop=AGG, add=[_s('attalpresident.fr, mesure « plan Messmer II »', 'https://attalpresident.fr/programme/mesures/plan-messmer-2'),
    _s('attalpresident.fr, chantier « Dette écologique »', 'https://attalpresident.fr/programme/dette-ecologique'),
    _s("attalpresident.fr, prix de l'électricité stables pendant cinq ans (17/06)", 'https://attalpresident.fr/programme/mesures/stabilite-prix-electricite')])
_rem('attal', 'logement', 'Intégrer le logement intermédiaire dans les quotas SRU des communes', 'Simplifier le ZAN pour faciliter la construction')
_so('attal', 'logement', drop=['investies.fr'], add=[_s('attalpresident.fr, logement et bâtiment (29/09)', 'https://attalpresident.fr/actualites/gabriel-attal-veut-liberer-l-acces-au-logement-et-relancer-le-secteur-du-batiment')])
_txt('attal', 'libertes', 'Délai de réponse administrative de deux mois maximum inscrit dans la Constitution', 'Délai maximal de deux mois pour répondre aux porteurs de projets, inscrit dans la Constitution')

# Retailleau : pages de son site à la place de Repère 2027, Votons 2027 et MonVote2027 ; huit EPR2 conditionnés à l'avancement des six premiers ;
# déchéance de nationalité pour les pilleurs (franceinfo) : « violences contre les forces de l'ordre » ne se lit que sur un site non reconnu ;
# suppression du JAP (Public Sénat seul, sans citation) et contribution à l'UE, dépenses de défense comprises (Business AM seul, payant, sans
# citation) : S106 ; la lecture « contribution à l'UE » (UEU) sort de son thème « rayonnement », où plus aucune proposition de ce type n'est affichée.
FICHES_R = 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'
TITRE_S[FICHES_R] = ("avecretailleau.fr, fiches presse « Rétablir l'ordre dans les comptes publics » (12/10)", 2026)  # un titre pour les deux thèmes qui la citent
_txt('retailleau', 'securite', "Déchéance de nationalité des binationaux auteurs de pillages ou de violences contre les forces de l'ordre", 'Déchéance de nationalité des binationaux auteurs de pillages')
_rem('retailleau', 'securite', "Suppression du juge d'application des peines")
_so('retailleau', 'securite', drop=['presidentielle-jirai-jusquau-bout'])
_so('retailleau', 'sante', drop=AGG, add=[_s("avecretailleau.fr, fiches presse « Rétablir l'ordre dans les comptes publics » (12/10)", FICHES_R)])
_txt('retailleau', 'environnement', 'Commander huit EPR2 supplémentaires dans les deux premières années', 'Commander huit EPR2 supplémentaires dans les deux premières années, si les six premiers avancent comme prévu')
_so('retailleau', 'environnement', drop=AGG, add=[_s('avecretailleau.fr, construire les EPR2 dans les coûts et délais prévus', 'https://www.avecretailleau.fr/projet/mesure/construire-les-epr2-dans-les-couts-et-delais-prevus'),
    _s('avecretailleau.fr, fin des subventions aux éoliennes et au solaire', 'https://www.avecretailleau.fr/projet/mesure/cesser-de-subventionner-ce-qui-fait-monter-la-facture-les'),
    _s('avecretailleau.fr, hydroélectricité', 'https://www.avecretailleau.fr/projet/mesure/produire-et-stocker-plus-d-electricite-grace-aux-barrages')])
_so('retailleau', 'logement', drop=AGG, add=[_s('avecretailleau.fr, thème « Logement »', 'https://www.avecretailleau.fr/projet/theme/logement'),
    _s("avecretailleau.fr, intérêts d'emprunt déductibles", 'https://www.avecretailleau.fr/projet/mesure/reduire-le-cout-du-credit-des-familles'),
    _s('avecretailleau.fr, abroger le ZAN', 'https://www.avecretailleau.fr/projet/mesure/abroger-le-zan')])
_rem('retailleau', 'rayonnement', "Réduire la contribution française au budget de l'UE par la négociation", 'Intégrer les dépenses de défense dans le calcul de cette contribution')
_rep('retailleau', 'rayonnement', " " + UEU, "")
_so('retailleau', 'rayonnement', drop=AGG + ['businessam.be', UEU_S['url']])

# Lisnard : programme et pages de Nouvelle Énergie à la place de lisnard.cards (non officiel), Votons 2027, Repère 2027 et France-Vote ; article 55
# de la loi SRU (programme), ZAN « tel qu'il est conçu » (tribune du 9/05/2025, redit à Cannes le 29/08/2026), foncier public (seul entretien du
# 5/12/2025) non reconfirmé ; exonération de CFE pour les médecins libéraux ; article 55 de la Constitution visant la CEDH, dérogation « à la
# danoise » pour le droit de l'UE (Bayeux, 17/06). TVA unique à 25 % : seul lisnard.cards, son programme dit la question « pas tranchée » → S106,
# avec la lecture « TVA sociale » (CEPII), seule proposition de ce type du thème. Rayonnement : lectures du même type que chez les autres candidats
# (primauté de la loi nationale, comme Zemmour ; accord de 1968, comme Philippe).
_so('lisnard', 'securite', drop=AGG)
_txt('lisnard', 'sante', "Liberté d'installation, exonération de CFE pour libéraux en zone sous-dense", "Liberté d'installation, exonération de CFE pour les médecins libéraux en zone sous-dense")
_so('lisnard', 'sante', drop=AGG, add=[_s('Nouvelle Énergie, programme « Santé »', 'https://www.unenouvelleenergie.fr/notre-programme/sante/'),
    _s('Nouvelle Énergie, Livret Santé (6/05)', 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/05/Livret-Sante-Nouvelle-Energie.pdf')])
_so('lisnard', 'ecole', drop=AGG)
_so('lisnard', 'libertes', drop=AGG)
_so('lisnard', 'environnement', drop=AGG, add=[_s("Nouvelle Énergie, grand entretien de l'écologie (27/10)", 'https://www.unenouvelleenergie.fr/lenergie-doit-reconcilier-lindustrie-et-lecologie/'),
    _s('Nouvelle Énergie, « Quel candidat veut construire de nouveaux réacteurs nucléaires ? »', 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-construire-de-nouveaux-reacteurs-nucleaires/'),
    _s('Nouvelle Énergie, « Que pense David Lisnard du réchauffement climatique ? »', 'https://www.unenouvelleenergie.fr/questions/que-pense-david-lisnard-du-rechauffement-climatique/')])
_txt('lisnard', 'logement', "Supprimer l'objectif zéro artificialisation nette (ZAN)", "Supprimer l'objectif zéro artificialisation nette (ZAN) tel qu'il est conçu")
_txt('lisnard', 'logement', 'Mettre en vente ou à disposition des terrains publics', o=True)
_so('lisnard', 'logement', drop=AGG, add=[_s('Nouvelle Énergie, programme « Réussir une nouvelle ambition française »', 'https://www.unenouvelleenergie.fr/notre-programme/reussir-une-nouvelle-ambition-francaise/'),
    _src('Nouvelle Énergie, tribune « Quand le bâtiment ne va plus, rien ne va plus » (9/05/2025)', 2025, 'https://www.unenouvelleenergie.fr/quand-le-batiment-ne-va-plus-rien-ne-va-plus/'),
    _s('Nouvelle Énergie, « Quel candidat veut réindustrialiser la France ? » (rentrée de Cannes, 29/08)', 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-reindustrialiser-la-france/'),
    _src('Nouvelle Énergie, entretien au Figaro sur le logement (5/12/2025)', 2025, 'https://www.unenouvelleenergie.fr/david-lisnard-face-a-la-crise-du-logement-il-est-temps-de-briser-cette-spirale-infernale/')])
_rem('lisnard', 'economie', 'TVA unique à 25 % en douze ans pour baisser les charges')
CEPII = "CEPII (2007) : TVA sociale, emplois modestes si ciblée sur les bas salaires, pouvoir d'achat réduit."
_rep('lisnard', 'economie', " " + CEPII, "")
_so('lisnard', 'economie', drop=['cepii.fr/PDF_PUB/lettre/2007/let269.pdf'], add=[_s('Nouvelle Énergie, « David Lisnard veut-il baisser les impôts ? »', 'https://www.unenouvelleenergie.fr/questions/david-lisnard-veut-il-baisser-les-impots/')])
_txt('lisnard', 'rayonnement', "Réviser l'article 55 de la Constitution sur la primauté du droit européen",
     "Réviser l'article 55 de la Constitution pour faire primer la loi sur la CEDH ; pour le droit de l'UE, une dérogation à la danoise sur l'asile et l'immigration")
PRIM0 = "Aucune évaluation publique de l'effet d'une sortie de la CEDH ou d'une primauté constitutionnelle de la loi nationale sur le droit européen."
PRIM = "Aucune évaluation publique de l'effet d'une primauté de la loi nationale sur la CEDH ou sur le droit européen."
ALG = "Pas d'évaluation publique de l'effet d'une dénonciation de l'accord de 1968 sur les relations ou l'influence de la France."
assert _jev('philippe', 'rayonnement') == ALG and _jev('zemmour', 'libertes') == PRIM0 and OVR[('lisnard', 'rayonnement')]['evidence'] == FIN
_ev('lisnard', 'rayonnement', PRIM + " " + FIN + " " + ALG, drop=AGG, add=[_s('Discours de Bayeux', 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/06/Discours-de-David-Lisnard-a-Bayeux-17062026.pdf'),
    _s('Nouvelle Énergie, programme « Immigration »', 'https://www.unenouvelleenergie.fr/notre-programme/immigration/')])

# Zemmour : entretien du 25/10 (Les Incorrectibles, vidéo du candidat ; cité sans guillemets, transcription automatique non réécoutée) pour les
# méthodes traditionnelles ; Entrevue rapporte LCI, pas CNews. Programme des européennes de 2024 (document de parti antérieur à la désignation,
# règle S133) : chaque proposition cherchée dans le programme de 2022 (Institut Montaigne, entretiens de 2022) ou une source de 2026 qui parle pour
# lui. Article 55 : programme de 2022 (« toute nouvelle loi nationale »), non reconfirmé ; éolien : version de 2026 dans le plan de 140 Md€ repris
# le 17/09 (« fin de l'engagement de soutien public aux énergies renouvelables intermittentes ») ; voitures thermiques : entretien de 2022
# (« renégocier ce calendrier européen »), non reconfirmé ; directive sur la performance énergétique des bâtiments, sortie de la CEDH, loi Avia :
# rien en 2022 ni en 2026 → S106, comme la vente de HLM, le Livret A à 20 % (2022 : « livret innovation ») et les 40 000 soldats (agrégateurs
# seuls). Pétition contre le SEQE 2 sans date : non reconfirmée en 2026. Aucune proposition ne revient à leur place.
MONT_ZEM = _src('Institut Montaigne, propositions du candidat (présidentielle 2022)', 2022, 'https://www.institutmontaigne.org/presidentielle-2022/eric-zemmour')
INCORR = _s('Les Incorrectibles, émission du 25/10', 'https://lesincorrectibles.substack.com/p/eric-zemmour-la-france-face-au-chaos-1')
_so('zemmour', 'securite', drop=AGG + ['une-horde-de-barbares-maghrebins'], add=[_s('Entrevue, déclarations sur LCI (18/10)', 'https://entrevue.fr/medias/une-horde-de-barbares-maghrebins-et-africains-eric-zemmour-provoque/'),
    _s('Europe 1, « La France en face » (19/05)', 'https://www.europe1.fr/politique/en-direct-immigration-pouvoir-dachat-narcotrafic-ce-quil-faut-retenir-de-linterview-deric-zemmour-dans-la-france-en-face-936419')])
_so('zemmour', 'sante', drop=AGG, add=[_src('Le Quotidien du médecin, réponses écrites du candidat (1/04/2022)', 2022, 'https://www.lequotidiendumedecin.fr/actus-medicales/politique-de-sante/eric-zemmour-reconquete-un-conventionnement-preferentiel-pourra-etre-mis-en-place'), MONT_ZEM])
_so('zemmour', 'ecole', drop=AGG, add=[INCORR])
_ze = {p['text']: p for p in _cur('zemmour', 'environnement')}
_put('zemmour', 'environnement', [_ze["Six EPR d'ici 2035 et quatorze d'ici 2045"], _p('Mettre fin au soutien public aux énergies renouvelables intermittentes'),
     dict(_ze['Abroger le marché carbone européen sur les carburants et le chauffage (SEQE 2) avant 2028'], old=True),
     _p('Renégocier le calendrier européen de fin des voitures thermiques neuves en 2035', False, True)])
assert set(_ze) == {"Six EPR d'ici 2035 et quatorze d'ici 2045", 'Abroger le marché carbone européen sur les carburants et le chauffage (SEQE 2) avant 2028',
                    "Fin des financements français et européens à l'éolien", "Abroger l'interdiction des voitures thermiques neuves en 2035"}
_SQ = "Marché carbone des carburants (en place en 2028) : +10 à 15 c€ par litre à son entrée en vigueur (Institut Montaigne, 2025) ; taxe carbone suédoise : émissions des transports −11 % (2019)."
assert OVR[('zemmour', 'environnement')]['evidence'] == EPR + " " + _SQ + " " + RTE
BUDGET_ZEMMOUR_ARCHIVE = 'https://web.archive.org/web/20261201233243/https://www.budget2027.fr/'
_ev('zemmour', 'environnement', EPR + " " + RTE + " " + _SQ, drop=AGG, add=[_s('budget2027.fr, plan de 140 Md€ repris par le candidat (17/09) (copie archivée)', BUDGET_ZEMMOUR_ARCHIVE),
    _src("Le Journal de l'Automobile, entretien avec le candidat (24/03/2022)", 2022, 'https://journalauto.com/services/presidentielle-2022-eric-zemmour-r-jai-lintime-conviction-que-la-voiture-va-evoluer-avec-son-temps-et-perdurer/')])
OVR[('zemmour', 'logement')] = {'proposals': [], 'indicator': None, 'evidence': 'Pas de proposition publiée sur ce thème.', 'drop': ['http'], 'add': []}
_put('zemmour', 'libertes', [_p('Article 55 révisé : toute nouvelle loi nationale au-dessus du droit européen existant', True, True)])
_ev('zemmour', 'libertes', PRIM, drop=AGG, add=[MONT_ZEM])
_rem('zemmour', 'economie', "Orienter 20 % du Livret A vers l'investissement stratégique")
_so('zemmour', 'economie', drop=AGG, add=[MONT_ZEM])
_rem('zemmour', 'rayonnement', '40 000 soldats professionnels supplémentaires')
_so('zemmour', 'rayonnement', drop=AGG, add=[MONT_ZEM])

# Contrôle d'attribution (merge) : data/life-attribution.json donne, pour chaque proposition affichée (texte exact), les adresses des sources
# qui parlent pour le candidat ; chacune doit être affichée dans le thème et passer ATTR_OK. Une source parle pour le candidat si son adresse est
# (1) sur un domaine du candidat, de sa campagne ou de son parti, pour ce candidat seulement (le site d'un camp n'est jamais une source sur un
# autre) ; (2) sur un média reconnu ; (3) une fiche de programme d'une institution reconnue (Institut Montaigne, présidentielle 2022), un
# amendement signé ou la copie d'un article de presse nommé. Les études s'en distinguent de deux façons : leurs éditeurs (Cour des comptes, Insee,
# IPP, DEPP, Sénat et Assemblée pour leurs rapports, universités, revues, organismes internationaux) ne figurent dans aucune de ces listes, et
# aucune adresse citée pour une lecture (constantes ci-dessous) ni dans le quiz (quiz_effets.json, où ne figurent que des études et des
# statistiques) ne peut servir d'attribution. Agrégateurs et sites non officiels : refusés par le même test de nom d'hôte que l'app (NOFF).
OFFICIEL = {'le-pen': ('rassemblementnational.fr', 'deputes-rn.fr'), 'melenchon': ('melenchon2027.fr', 'melenchon.fr'), 'philippe': ('edouardphilippe.fr',),
            'glucksmann': ('place-publique.eu',), 'attal': ('attalpresident.fr',), 'retailleau': ('avecretailleau.fr', 'republicains.fr'),
            'lisnard': ('unenouvelleenergie.fr', 'nouvelle-energie-media-prod.s3.fr-par.scw.cloud'),
            'zemmour': ('parti-reconquete.fr', 'stop-hausse-carburant.fr')}
OFFICIEL_U = {'glucksmann': ('https://bsky.app/profile/placepublique.bsky.social/',)}  # compte officiel du parti
MEDIAS = ('franceinfo.fr', 'capital.fr', 'europe1.fr', 'lcp.fr', 'publicsenat.fr', 'cnews.fr', 'sudradio.fr', 'lalibre.be', 'actu.orange.fr', 'euronews.com',
          'thestar.com.my', 'acteurspublics.fr', 'lequotidiendumedecin.fr', 'journaldunet.com', 'lagazettefrance.fr', 'radiofrance.fr', 'touteleurope.eu',
          'lemoniteurdespharmacies.fr', 'batirama.com', 'journaldelagence.com', 'sfen.org', 'entrevue.fr', 'lesincorrectibles.substack.com', 'journalauto.com')
PROGRAMME_U = ('https://www.institutmontaigne.org/presidentielle-2022/', 'https://www.assemblee-nationale.fr/dyn/15/amendements/',
               'https://www.syndicat-energies-renouvelables.fr/wp-content/uploads/2026/02/Les-Echos-')
ETUDES = {s['url'] for s in [IPP_PP, HEN_S, EPR_S, MAINT_S, HCC_S, RTE_S, IA_S, MIN_S, CEF_S, CEF_S2, DECH_S, FICH_S, RECO_S, PARC_S, INT_S, STAB_S, CU_S,
                             SCH_S, RIP_S, SECU_S, CSM_S, GN_S, GN_S2, DD_DT, MED_S, ORIENT_S, SMICX_S, EGALIM_S, DSA_S, UEU_S, LEAS_S, CODE_S2, *DD_S, *SAL_S,
                             *EXAM_S, *CASSE_S, *CHEQ_S, *OR_S, *CODE_S, *DOUANE_S, *VOTE16_S, *VOILE_S, *SEQE_S, *VE_S, *REGUL_S, *AME_S]}
ETUDES |= {s['u'] for v in _QE.values() if isinstance(v, dict) for s in v.get('src', []) if isinstance(s, dict)}
def ATTR_OK(cid, u):
    return (host_in(u, OFFICIEL[cid]) or u.startswith(OFFICIEL_U.get(cid, ('\0',))) or host_in(u, MEDIAS) or u.startswith(PROGRAMME_U)) and u not in ETUDES

# --- review 37 : veille du 31/10 au 1/11 et propositions non affichées (01/11/2026) ; registre S195, S113
# Décisions du porteur du 1/11 ; chaque citation relue à la source le 1/11. Règle d'ordre commune (2026 d'abord, précises avant intentions, puis
# les plus récentes ; à égalité ou à date inconnue, ordre affiché gardé ; 5 au plus) : aucune proposition ne sort (S106).
# (1) Régularisation (S113) : chez Glucksmann, la version précise (≈ 300 000 ; titre de séjour après six mois de travail sur les deux dernières
# années), rapportée par deux médias reconnus indépendants (RTL, 28/10 ; franceinfo, 29/10 ; règle S136), remplace l'intention du 30/08 ; la
# réserve de RTL (« avant même une éventuelle intégration au programme ») est dans le titre de la source. La proposition de loi n° 3253 (déposée le
# 6/10, avant la désignation du candidat) ne vaut pas source seule (règle S133).
# (2) Même recherche chez les 8 (sources de 2026 qui parlent pour le candidat), même thème (économie) et même lecture (REGUL) : Le Pen, « zéro
# régularisation » (L. Jacobelli, l'un des porte-parole de campagne nommés les 3/07 et 14/09, cité par RTL le 28/10 ; précise : cible chiffrée) ;
# Mélenchon, « régulariser les travailleurs, étudiants, parents d'enfants scolarisés », déjà dans son programme selon la synthèse des contributions
# de son site (17/07/2026 ; intention : ni nombre ni critère) ; Philippe, « verrou Schengen » (site de campagne : aucun État européen ne doit
# pouvoir engager seul une régularisation massive au-delà d'un seuil défini collectivement ; intention : seuil non défini). Attal, Retailleau,
# Lisnard, Zemmour : aucune position de 2026 trouvée (sites de campagne et presse, 1/11 ; registre).
# (3) Le Pen : loi Hulot (Europe 1, 25/10, discours d'Orléans, sans l'adjectif de la candidate ; précise : loi nommée), sans étude vérifiée
# (S141) ; soins dentaires à 100 % de la base (contre-budget du groupe RN, 13/10 ; fiche « dentaire » déjà comptée), avec la même lecture que le
# « 100 % Sécu » de Mélenchon (une lecture par type : remboursement intégral par la Sécurité sociale ; rapport du Sénat sur l'enquête de la Cour
# des comptes, mêmes faits que le quiz de la fiche).
# (4) Zemmour : programme présidentiel de 2022 (PDF du candidat, 25/03/2022, 73 p.) = source de ses propositions de 2022 (non reconfirmées) :
# loi SRU abrogée (p. 44 ; logement, précise, lecture SRU comme Le Pen et Lisnard), loi Pleven abrogée et retour à la loi de 1881 (p. 62 ;
# libertés, précise), Livret Innovation (p. 37 ; économie, précise : avantage fiscal et usage publiés, « sans aucune fiscalité » dans « les
# start-ups et entreprises innovantes »), et source ajoutée aux propositions de 2022 déjà affichées qu'il contient (article 55 p. 6, impôts de
# production p. 25, prime « zéro charges » p. 28, 1 000 médecins salariés p. 53, AME p. 8, classes de niveau p. 22, propagande à l'école p. 21,
# défense à 70 Md€ p. 17, OTAN p. 16). Pleven et Livret Innovation : pas d'étude vérifiée (S141).
# (5) Retailleau : mesure n° 71 « Mettre fin aux quotas SRU » (site de campagne, mise à jour le 12/09/2026 ; précise), 5e (date non plus récente
# que les autres), lecture SRU (même type : fin du quota de l'article 55 ; objectifs gardés en volume en zone tendue, dit dans le texte).
# (6) Lisnard : « Simplifier les taux de TVA » (tribune du 16/04/2026 ; intention), 4e ; pas d'étude du même type (la lecture « TVA sociale »
# portait sur la TVA unique à 25 %, retirée le 31/10).
def _evc(cid, th):
    """Texte « évidence » courant d'un thème : réécrit plus haut (OVR), sinon celui de data/life-*.json."""
    return OVR.get((cid, th), {}).get('evidence') or _jev(cid, th)
MEDIAS += ('rtl.fr',)
RTL2810 = _s("RTL, régularisation de 300 000 travailleurs sans papiers par R. Glucksmann, « avant même une éventuelle intégration au programme » ; "
             "réponse de L. Jacobelli, porte-parole de campagne de M. Le Pen (28/10)",
             'https://www.rtl.fr/actu/politique/presidentielle-2027-raphael-glucksmann-promet-de-regulariser-300-000-sans-papiers-s-il-est-elu-le-ps-pousse-la-mesure-a-l-assemblee-7900690049')
FI2910 = _s('franceinfo, la campagne de R. Glucksmann et la régularisation de 300 000 travailleurs sans papiers (29/10)',
            'https://www.franceinfo.fr/politique/raphael-glucksmann/on-est-obliges-de-faire-attention-comment-raphael-glucksmann-cherche-la-parade-face-a-l-hostilite-des-insoumis-sur-le-terrain_8257408.html')
SYN_JLM = _s('Mélenchon 2027, synthèse des contributions (17/07)', 'https://melenchon2027.fr/synthese-des-contributions/')
SURE_EP = _s('Site de campagne, France plus sûre', 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-sure')
CB_RN = _s('Contre-budget 2027 du groupe RN', 'https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf')
E1_2510 = _s("Europe 1, premier discours de campagne à Orléans (25/10)", 'https://www.europe1.fr/politique/congres-du-rn-a-orleans-ce-quil-faut-retenir-du-premier-discours-de-campagne-de-marine-le-pen-1181118')
SRU_S = _src('Banque des Territoires – étude CGDD SRU', 2014, 'https://www.banquedesterritoires.fr/la-loi-sru-ca-sert-creer-du-logement-social')
R71 = _s('avecretailleau.fr, mesure n° 71 « Mettre fin aux quotas SRU » (12/09)', 'https://www.avecretailleau.fr/projet/mesure/construire-des-logements-sociaux-selon-les-besoins-locaux')
Z22 = _src("Programme présidentiel d'Éric Zemmour, « Pour que la France reste la France » (25/03/2022)", 2022,
           'https://assets.nationbuilder.com/themes/61c071ce4764e8b1483d1a8c/attachments/original/1648220408/programme_eric_zemmour_presidentielle_2022.pdf')
OFFICIEL_U['zemmour'] = (Z22['url'], BUDGET_ZEMMOUR_ARCHIVE)  # document du candidat et version du plan qu'il a reprise
DENT = ("Soins dentaires : 30,5 % des personnes sans complémentaire qui en avaient besoin n'ont pas pu les payer, 11,2 % avec (Drees, 2019) ; reste à charge "
        "supprimé sur une partie des prothèses : 92 % des patients avaient déjà consulté un dentiste, surtout plus de prothèses par patient (Cour des comptes, 2022) ; "
        "prise en charge intégrale par la Sécurité sociale non évaluée.")
DENT_S = _src("Sénat, rapport d'information n° 832 (2021-2022) sur l'enquête de la Cour des comptes sur la réforme du 100 % santé", 2022, 'https://www.senat.fr/rap/r21-832/r21-8321.pdf')
assert DENT_S['url'] in ETUDES  # étude (quiz de la fiche « dentaire »), jamais une attribution
# (1) Glucksmann : version précise en tête (2026, précise, la plus récente), lecture REGUL en premier (ordre des propositions)
_GR0 = "Régulariser les travailleurs sans papiers des secteurs qui manquent de main-d'œuvre"
_ps = _cur('glucksmann', 'economie'); assert [p['text'] for p in _ps].count(_GR0) == 1 and len(_ps) == 5
_put('glucksmann', 'economie', [_p("Régulariser environ 300 000 travailleurs sans papiers : titre de séjour après six mois de travail sur les deux dernières années")]
     + [p for p in _ps if p['text'] != _GR0])
_e = _evc('glucksmann', 'economie'); assert _e.endswith(" " + REGUL), _e
_ev('glucksmann', 'economie', REGUL + " " + _e[:-len(REGUL) - 1], add=[RTL2810, FI2910])
# (2) Le Pen (en tête : 2026, précise, la plus récente), Mélenchon (4e, intention), Philippe (5e, intention) : même lecture REGUL
_ps = _cur('le-pen', 'economie'); assert len(_ps) == 4 and not any(p['old'] for p in _ps)
_put('le-pen', 'economie', [_p("Zéro régularisation d'étrangers en situation irrégulière")] + _ps)
_ev('le-pen', 'economie', REGUL + " " + _evc('le-pen', 'economie'), add=[RTL2810, _s("Rassemblement national, nominations dans l'équipe de campagne (porte-parole, 27/10)",
    'https://rassemblementnational.fr/communiques/communique-de-presse-de-julien-sanchezdirecteur-de-campagne-de-marine-le-pen')] + REGUL_S)
_ps = _cur('melenchon', 'economie'); assert len(_ps) == 3 and all(p['verifiable'] and not p['old'] for p in _ps)
_put('melenchon', 'economie', _ps + [_p("Régulariser les travailleurs, les étudiants et les parents d'enfants scolarisés sans papiers", False)])
_ev('melenchon', 'economie', _evc('melenchon', 'economie') + " " + REGUL, add=[SYN_JLM] + REGUL_S)
_ps = _cur('philippe', 'economie'); assert len(_ps) == 4 and all(p['verifiable'] and not p['old'] for p in _ps)
_put('philippe', 'economie', _ps + [_p("« Verrou Schengen » : aucun État européen ne régularise massivement seul au-delà d'un seuil commun, sans l'accord de ses partenaires", False)])
_ev('philippe', 'economie', _evc('philippe', 'economie') + " " + REGUL, add=[SURE_EP] + REGUL_S)
# (3) Le Pen : environnement (loi Hulot en tête, puis la PPE de 2026, puis les propositions de 2022), santé (soins dentaires en tête)
_ps = _cur('le-pen', 'environnement')
assert [p['old'] for p in _ps] == [True, True, False] and _ps[2]['text'].startswith("S'opposer à la PPE 2026"), _ps
_put('le-pen', 'environnement', [_p("Abroger la loi Hulot de 2017, qui interdit la recherche d'hydrocarbures en France"), _ps[2], _ps[0], _ps[1]])
_so('le-pen', 'environnement', add=[E1_2510])
_ps = _cur('le-pen', 'sante'); assert len(_ps) == 3 and all(p['old'] for p in _ps)
_put('le-pen', 'sante', [_p('Rembourser à 100 % les soins dentaires, sur la base de la Sécurité sociale')] + _ps)
_ev('le-pen', 'sante', DENT + " " + _evc('le-pen', 'sante'), add=[CB_RN, DENT_S])
assert [p['text'] for p in _cur('melenchon', 'sante')][2] == '« 100 % Sécu » : soins prescrits remboursés intégralement'
_ev('melenchon', 'sante', _evc('melenchon', 'sante') + " " + DENT, add=[DENT_S])
# (4) Zemmour : propositions de 2022 (non reconfirmées), programme du candidat
OVR[('zemmour', 'logement')].update(proposals=[_p('Abroger la loi SRU, qui impose aux communes un quota de logements sociaux', True, True)], evidence=SRU, add=[Z22, SRU_S])
_ps = _cur('zemmour', 'libertes'); assert len(_ps) == 1
_put('zemmour', 'libertes', _ps + [_p('Abroger la loi Pleven de 1972 et revenir à la loi de 1881 sur la liberté de la presse', True, True)])
_ps = _cur('zemmour', 'economie'); assert len(_ps) == 3 and [p['old'] for p in _ps] == [False, True, True]
_put('zemmour', 'economie', _ps + [_p('Créer un Livret Innovation : épargne investie sans impôt dans les start-ups et entreprises innovantes', True, True)])
for _th in ('sante', 'ecole', 'libertes', 'economie', 'rayonnement'): _so('zemmour', _th, add=[Z22])
# (5) Retailleau : fin des quotas SRU, 5e ; lecture SRU après celle des intérêts d'emprunt (ordre des propositions)
_ps = _cur('retailleau', 'logement'); assert len(_ps) == 4 and all(p['verifiable'] and not p['old'] for p in _ps)
_put('retailleau', 'logement', _ps + [_p("Mettre fin aux quotas SRU : objectifs de logements sociaux en volume, fixés par contrat entre le préfet et l'intercommunalité, "
                                          "aucun en zone non tendue ; plus d'aides publiques au-delà de 30 % de logements sociaux")])
_ev('retailleau', 'logement', _evc('retailleau', 'logement') + " " + SRU, add=[R71, SRU_S])
# (6) Lisnard : simplification des taux de TVA, 4e (2026, intention) ; source déjà affichée dans le thème (tribune du 16/04)
_ps = _cur('lisnard', 'economie'); assert len(_ps) == 3 and all(p['verifiable'] and not p['old'] for p in _ps)
_put('lisnard', 'economie', _ps + [_p('Simplifier les taux de TVA', False)])

# --- review 38 : revue du 2/11 (02/11/2026) ; registre S140, S141, S201, S092
# Décisions du porteur du 2/11 ; chaque citation et chaque étude relues à la source le 2/11. Même règle d'ordre (2026 d'abord, précises avant
# intentions, puis les plus récentes ; à égalité ou à date inconnue, ordre affiché gardé ; 5 au plus) et même règle d'attribution pour les 8.
# (1) Glucksmann, libertés : « rendre inéligibles » les personnes condamnées pour injure raciale, incitation à la haine raciale ou antisémitisme
# (Face-à-Face BFMTV-RMC du 2/11, citation écrite de BFMTV ; précise : infractions et sanction nommées), en tête (2026, précise, la plus
# récente). Fait de départ, sans niveau : inéligibilité obligatoire pour des délits de presse censurée en 2017 (décision n° 2017-752 DC,
# cons. 13) ; projet de loi du Gouvernement déposé au Sénat le 9/07/2026 (n° 890, art. 6), non examiné. Aucune étude d'effet trouvée.
# Même recherche chez les 8 : aucune autre proposition d'inéligibilité de ce type dans les données.
# (2) Glucksmann, économie : stages de plus de deux mois payés au moins 1 000 € par mois (message du candidat du 15/10, cité par CNews ; plan
# du 22/10) : précise, 4e (2026, précise ; plan du 22/10, comme le SMIC à 1 700 €) ; le « Buy European Act » (non reconfirmé, intention)
# devient 6e et sort de l'affichage (S106 ; la fiche « industrie » le garde). Aucune proposition sur la gratification des stages chez les 7 autres.
# (3) Lectures (S141), constantes partagées, niveau selon les définitions de NIV ; une lecture qui porte sur une mesure voisine est « mitigée »
# (décision du porteur du 2/11) : suspension des allocations familiales pour absentéisme (loi de 2010, abrogée en 2013 ; Sénat, rapport n° 56,
# 2012) chez Le Pen (motif voisin : délinquance) et, même règle pour une même mesure, chez Philippe (amende des parents d'absentéistes : même
# motif, instrument voisin) ; bilans de santé (Glucksmann : bilan gratuit des 18-25 ans déjà ouvert = fait sans niveau ; revue Cochrane de 2019
# sur les adultes = mesure voisine) ; Mercosur (Lisnard : évaluation avant signature, projection) ; caution Visale (Attal) ; formations du
# supérieur (Attal : écoles privées américaines, mesure voisine ; le quiz n'en garde pas le cas, contexte non comparable) ; interdictions de
# louer liées au DPE (Retailleau : constat d'absence de données de l'étude d'impact du projet de loi n° 801, et fait de la CAE sans niveau) ;
# Livret Innovation (Zemmour : réduction d'impôt pour l'investissement dans les PME, même type d'instrument) ; loi Pleven (Zemmour : fait
# chiffré et constat d'absence d'évaluation). Pas de repère nucléaire de plus pour Retailleau (lectures EPR et RTE déjà communes).
# (4) S092 : la note de la DEPP d'octobre 2026 est le document de travail n° 2026-E18 (portail des publications de la DEPP, lu en entier) :
# il remplace le relais professeurs-des-ecoles.com partout où la lecture des classes dédoublées est citée ; lecture DD inchangée.
MEDIAS += ('bfmtv.com',)
BFM0211 = _s("BFMTV, Face-à-Face BFMTV-RMC : inéligibilité des personnes condamnées pour injure raciale, incitation à la haine raciale ou antisémitisme (2/11)",
             'https://www.bfmtv.com/politique/il-n-y-avait-que-des-dirigeants-de-gauche-raphael-glucksmann-deplore-qu-il-n-y-ait-pas-eu-de-moment-d-unite-nationale-lors-de-l-hommage-aux-victimes-de-l-attentat-a-trappes_AV-202611020342.html')
CC2017 = _src("Conseil constitutionnel, décision n° 2017-752 DC du 8 septembre 2017 (loi pour la confiance dans la vie politique), cons. 13", 2017,
              'https://www.conseil-constitutionnel.fr/decision/2017/2017752DC.htm')
PJL890 = _src("Sénat, projet de loi n° 890 (2025-2026) de cohésion républicaine par la lutte contre le racisme et l'antisémitisme, art. 6 (déposé le 9/07/2026)", 2026,
              'https://www.senat.fr/leg/pjl25-890.html')
INELIG = ("Inéligibilité obligatoire pour des délits de presse : censurée en 2017 au nom de la liberté d'expression (Conseil constitutionnel) ; "
          "projet de loi du Gouvernement déposé au Sénat en juillet 2026, non examiné, qui la rend obligatoire pour les délits du code pénal à caractère raciste punis d'au moins trois ans.")
CNEWS1510 = _s("CNews, stages payés au moins 1 000 € par mois, message du candidat (15/10)",
               'https://www.cnews.fr/france/2026-10-15/des-stages-remuneres-1000-euros-par-mois-raphael-glucksmann-promet-que-cette')
CIOTTI = ("Suspension des allocations familiales pour absentéisme scolaire (2011-2013) : 472 familles touchées de février 2011 à mars 2012, "
          "absentéisme inchangé, effet non mesurable avec les données disponibles (Sénat, 2012).")
CIOTTI_S = _src("Sénat, rapport n° 56 (2012-2013) de D. Assouline sur la proposition de loi abrogeant la suspension des allocations familiales pour absentéisme", 2012,
                'https://www.senat.fr/rap/l12-056/l12-0562.html')
BILAN = "Bilan de prévention gratuit déjà ouvert aux 18-25 ans depuis 2024 (« Mon bilan prévention ») ; aucun à 16 ans (Service public, 2026)."
BILAN_S = _src("Service-public.fr, « Mon bilan prévention » : rendez-vous gratuits des 18-25, 45-50, 60-65 et 70-75 ans (5/10/2026)", 2026,
               'https://www.service-public.gouv.fr/particuliers/actualites/A17677')
COCH = "Bilans de santé généraux proposés à des adultes : peu ou pas d'effet sur la mortalité (17 essais, Cochrane, 2019)."
COCH_S = _src("Krogsbøll, Jørgensen, Gøtzsche, bilans de santé généraux chez l'adulte (revue Cochrane CD009009)", 2019,
              'https://www.cochrane.org/evidence/CD009009_general-health-checks-reducing-illness-and-mortality')
MERCO = ("Projet d'accord UE-Mercosur de 2019 (évaluation avant signature) : part du Mercosur dans les aloyaux de bœuf vendus en Europe de 12 % à 21-24 % "
         "en 2030, déforestation annuelle accélérée d'environ 5 % pendant six ans ; aucune exigence sur les modes de production (commission d'évaluation, 2020).")
MERCO_S = _src("Rapport au Premier ministre de la commission d'évaluation du projet d'accord UE-Mercosur (présidée par S. Ambec)", 2020,
               'https://www.info.gouv.fr/upload/media/default/0001/01/2020_09_rapport_de_la_commission_devaluation_du_projet_daccord_ue_mercosur.pdf')
VISALE = ("Caution gratuite Visale : 318 000 baux en 2023, 8 % des locations ; 79 % n'auraient pas été signés sans elle selon une évaluation de 2020 ; "
          "14,9 % des impayés des jeunes récupérés (Cour des comptes, 2025).")
VISALE_S = _src("Cour des comptes, Rapport public annuel 2025, « L'accès des jeunes au logement »", 2025,
                'https://www.ccomptes.fr/sites/default/files/2025-03/20250319-RPA2025-volume1-acces-des-jeunes-au-logement.pdf')
FORM = ("Écoles privées à but lucratif privées d'aides fédérales pour trop d'impayés de prêts : inscriptions −40 %, mais −3 % au total, "
        "les étudiants allant ailleurs (États-Unis, 2020).")
FORM_S = _src("Cellini, Darolia, Turner, Where Do Students Go when For-Profit Colleges Lose Federal Aid? (NBER w22967 ; AEJ: Economic Policy, 2020)", 2020,
              'https://www.nber.org/papers/w22967')
DPE_ABS = "Interdiction de louer les passoires énergétiques : l'État n'a pas les données pour chiffrer l'effet d'un assouplissement (étude d'impact, 2026)."
DPE_CAE = "Consommation réelle : écart entre logements classés A-B et G six fois plus faible que selon le DPE (CAE, 2024)."
DPE_S = [_src("Sénat, étude d'impact du projet de loi visant la relance et la décentralisation du logement (n° 801), article 6", 2026,
              'https://www.senat.fr/leg/etudes-impact/pjl25-801-ei/pjl25-801-ei.pdf'),
         _src("Astier, Salem, Fack, Fournel, Maisonneuve, Performance énergétique du logement et consommation d'énergie : les enseignements des données bancaires (CAE, Focus n° 103)", 2024,
              'https://cae-eco.fr/static/pdf/focus-103-dpe-230110.pdf')]
LIVRET = ("Réduction d'impôt pour l'épargne investie dans les PME : aucune hausse des investissements décelée quand le taux est passé de 18 % à 25 % ; "
          "fonds pour l'innovation devenus marginaux (IGF, 2023).")
LIVRET_S = _src("Inspection générale des finances, évaluation des réductions d'impôt sur le revenu Madelin pour l'investissement des particuliers dans les PME (rapport au Parlement)", 2023,
                'https://www.vie-publique.fr/files/rapport/pdf/293818.pdf')
PLEVEN = ("Injures, diffamations et provocations à caractère raciste (loi de 1881 modifiée en 1972) : 1 056 infractions sanctionnées en 2024, +16 % sur un an ; "
          "effet d'une abrogation non évalué (ministère de la Justice, 2025).")
PLEVEN_S = _src("Ministère de la Justice (DACG, BEPP), bilan statistique des infractions à caractère raciste, contribution au rapport 2025 de la CNCDH", 2025,
                'https://www.cncdh.fr/sites/default/files/2026-06/Note%20statistique%20traitement%20judiciaire%20des%20infractions%20%C3%A0%20caract%C3%A8re%20raciste%20-%20BEPP%20oct%202025%20%28002%29.pdf')
DEPP_E18 = _src("DEPP, document de travail n° 2026-E18, effets à long terme des classes réduites en éducation prioritaire, trois premières cohortes (p. 14)", 2026,
                'https://archives-statistiques-depp.education.gouv.fr/digitalCollection/DigitalCollectionAttachmentDownloadHandler.ashx?parentDocumentId=57771&documentId=57772&skipWatermark=true&skipCopyright=true')
ETUDES |= {s['url'] for s in [CC2017, PJL890, CIOTTI_S, BILAN_S, COCH_S, MERCO_S, VISALE_S, FORM_S, *DPE_S, LIVRET_S, PLEVEN_S, DEPP_E18]}
# (1) Glucksmann, libertés
_ps = _cur('glucksmann', 'libertes'); assert len(_ps) == 3 and _ps[0]['text'].startswith('Convention citoyenne')
_put('glucksmann', 'libertes', [_p("Rendre inéligibles les personnes condamnées pour injure raciale, incitation à la haine raciale ou antisémitisme")] + _ps)
_ev('glucksmann', 'libertes', INELIG + " " + _evc('glucksmann', 'libertes'), add=[BFM0211, CC2017, PJL890])
# (2) Glucksmann, économie
_BEA = "« Buy European Act » : préférence européenne dans les marchés publics"
_ps = _cur('glucksmann', 'economie'); assert [p['text'] for p in _ps][4] == _BEA and [p['verifiable'] for p in _ps] == [True, True, True, False, False]
_put('glucksmann', 'economie', _ps[:3] + [_p("Rémunérer au moins 1 000 € par mois tout stage de plus de deux mois")] + [_ps[3]])
_so('glucksmann', 'economie', add=[CNEWS1510])
# (3) Lectures
_ev('le-pen', 'securite', _evc('le-pen', 'securite') + " " + CIOTTI, add=[CIOTTI_S])
_AMP = "Amendes aux parents d'absentéistes : sans lien avec le niveau d'absences (pays de Galles, 2018) ; pas d'évaluation française."
_rep('philippe', 'ecole', _AMP, _AMP + " " + CIOTTI); _ev('philippe', 'ecole', OVR[('philippe', 'ecole')]['evidence'], add=[CIOTTI_S])
_e = _evc('glucksmann', 'sante'); assert _e.startswith('Maisons de santé'), _e
_ev('glucksmann', 'sante', BILAN + " " + COCH + " " + _e, add=[BILAN_S, COCH_S])
assert [p['text'] for p in _cur('lisnard', 'rayonnement')][-1].startswith('Accord UE-Mercosur')
_ev('lisnard', 'rayonnement', _evc('lisnard', 'rayonnement') + " " + MERCO, add=[MERCO_S])
assert [p['text'] for p in _cur('attal', 'logement')][-1].startswith('Garantie universelle des loyers')
_ev('attal', 'logement', _evc('attal', 'logement') + " " + VISALE, add=[VISALE_S])
assert [p['text'] for p in _cur('attal', 'ecole')][3].startswith('Évaluer licences et masters')
_ev('attal', 'ecole', _evc('attal', 'ecole') + " " + FORM, add=[FORM_S])
_e = _evc('retailleau', 'logement'); assert _e.endswith(" " + SRU), _e
_ev('retailleau', 'logement', _e[:-len(SRU) - 1] + " " + DPE_ABS + " " + DPE_CAE + " " + SRU, add=DPE_S)
_ev('zemmour', 'economie', _evc('zemmour', 'economie') + " " + LIVRET, add=[LIVRET_S])
_ev('zemmour', 'libertes', _evc('zemmour', 'libertes') + " " + PLEVEN, add=[PLEVEN_S])
# (4) S092 : document de travail de la DEPP à la place du relais, chez tous les candidats qui ont la lecture des classes dédoublées
_RELAIS = 'professeurs-des-ecoles.com'; _n = 0
for _o in OVR.values():
    if any(_RELAIS in s['url'] for s in _o.get('add', [])):
        _o['add'] = [DEPP_E18 if _RELAIS in s['url'] else s for s in _o['add']]; _n += 1
assert _n == 5, _n
DD_S[1] = DEPP_E18

# --- review 41 : revue du 8/11 (08/11/2026) ; registre S106, S159, S211 et suivants
# Décisions du porteur du 8/11 ; chaque citation relue à la source (veille vérifiée du 8/11). Même règle d'ordre pour les 8 (2026 d'abord,
# précises avant intentions, puis les plus récentes ; à égalité ou à date inconnue, ordre affiché gardé ; 5 au plus, S106) et même attribution.
# (1) Mélenchon, programme « L'Avenir en commun » publié le 6/11/2026 (melenchon2027.fr, livre en ligne) : école, la proposition sur les
# effectifs suit le texte du programme (priorité aux maternelles et aux REP, et non plus au secondaire public : note du 14/10) ; environnement,
# −65 % d'émissions « d'ici 2033 » (et non 2030) et nucléaire (pas de prolongation au-delà de 60 ans, arrêt de l'EPR2), reconfirmés ; sécurité
# (BAC, régulation carcérale) et libertés (proportionnelle, RIC, 49.3) reconfirmées : plus marquées « non reconfirmées ». Plan de 200 Md€ et
# fin des exonérations au-delà de 2 SMIC : absents du texte en ligne, inchangés (registre).
# (2) Délit de pillage, même traitement pour les deux candidats qui le proposent (sécurité, précise : délit nommé) : Retailleau (France Info,
# 5/11, cité par Le Parisien) et Lisnard (site de son parti, 4/11). Retailleau : suppression du juge d'application des peines (BFMTV, 3/11,
# citation du candidat dans le titre ; même proposition que Philippe, Attal et Zemmour). Les plus récentes entrent en tête ; la 6e sort (S106) :
# Retailleau, « Peines minimales obligatoires… » (Europe 1, la plus ancienne avec la proposition voisine, dernière à égalité ; la lecture des
# peines planchers sort avec elle, plus aucune proposition de ce type n'étant affichée ; la fiche « sécurité » la garde) ; Lisnard, « Construire
# 20 000 places de prison » (3/07, la plus ancienne ; lecture des places de prison retirée ; la fiche « prisons » la garde).
# (3) Retailleau : « 1 000 établissements publics innovants d'ici 2032 » (site, mis à jour le 24/09) remplace le libellé « libres » ;
# primauté de la Constitution sur le droit de l'UE (site, 22/09 ; précise) et « pas d'IA avant le collège » (CNews, 8/09 ; intention, aucun texte
# ni instrument) : 6es de leur thème (date de page ou d'annonce non plus récente que les autres ; intention après les précises), hors affichage (S106).
# (4) Attal : réseaux sociaux interdits aux moins de 15 ans et couvre-feu numérique de 22 h à 8 h pour les 15-18 ans (site de campagne, 5/11 ;
# précise : âges et horaires nommés), libertés (3 → 4). Lisnard : enseignants recrutés comme contractuels (déjà affichés) : Capital (28/10) ajouté.
MEDIAS += ('leparisien.fr',)
LV41 = 'https://melenchon2027.fr/programme/livre/'
LV_FUT2 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Le goût du futur », chapitre 2", LV41 + 'le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre2')
LV_BIF1 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Pour une bifurcation écologique et sociale », chapitre 1", LV41 + 'pour-une-bifurcation-ecologique-et-sociale/chapitre1')
LV_BIF3 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Pour une bifurcation écologique et sociale », chapitre 3", LV41 + 'pour-une-bifurcation-ecologique-et-sociale/chapitre3')
LV_6R1 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Fonder la 6e République », chapitre 1", LV41 + 'fonder-la-6e-republique/chapitre1')
LV_6R2 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Fonder la 6e République », chapitre 2", LV41 + 'fonder-la-6e-republique/chapitre2')
_txt('melenchon', 'ecole', 'Se rapprocher en un mandat de 19 élèves par classe (moyenne européenne), priorité au secondaire public',
     "Réduire partout les effectifs sous la moyenne européenne de 19 élèves par classe, priorité aux maternelles et aux réseaux d'éducation prioritaire (REP)")
_so('melenchon', 'ecole', add=[LV_FUT2])
_txt('melenchon', 'environnement', "−65 % d'émissions en 2030, bilan public annuel", "−65 % d'émissions de gaz à effet de serre d'ici 2033, bilan public annuel incluant les émissions importées", o=False)
_txt('melenchon', 'environnement', 'Sortir du nucléaire : abandon des EPR, démantèlement planifié', "Fermeture progressive des centrales nucléaires sans prolongation au-delà de 60 ans, arrêt du programme EPR2", o=False)
_so('melenchon', 'environnement', add=[LV_BIF1, LV_BIF3])
for _t in ('Démanteler les BAC', 'Mécanisme contraignant de régulation carcérale contre la surpopulation'): _txt('melenchon', 'securite', _t, o=False)
_so('melenchon', 'securite', add=[LV_6R2], drop=['institutmontaigne.org/presidentielle-2022/jean-luc-melenchon', 'assemblee-nationale.fr/dyn/15/amendements/3973/AN/23.pdf'])
for _t in ("Proportionnelle à l'Assemblée et RIC", 'Abolir le 49.3'): _txt('melenchon', 'libertes', _t, o=False)
_so('melenchon', 'libertes', add=[LV_6R1], drop=['institutmontaigne.org/presidentielle-2022/jean-luc-melenchon'])
# (2) délit de pillage, juge d'application des peines
LP0511 = _s("Le Parisien, délit de pillage proposé par B. Retailleau sur France Info (5/11)", 'https://www.leparisien.fr/politique/commerces-attaques-lors-de-manifestations-bruno-retailleau-propose-de-creer-un-delit-de-pillage-05-11-2026-EGLXAHMB3FEQLNGY7Z6A6W67A4.php')
BFM0311J = _s("BFMTV, « Vous Président » : B. Retailleau veut « supprimer le juge d'application des peines » (3/11)", 'https://www.bfmtv.com/politique/elections/presidentielle/video-bruno-retailleau-candidat-lr-pour-la-presidentielle-veut-supprimer-le-juge-d-application-des-peines_VN-202611030997.html')
NE0411P = _s("Nouvelle Énergie, compte rendu de l'entretien de D. Lisnard sur BFMTV (4/11)", 'https://www.unenouvelleenergie.fr/toc-toc-on-arrive-david-lisnard-annonce-plus-de-100-000-adherents-a-nouvelle-energie-sur-bfmtv/')
_ps = _cur('retailleau', 'securite'); assert [p['text'] for p in _ps][3] == 'Peines minimales obligatoires pour agressions de policiers, gendarmes et pompiers' and len(_ps) == 4
_put('retailleau', 'securite', [_p("Créer un « délit de pillage » pour les pillages collectifs lors de manifestations"), _p("Supprimer le juge d'application des peines")] + _ps[:3])
_rep('retailleau', 'securite', " " + PP, "")
_so('retailleau', 'securite', add=[LP0511, BFM0311J], drop=['ipp.eu/wp-content/uploads/2024/03/Note_IPP_105'])
_ps = _cur('lisnard', 'securite'); assert [p['text'] for p in _ps][4] == 'Construire 20 000 places de prison' or [p['text'] for p in _ps][4] == 'Construire 20 000 places de prison', [p['text'] for p in _ps]
_put('lisnard', 'securite', [_p("Créer un délit spécifique de pillage")] + _ps[:4])
_e = _evc('lisnard', 'securite'); assert _e.count(" " + PLACES) == 1, _e
_ev('lisnard', 'securite', _e.replace(" " + PLACES, ""), drop=['senat.fr/rap/r23-037'])
_so('lisnard', 'securite', add=[NE0411P])
# (3) Retailleau, école : libellé du site
RET1000 = _s("Site de Bruno Retailleau, « 1 000 établissements publics innovants d'ici 2032 » (mise à jour du 24/09)", 'https://www.avecretailleau.fr/projet/mesure/reconstruire-la-formation-et-le-recrutement-des-maitres')
_txt('retailleau', 'ecole', 'Créer 1 000 établissements publics « libres » autonomes' if 'Créer 1 000 établissements publics « libres » autonomes' in [p['text'] for p in _cur('retailleau', 'ecole')] else 'Créer 1 000 établissements publics « libres » autonomes',
     "Créer 1 000 établissements publics « innovants » et autonomes d'ici 2032")
_so('retailleau', 'ecole', add=[RET1000])
# (4) Attal, libertés ; Lisnard, école
ATT0511 = _s("attalpresident.fr, harcèlement scolaire : réseaux sociaux et couvre-feu numérique (5/11)", 'https://attalpresident.fr/actualites/harcelement-scolaire-gabriel-attal-parole-huit-jeunes-victimes-engagement')
_ps = _cur('attal', 'libertes'); assert len(_ps) == 3
_put('attal', 'libertes', [_p("Interdire les réseaux sociaux aux moins de 15 ans ; couvre-feu numérique de 22 h à 8 h pour les 15-18 ans")] + _ps)
_so('attal', 'libertes', add=[ATT0511])
CAP2810 = _s("Capital, D. Lisnard veut des professeurs contractuels (CNews, 27/10)", 'https://www.capital.fr/votre-carriere/ca-na-plus-aucun-sens-quils-soient-fonctionnaires-david-lisnard-veut-des-profs-contractuels-1531365')
_so('lisnard', 'ecole', add=[CAP2810])

# --- review 44 : arrêts maladie de Mélenchon (08/11/2026) ; registre S234
# Programme du 6/11 (« Mettre en sécurité sociale », chapitre 1) : « Garantir le droit à l'arrêt maladie par l'indemnisation à 100 % du salaire,
# la suppression des jours de carence et l'auto-déclaration pour les arrêts de courte durée » (durée non publiée). Changement de droit nommé :
# précise (VFLIP), comme le jour de carence d'ordre public de Retailleau ; santé, 4e proposition (plafond de 5 non atteint).
LV_SECU1 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Mettre en sécurité sociale », chapitre 1", LV41 + 'mettre-en-securite-sociale/chapitre1')
_ps = _cur('melenchon', 'sante'); assert len(_ps) == 3 and _ps[2]['text'] == '« 100 % Sécu » : soins prescrits remboursés intégralement', [p['text'] for p in _ps]
_put('melenchon', 'sante', _ps + [_p("Arrêts maladie payés à 100 %, sans jour de carence ; auto-déclaration pour les arrêts courts")])
_so('melenchon', 'sante', add=[LV_SECU1])

# --- review 45 : manques des candidats, Vie quotidienne (08/11/2026)
# Audit des manques du 8/11 (chaque citation relue à la source ; pages ouvertes le 8/11). Même règle pour les 8 : au plus 5 propositions par
# thème ; quand un thème dépasse 5 : 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou à date inconnue, l'ordre
# affiché est gardé et la proposition nouvelle vient après (S106). Sous le plafond, une proposition nouvelle se place après les précises de
# 2026 déjà affichées et avant les intentions et les propositions non reconfirmées, sans réordonner les autres. Test « précis » : un changement
# de droit nommé, un chiffre, une échéance ou un niveau scolaire nommé est précis (VFLIP). Les lectures d'études (OVR, NIV) ne sont plus publiées :
# une proposition ajoutée n'en demande pas, une proposition retirée ne retire pas de lecture.
# Philippe (site de campagne, pages sans date, et questions-réponses de la réunion du 15/10) : 8 EPR supplémentaires (environnement, comme
# les 7 autres) ; 3 jours de carence pour tous (santé, comme Retailleau et Mélenchon) ; réseaux sociaux interdits aux moins de 15 ans
# (libertés, comme Attal) ; portable interdit jusqu'au lycée (école) ; suspension de l'enregistrement des demandes d'asile à Mayotte et en
# Guyane (rayonnement). Protection de l'enfance (Inspection nationale de l'enfance, imprescriptibilité ; 15/10 au plus tard) : 6e d'un thème
# plein de propositions plus récentes (22/10 à 29/10) ou à date inconnue, hors affichage (S106).
EP_CONQ = _s("Site de campagne, « Pour une France plus conquérante »", 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-conquerante')
EP_PROSP = _s("Site de campagne, « Pour une France plus prospère »", 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-prospere')
EP_QR = _s("Site de campagne, questions-réponses sur l'école (réunion du 15/10)", 'https://www.edouardphilippe.fr/questions-reponses/ecoles')
_ps = _cur('philippe', 'environnement'); assert len(_ps) == 4, [p['text'] for p in _ps]
_put('philippe', 'environnement', _ps + [_p("Lancer 8 EPR supplémentaires, en plus des 6 déjà prévus")])
_so('philippe', 'environnement', add=[EP_CONQ])
_ps = _cur('philippe', 'sante'); assert len(_ps) == 2 and not any(p['verifiable'] for p in _ps), [p['text'] for p in _ps]
_put('philippe', 'sante', [_p("3 jours de carence pour tous les arrêts maladie, dans le privé comme dans le public")] + _ps)
_so('philippe', 'sante', add=[EP_PROSP])
_ps = _cur('philippe', 'libertes'); assert [p['verifiable'] for p in _ps] == [True, True, False, False], [p['text'] for p in _ps]
_put('philippe', 'libertes', _ps[:2] + [_p("Interdire les réseaux sociaux aux moins de 15 ans : loi réécrite avec des parlementaires et des juristes, référendum si nécessaire")] + _ps[2:])
_so('philippe', 'libertes', add=[EP_QR])
_ps = _cur('philippe', 'ecole'); assert [p['verifiable'] for p in _ps] == [True, False, True, False], [p['text'] for p in _ps]
_put('philippe', 'ecole', _ps[:3] + [_p("Téléphone portable interdit à l'école primaire, au collège et au lycée : confisqué s'il est sorti, rendu aux parents")] + _ps[3:])
_so('philippe', 'ecole', add=[EP_QR])
_ps = _cur('philippe', 'rayonnement'); assert len(_ps) == 2
_put('philippe', 'rayonnement', _ps + [_p("Suspendre pour le quinquennat l'enregistrement des demandes d'asile à Mayotte et en Guyane")])
_so('philippe', 'rayonnement', add=[SURE_EP])
# Mélenchon : programme « L'Avenir en commun » (6/11), le plus récent des sources affichées. Sécurité : récépissé de contrôle d'identité ;
# santé : cannabis légalisé sous monopole d'État ; école : scolarité obligatoire à 18 ans ; libertés : droit du sol intégral (même thème que
# les propositions sur la nationalité et l'immigration des autres) ; Constituante et vote à 16 ans reconfirmés (même chapitre) ; indépendance
# de la Kanaky-Nouvelle-Calédonie au 1/01/2028 (même chapitre que les propositions institutionnelles, libertés) : 6e à date égale, hors
# affichage (S106). Économie : garantie d'emploi ; 35 heures et quota de contrats précaires ; la régularisation (intention du 17/07) sort.
# Environnement : vols de nuit, glyphosate et néonicotinoïdes, moratoire sur les ZFE ; le plan de 200 Md€ (2022, non reconfirmé, absent du
# programme : S212) sort.
LV_SECU4 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Mettre en sécurité sociale », chapitre 4", LV41 + 'mettre-en-securite-sociale/chapitre4')
LV_FUT1 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Le goût du futur », chapitre 1", LV41 + 'le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre1')
LV_FUT4 = _s("La France insoumise, « L'Avenir en commun » (6/11/2026), « Le goût du futur », chapitre 4", LV41 + 'le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre4')
_ps = _cur('melenchon', 'securite'); assert len(_ps) == 4
_put('melenchon', 'securite', _ps + [_p("Récépissé de contrôle d'identité remis par la police et la gendarmerie")])
_so('melenchon', 'securite', add=[LV_SECU4])
_ps = _cur('melenchon', 'sante'); assert len(_ps) == 4
_put('melenchon', 'sante', _ps + [_p("Légaliser le cannabis (usage médical et récréatif) sous monopole d'État de production et de vente")])
_so('melenchon', 'sante', add=[LV_FUT4])
_ps = _cur('melenchon', 'ecole'); assert len(_ps) == 3
_put('melenchon', 'ecole', _ps + [_p("Scolarité obligatoire jusqu'à 18 ans")])
_ps = _cur('melenchon', 'libertes'); assert len(_ps) == 4
_put('melenchon', 'libertes', _ps + [_p("Droit du sol intégral pour tous les enfants nés en France, rétabli sur tout le territoire")])
_so('melenchon', 'libertes', add=[LV_SECU4])
_ps = _cur('melenchon', 'economie'); assert [p['verifiable'] for p in _ps] == [True, True, True, False] and _ps[3]['text'].startswith('Régulariser'), [p['text'] for p in _ps]
_put('melenchon', 'economie', _ps[:3] + [_p("Garantie d'emploi : tout chômeur de longue durée volontaire peut être embauché au moins au SMIC dans un « secteur d'urgence »"),
     _p("Rétablir les 35 heures (heures supplémentaires majorées de 25 % puis 50 %) ; contrats précaires limités à 10 % des emplois en PME, 5 % dans les grandes entreprises")])
_so('melenchon', 'economie', add=[LV_SECU1])
_ps = _cur('melenchon', 'environnement'); assert len(_ps) == 3 and _ps[2]['old'] and _ps[2]['text'].startswith('Plan de 200'), [p['text'] for p in _ps]
_put('melenchon', 'environnement', _ps[:2] + [_p("Interdire les vols de nuit dans tous les aéroports, de 23 h à 6 h"),
     _p("Interdire immédiatement le glyphosate et les néonicotinoïdes, et l'importation de produits qui en contiennent"),
     _p("Moratoire sur les zones à faibles émissions (ZFE) dans leur conception actuelle")])
_so('melenchon', 'environnement', add=[LV_FUT1])
# Glucksmann : réforme du lycée de 2019 (plan de sortie de crise du 22/10 ; précise : réforme nommée), école ; 20 à 25 % de la PAC pour
# rémunérer les services écologiques (France 3, 5/09, citation), environnement : le thème dépasse 5, « Plans régionaux d'investissement dans
# les renouvelables » (2022, intention) sort ; ordre de la règle (2026 d'abord : « Garder le nucléaire » passe avant la loi climat de 2022).
F3_0509 = _s("France 3 Grand Est, R. Glucksmann à la foire de Châlons : la PAC et les services écologiques (5/09)", 'https://france3-regions.franceinfo.fr/grand-est/marne/chalons-en-champagne/ce-sont-des-patriotes-de-pacotille-a-la-foire-de-chalons-raphael-glucksmann-en-campagne-contre-le-rn-3412121.html')
_ps = _cur('glucksmann', 'ecole'); assert [p['verifiable'] for p in _ps] == [True, False, True, False], [p['text'] for p in _ps]
_put('glucksmann', 'ecole', _ps[:3] + [_p("Revenir sur la réforme du lycée de 2019 (réforme Blanquer)")] + _ps[3:])
_so('glucksmann', 'ecole', add=[GPLAN_S])
_ps = {p['text']: p for p in _cur('glucksmann', 'environnement')}; assert len(_ps) == 5
_put('glucksmann', 'environnement', [_ps["Leasing social : 1 million de voitures électriques à 100 €/mois"],
     _ps["Encadrer les marges de raffinage et de distribution des carburants pour baisser de 20 centimes le prix à la pompe"],
     _p("Consacrer 20 à 25 % de la nouvelle PAC à rémunérer les services écologiques des agriculteurs (haies, friches)"),
     _ps["Garder le nucléaire, construire de nouvelles unités"], _ps["Loi climat : −90 % d'émissions en 2040"]])
_so('glucksmann', 'environnement', add=[F3_0509])
# Lisnard (Nouvelle Énergie : programme et pages qui citent le candidat) : provinces à la place des départements et des régions (libertés) ;
# ZFE supprimées par la loi (environnement, comme la mesure du même type de Mélenchon) ; Sécurité sociale mise en concurrence (santé) ;
# écart d'au moins 500 € entre travail et assistance (économie, avant l'intention). « Supprimer Parcoursup » : programme « Santé » de
# Nouvelle Énergie (2026), source la plus récente sur ce point (S116 ne relevait pas de proposition de remplacement par l'orientation) :
# précise, école, à la place de l'intention « Revenir sur le collège unique » (27/10), qui sort (S106). Expulsion des délinquants des HLM
# (25/05) : 6e d'un thème plein de propositions plus récentes, hors affichage (S106). France 2 : « envisager la privatisation » (paraphrase du
# parti, mai 2026) = intention, 6e du thème libertés, hors affichage (S106) ; même règle que la privatisation de l'audiovisuel public de Le Pen
# (précise : ligne du contre-budget, affichée) ; Retailleau et Zemmour : lignes d'économies sur l'audiovisuel public, sans changement de statut
# publié, rien en Vie quotidienne.
NE_PROV = _s("Nouvelle Énergie, « Quel candidat veut remplacer les départements et les régions ? » (meeting de Saint-Raphaël, 3/07)", 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-remplacer-les-departements-et-les-regions/')
NE_ZFE = _s("Nouvelle Énergie, « Quel candidat veut supprimer les zones à faibles émissions ? » (publication du candidat, 21/05)", 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-supprimer-les-zones-a-faibles-emissions-zfe/')
NE_SECU = _s("Nouvelle Énergie, « David Lisnard veut-il supprimer la Sécurité sociale ? » (discours de La Gagne, 29/08)", 'https://www.unenouvelleenergie.fr/questions/david-lisnard-veut-il-supprimer-la-securite-sociale/')
NE_SANTE = _s("Nouvelle Énergie, programme « Santé »", 'https://www.unenouvelleenergie.fr/notre-programme/sante/')
NE_500 = _s("Nouvelle Énergie, « Quel candidat veut regrouper les aides sociales en une allocation unique ? » (meeting de Benfeld, 25/09)", 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-regrouper-les-aides-sociales-en-une-allocation-unique/')
_ps = _cur('lisnard', 'libertes'); assert len(_ps) == 4
_put('lisnard', 'libertes', _ps + [_p("Créer des provinces à la place des départements et des régions")])
_so('lisnard', 'libertes', add=[NE_PROV])
_ps = _cur('lisnard', 'environnement'); assert len(_ps) == 3
_put('lisnard', 'environnement', _ps + [_p("Supprimer les zones à faibles émissions (ZFE) par une loi")])
_so('lisnard', 'environnement', add=[NE_ZFE])
_ps = _cur('lisnard', 'sante'); assert len(_ps) == 3
_put('lisnard', 'sante', _ps + [_p("Mettre la Sécurité sociale en concurrence, sur le modèle des Pays-Bas : panier de soins obligatoire, libre choix de l'organisme")])
_so('lisnard', 'sante', add=[NE_SECU])
_ps = _cur('lisnard', 'ecole'); assert len(_ps) == 5 and _ps[4]['text'] == 'Revenir sur le collège unique et repenser l\'orientation' and not _ps[4]['verifiable'], [p['text'] for p in _ps]
_put('lisnard', 'ecole', _ps[:4] + [_p("Supprimer Parcoursup")])
_so('lisnard', 'ecole', add=[NE_SANTE])
_ps = _cur('lisnard', 'economie'); assert [p['verifiable'] for p in _ps] == [True, True, True, False], [p['text'] for p in _ps]
_put('lisnard', 'economie', _ps[:3] + [_p("Garantir qu'un salarié à temps plein gagne au moins 500 € de plus que le revenu d'assistance le plus élevé")] + _ps[3:])
_so('lisnard', 'economie', add=[NE_500])
# Attal (site de campagne) : imprescriptibilité des crimes sur mineurs (sécurité ; même formulation que celle de Philippe, hors affichage
# chez lui, S106) ; dépistage de l'addiction aux écrans (santé, page du 5/11) ; plan « Messmer II » et plan Eau (environnement : le thème
# dépasse 5, l'intention « stabilité des prix de l'électricité » sort) ; droit à la climatisation (logement, intention) ; refus de l'accord
# UE-Mercosur en l'état, clauses miroirs (rayonnement, même type que Lisnard). Familles monoparentales (28/08) : 6e d'un thème plein de
# propositions plus récentes ou à date inconnue, hors affichage (S106).
AT_IMPR = _s("attalpresident.fr, imprescriptibilité des crimes sexuels sur mineurs (12/06)", 'https://attalpresident.fr/programme/mesures/imprescriptibilite-crimes-sexuels-mineurs')
AT_MESS = _s("attalpresident.fr, plan « Messmer II » (23/09)", 'https://attalpresident.fr/programme/mesures/plan-messmer-2')
AT_EAU = _s("attalpresident.fr, réparer les 500 réseaux d'eau qui fuient le plus (10/08)", 'https://attalpresident.fr/programme/mesures/reparer-cinq-cents-reseaux-eau')
AT_CLIM = _s("attalpresident.fr, droit à la climatisation (25/06)", 'https://attalpresident.fr/programme/mesures/droit-a-la-climatisation')
AT_MERC = _s("attalpresident.fr, refuser le traité Mercosur (4/06)", 'https://attalpresident.fr/programme/mesures/refuser-mercosur')
_ps = _cur('attal', 'securite'); assert len(_ps) == 4
_put('attal', 'securite', _ps + [_p("Rendre imprescriptibles les crimes commis sur des mineurs, à commencer par les crimes sexuels")])
_so('attal', 'securite', add=[AT_IMPR])
_ps = _cur('attal', 'sante'); assert [p['verifiable'] for p in _ps] == [True, False, False, False], [p['text'] for p in _ps]
_put('attal', 'sante', _ps[:1] + [_p("Dépister l'addiction aux écrans à l'entrée en sixième et en seconde ; applications en noir et blanc après 30 minutes d'utilisation")] + _ps[1:])
_so('attal', 'sante', add=[ATT0511])
_ps = _cur('attal', 'environnement'); assert [p['verifiable'] for p in _ps] == [True, True, True, False] and _ps[3]['text'].startswith('Garantir la stabilité'), [p['text'] for p in _ps]
_put('attal', 'environnement', _ps[:3] + [_p("Plan « Messmer II » : énergies fossiles de près de 60 % à 40 % de la consommation en 2030, puis 30 % en 2035"),
     _p("Réparer les 500 réseaux d'eau qui fuient le plus : 1 000 milliards de litres économisés par an d'ici 2035")])
_so('attal', 'environnement', add=[AT_MESS, AT_EAU])
_ps = _cur('attal', 'logement'); assert len(_ps) == 2
_put('attal', 'logement', _ps + [_p("« Droit à la climatisation » : lever les blocages des copropriétés et alléger les contraintes des Architectes des Bâtiments de France", False)])
_so('attal', 'logement', add=[AT_CLIM])
_ps = _cur('attal', 'rayonnement'); assert len(_ps) == 2
_put('attal', 'rayonnement', _ps + [_p("Refuser l'accord UE-Mercosur en l'état ; clauses miroirs dans tous les accords commerciaux")])
_so('attal', 'rayonnement', add=[AT_MERC])
# Retailleau (site de campagne, pages de septembre ; communiqué signé du 31/07) : principe de précaution remplacé par un principe de
# responsabilité (environnement, 5e, comme Lisnard) ; centres de retour dans des pays tiers (rayonnement ; « Si les Français m'élisent ») ; la
# suspension de la libre circulation avec l'Espagne, demandée au Gouvernement en place (outil existant du code Schengen), n'est pas une
# proposition de programme (règle S134). Hors affichage (S106), thèmes pleins
# de propositions plus récentes ou à date égale (ordre affiché gardé) : néonicotinoïdes (environnement, 6e) ; castration chimique obligatoire
# (10/06, sécurité) ; squats, vente de pavillons HLM, Action Logement (logement) ; seuil de 50 salariés porté à 100 (économie) ; « pas d'IA
# avant le lycée » (livret école de LR du 3/09, texte écrit : précise ; remplace « avant le collège », CNews 8/09), école.
R_PREC = _s("avecretailleau.fr, mesure 01.11 « Supprimer le principe de précaution par référendum »", 'https://www.avecretailleau.fr/projet/mesure/suppression-du-principe-de-precaution-inscrit-dans-la')
R_RET = _s("Les Républicains, communiqué de B. Retailleau sur l'immigration en Europe (31/07)", 'https://republicains.fr/wp-content/uploads/2026/08/CP_BR_31_07_26.pdf')
_ps = _cur('retailleau', 'environnement'); assert len(_ps) == 4
_put('retailleau', 'environnement', _ps + [_p("Supprimer le principe de précaution de la Charte de l'environnement, remplacé par un principe de responsabilité et d'innovation, par référendum")])
_so('retailleau', 'environnement', add=[R_PREC])
_ps = _cur('retailleau', 'rayonnement'); assert len(_ps) == 1
_put('retailleau', 'rayonnement', _ps + [_p("Créer des centres de retour dans des pays tiers pour les étrangers en situation irrégulière, comme le permet le règlement européen sur le retour")])
_so('retailleau', 'rayonnement', add=[R_RET])
# Zemmour : voile et kippa interdits dans l'espace public (BFMTV, 17/09 ; libertés, comme les propositions sur le voile de Le Pen et Lisnard) ;
# abrogation de la loi sur l'aide à mourir (franceinfo, 17/07 ; libertés : droit nommé, le droit à l'aide à mourir, comme les autres droits
# du thème) ; école : CAP dès la 4e, plus d'heures de français et de maths (CNews, 13/10 ; intention), avant les propositions de 2022, dont
# « Interdire toute propagande idéologique à l'école » (2022, intention) sort (S106) ; économie : « des robots à la place des immigrés »
# (CNews, 18/09 ; intention), avant les propositions de 2022.
BFM_Z1709 = _s("BFMTV, entretien d'É. Zemmour : voile et kippa dans l'espace public (17/09)", 'https://www.bfmtv.com/politique/elections/presidentielle/presidentielle-immigration-voile-marine-le-pen-ce-qu-il-faut-retenir-de-l-interview-d-eric-zemmour-sur-bfmtv_AV-202609170966.html')
FI_FDV = _s("franceinfo, les candidats hostiles à la loi sur la fin de vie (17/07)", 'https://www.franceinfo.fr/societe/euthanasie/presidentielle-2027-les-candidats-hostiles-a-la-loi-sur-la-fin-de-vie-vont-ils-promettre-de-l-abroger_8108582.html')
CN_ROB = _s("CNews, « des robots à la place des immigrés » (18/09)", 'https://www.cnews.fr/france/2026-09-18/des-robots-la-place-des-immigres-la-proposition-choc-deric-zemmour-pour-reduire')
_ps = _cur('zemmour', 'libertes'); assert len(_ps) == 2 and all(p['old'] for p in _ps)
_put('zemmour', 'libertes', [_p("Interdire le voile et la kippa dans l'espace public"), _p("Abroger la loi sur l'aide à mourir de 2026")] + _ps)
_so('zemmour', 'libertes', add=[BFM_Z1709, FI_FDV])
_ps = _cur('zemmour', 'ecole'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False), (True, False), (False, False), (True, True), (False, True)], [p['text'] for p in _ps]
_put('zemmour', 'ecole', _ps[:3] + [_p("Plus d'heures de français et de mathématiques ; orientation vers le CAP dès la quatrième", False)] + _ps[3:4])
_ps = _cur('zemmour', 'economie'); assert [p['old'] for p in _ps] == [False, True, True, True], [p['text'] for p in _ps]
_put('zemmour', 'economie', _ps[:1] + [_p("Remplacer par des robots et l'IA des emplois occupés par des immigrés, aide aux personnes âgées comprise", False)] + _ps[1:])
_so('zemmour', 'economie', add=[CN_ROB])
# Le Pen : priorité d'accès au logement étudiant pour les jeunes Français (pétition du RN, septembre 2026), dans la proposition de priorité
# nationale (même mesure) ; privatisation de l'audiovisuel public (contre-budget du groupe RN, 13/10 ; libertés, avant la proposition de 2022) ;
# une rupture conventionnelle tous les 10 ans (contre-budget, 13/10 ; économie) : le thème dépasse 5, la règle d'or par référendum (tribune
# du 1/10, la plus ancienne ; fiche « règle d'or » inchangée) sort (S106).
RN_LOG = _s("Rassemblement national, pétition « Logement : avec Marine Le Pen, appliquons la priorité nationale » (septembre)", 'https://rassemblementnational.fr/petition/logement-avec-marine-le-pen-appliquons-la-priorite-nationale')
_txt('le-pen', 'logement', 'Priorité nationale : HLM et APL réservés aux Français', "Priorité nationale : HLM et APL réservés aux Français ; priorité d'accès au logement étudiant pour les jeunes Français")
_so('le-pen', 'logement', add=[RN_LOG])
_ps = _cur('le-pen', 'libertes'); assert [p['old'] for p in _ps] == [False, False, False, True]
_put('le-pen', 'libertes', _ps[:3] + [_p("Baisser la dotation de l'audiovisuel public, puis le privatiser, hors franceinfo, Arte et outre-mer notamment")] + _ps[3:])
_so('le-pen', 'libertes', add=[CB_RN])
_ps = _cur('le-pen', 'economie'); assert len(_ps) == 5 and _ps[3]['text'].startswith("Règle d'or"), [p['text'] for p in _ps]
_put('le-pen', 'economie', _ps[:3] + _ps[4:] + [_p("Limiter à une rupture conventionnelle tous les 10 ans")])
_so('le-pen', 'economie', add=[CB_RN])

# --- review 46 : revue du 11/11 (11/11/2026) ; registre S274 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou à
# date inconnue, ordre affiché gardé, S106). Sources ouvertes le 11/11.
# Zemmour : site de campagne (ericzemmour.fr, « Nos priorités pour les Français », page de 2026 : règle de reconfirmation, comme les fiches) :
# « Prélèvements des amendes sur les salaires et les aides sociales, construction de 100 000 places de prison en 24 mois ». Amendes : précise
# (mécanisme de recouvrement nommé, même test que « y compris sur leurs allocations » des casseurs) ; places de prison : l'échéance publiée
# (24 mois) précise la proposition affichée. Les deux, les plus récentes, entrent en tête ; le thème dépasse 5 : « Expulser les détenus
# étrangers » (Public Sénat, 18/09, la plus ancienne) sort de l'affichage (S106 ; la dépêche de l'AFP du 10/11 qui la redit n'est lue que sur un
# portail de reprise : registre).
# Glucksmann : livret « Révolution écologique » (glucks2027.fr, site de campagne, 9/11) : « République écologique » à l'article 1er de la
# Constitution (libertés, précise : article nommé ; 4 → 5, après les précises de 2026) ; leasing social : échéance publiée (« sur 5 ans »).
# Régularisation des travailleurs sans papiers : reconfirmée par LCP (9/11), qui cite la vidéo du candidat publiée sur ses réseaux fin octobre
# 2026 et écrit que la mesure est « reprise par Raphaël Glucksmann dans son programme de campagne ».
OFFICIEL['zemmour'] += ('ericzemmour.fr',)
OFFICIEL['glucksmann'] += ('glucks2027.fr',)
Z_PRIO = _s("Site de campagne d'Éric Zemmour, « Nos priorités pour les Français » (2026)", 'https://www.ericzemmour.fr/priorites')
G_LIVRET = _s("R. Glucksmann et Y. Jadot, livret « Révolution écologique, les premiers 100 jours » (9/11)", 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf')
LCP0911 = _s("LCP, proposition de loi de régularisation des travailleurs sans papiers, « reprise par Raphaël Glucksmann dans son programme » (9/11)", 'https://lcp.fr/actualites/il-faut-sortir-de-l-hypocrisie-les-deputes-ps-defendent-un-texte-pour-regulariser-300000')
_ps = {p['text']: p for p in _cur('zemmour', 'securite')}
assert list(_ps) == ["Rétablir les peines planchers, supprimer le juge de l'application des peines", 'Construire très vite 100 000 places de prison',
    "Faire payer les dégâts aux casseurs et à leurs parents, y compris sur leurs allocations ; rétablir la loi anticasseurs de 1970",
    'Déchéance de nationalité puis départ des binationaux auteurs des violences', 'Expulser les détenus étrangers, estimés à 25 % de la population carcérale'], list(_ps)
_put('zemmour', 'securite', [_p("Prélever les amendes sur les salaires et les aides sociales"), _p("Construire 100 000 places de prison en 24 mois"),
     _ps["Rétablir les peines planchers, supprimer le juge de l'application des peines"],
     _ps["Faire payer les dégâts aux casseurs et à leurs parents, y compris sur leurs allocations ; rétablir la loi anticasseurs de 1970"],
     _ps['Déchéance de nationalité puis départ des binationaux auteurs des violences']])
_so('zemmour', 'securite', add=[Z_PRIO])
_ps = _cur('glucksmann', 'libertes'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False), (True, False), (True, True), (True, True)], [p['text'] for p in _ps]
_put('glucksmann', 'libertes', _ps[:2] + [_p("Inscrire la « République écologique » à l'article 1er de la Constitution")] + _ps[2:])
_so('glucksmann', 'libertes', add=[G_LIVRET])
_txt('glucksmann', 'environnement', "Leasing social : 1 million de voitures électriques à 100 €/mois", "Leasing social : 1 million de voitures électriques sur 5 ans, à 100 €/mois sans apport")
_so('glucksmann', 'environnement', add=[G_LIVRET])
_so('glucksmann', 'economie', add=[LCP0911])

# --- review 48 : revue du 12/11 (12/11/2026) ; registre S106, S280 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé, S106). Une proposition nouvelle se place après les précises de 2026 déjà affichées, sans réordonner
# les autres ; au-delà de 5, sort celle que la règle classe dernière (même forme que les remplacements du 8/11 chez Lisnard et Le Pen).
# Test « précis » : un changement de droit nommé, un chiffre ou un ordre de grandeur publié, une échéance ou un niveau scolaire nommé ;
# l'expulsion d'une catégorie nommée d'étrangers est précise, comme les propositions d'expulsion déjà affichées. Sources ouvertes le 12/11.
# Zemmour, JT de 20 h de TF1 (10/11), transcription de l'entretien publiée par TF1 Info et direct de TF1 Info (média reconnu) :
#  - libertés (nationalité, même thème que le droit du sol de Mélenchon) : fin du droit du sol par « un référendum sur la politique
#    migratoire » (précise : droit nommé) ; 4 → 5, après les précises de 2026 ;
#  - rayonnement (entrées d'étrangers, même thème que les visas et l'asile de Philippe et Retailleau) : étudiants étrangers réduits « à
#    quelques milliers seulement », par le même référendum (précise : ordre de grandeur publié et voie nommée) ; 2 → 3, en tête (2026) ;
#  - sécurité : « les prisonniers, les délinquants, les criminels étrangers, je les renvoie » (S280 : publié par TF1 Info) ; 6e proposition
#    du thème, toutes de 2026 et précises : sort la moins récente, « Déchéance de nationalité puis départ des binationaux auteurs des
#    violences » (18/10 ; S106).
#  « Loi liberticide » que le candidat abolirait (loi non nommée) : registre, rien d'affiché.
# Attal, franceinfo (« Nos services publics », 12/11) :
#  - école : fermeture des filières professionnelles à faible insertion, ouverture dans les métiers qui recrutent, « classes passerelles »
#    entre primaire et collège et entre collège et lycée (précise : niveaux scolaires nommés) ; 6e du thème : sort l'intention « Réformer
#    Parcoursup » (S106) ; entre aussi au quiz (proposition d'école précise et reconfirmée) ;
#  - sécurité : suppression des remises de peine automatiques (même formulation que « Supprimer les remises de peine » de Le Pen) et
#    réécriture du code de procédure pénale en 100 jours (précise : échéance) ; 6e du thème, toutes de 2026 et précises : sort la moins
#    récente, l'imprescriptibilité des crimes sur mineurs (12/06 ; S106, comme chez Philippe).
MEDIAS += ('tf1info.fr',)
TF1_LIVE = _s("TF1 Info, direct du JT de 20 h : É. Zemmour candidat (10/11)", 'https://www.tf1info.fr/politique/elections/presidentielle/en-direct-presidentielle-2027-eric-zemmour-invite-du-jt-de-20h-ce-mardi-2475074.html')
TF1_VID = _s("TF1 Info, JT de 20 h du 10/11, transcription de l'entretien d'É. Zemmour", 'https://www.tf1info.fr/politique/videos/video-presidentielle-2027-eric-zemmour-officialise-sa-candidature-au-20h-de-tf1-4341-2475122.html')
FI_NSP = _s("franceinfo, « Nos services publics », entretien de G. Attal (12/11)", 'https://www.franceinfo.fr/elections/presidentielle/direct-presidentielle-2027-education-sante-transports-suivez-les-interviews-de-huit-candidats-dans-le-cadre-de-l-operation-nos-services-publics_8276135.html')
_ps = _cur('zemmour', 'securite')
assert [p['text'] for p in _ps] == ["Prélever les amendes sur les salaires et les aides sociales", "Construire 100 000 places de prison en 24 mois",
    "Rétablir les peines planchers, supprimer le juge de l'application des peines",
    "Faire payer les dégâts aux casseurs et à leurs parents, y compris sur leurs allocations ; rétablir la loi anticasseurs de 1970",
    'Déchéance de nationalité puis départ des binationaux auteurs des violences'], [p['text'] for p in _ps]
_put('zemmour', 'securite', _ps[:4] + [_p("Renvoyer les prisonniers, délinquants et criminels étrangers")])
_so('zemmour', 'securite', add=[TF1_LIVE, TF1_VID])
_ps = _cur('zemmour', 'libertes'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False), (True, False), (True, True), (True, True)], [p['text'] for p in _ps]
_put('zemmour', 'libertes', _ps[:2] + [_p("Supprimer le droit du sol, par référendum sur la politique migratoire")] + _ps[2:])
_so('zemmour', 'libertes', add=[TF1_VID])
_ps = _cur('zemmour', 'rayonnement'); assert [p['old'] for p in _ps] == [True, True], [p['text'] for p in _ps]
_put('zemmour', 'rayonnement', [_p("Réduire à « quelques milliers » le nombre d'étudiants étrangers, par référendum sur la politique migratoire")] + _ps)
_so('zemmour', 'rayonnement', add=[TF1_VID])
_ps = _cur('attal', 'ecole'); assert [p['verifiable'] for p in _ps] == [True, True, True, True, False] and _ps[4]['text'].startswith('Réformer Parcoursup'), [p['text'] for p in _ps]
_put('attal', 'ecole', _ps[:4] + [_p("Fermer les filières professionnelles à faible insertion dans l'emploi, en ouvrir dans les métiers qui recrutent ; « classes passerelles » entre primaire et collège et entre collège et lycée")])
_so('attal', 'ecole', add=[FI_NSP])
_ps = _cur('attal', 'securite'); assert len(_ps) == 5 and _ps[4]['text'].startswith('Rendre imprescriptibles'), [p['text'] for p in _ps]
_put('attal', 'securite', _ps[:4] + [_p("Supprimer les remises de peine automatiques ; réécrire le code de procédure pénale en 100 jours")])
_so('attal', 'securite', add=[FI_NSP])

# --- review 49 : revue du 13/11 (13/11/2026) ; registre S106, S268, S280, S297 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé ; une proposition nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle
# que la règle classe dernière, S106). Même test « précis » (changement de droit nommé, chiffre, échéance ou niveau scolaire nommé). Sources
# ouvertes le 13/11.
# Philippe : site refait le 12/11 ; les pages /priorites/… (301 vers /programme) sont remplacées, proposition par proposition, par la page
# thématique datée du 12/11 qui dit la même chose (une page mise à jour n'est pas une nouvelle annonce : dates inchangées). Textes ajustés à la
# page : orientation « dès la 5e » (précise : niveau scolaire nommé, entre aussi au quiz) ; « Canadairs » construits en France, sans échéance
# (intention) ; santé : « mieux dépenser », sans diminuer les dépenses (intention). Page d'actualité des émeutes (404) : non affichée depuis le
# 29/10, retirée des sources. Entretien franceinfo du 12/11 :
#  - sécurité : suppression du juge d'application des peines (même texte que Retailleau et Attal ; écrite aussi sur la page Justice) ; 6e d'un
#    thème de précises de 2026 : sort la moins récente, la reconnaissance faciale contre les casseurs (Journal du Net, 22/10) ;
#  - libertés : magistrats interdits de se syndiquer et recrutés aussi hors de l'ENM (précise : statut de la magistrature) ; après les précises,
#    l'intention la dernière dans l'ordre affiché (dates inconnues) sort : « Combattre l'islamisme… » (S106).
# Zemmour, entretien franceinfo du 12/11 (article) et direct de RTL :
#  - sécurité : « accumulation des peines » au lieu de la confusion des peines (précise : règle pénale nommée) ; sort la moins récente, les
#    casseurs et la loi anticasseurs (25/10) ; magistrats « responsables de leurs actes » (intention, thème plein de précises : S106) ;
#  - santé : numerus clausus supprimé, sélection par examen et non par concours (précise ; 2026, en tête ; entre au quiz) ;
#  - école : fin du collège unique et orientation vers l'enseignement professionnel à partir de la 4e (précise, aussi sur le site de campagne) :
#    version précise de « orientation vers le CAP dès la quatrième », retirée de l'intention qui la portait (« Plus d'heures de français et de
#    mathématiques » reste) ; « Classes de niveau au collège » (2022, non reconfirmée) sort ; entre au quiz.
# Retailleau, livret « Reprendre le contrôle de l'immigration » et pages de mesures (site, 12/11), toutes précises :
#  - rayonnement (entrées et séjour des étrangers, 2 → 5) : étudiants étrangers divisés par deux ; regroupement familial après deux ans et titre
#    salarié retiré après un an de chômage ; titre de séjour doublé, naturalisation taxée 1 000 €, réexamens d'asile payants ;
#  - libertés (nationalité, comme le droit du sol) : naturalisation après dix ans de résidence, fin de la nationalité par mariage ; sort la moins
#    récente des précises : les trois propositions de Public Sénat (3/09) sont les plus anciennes (droit à la sécurité et laïcité : pages du
#    11/09), à égalité la dernière affichée, « Surmonter une censure du Conseil constitutionnel » (S106). Résidence effective de neuf mois et
#    quinze ans de cotisation des retraités installés à l'étranger : thème économie plein de précises plus anciennes ou à égalité : S106.
# Attal : suppression du juge d'application des peines citée par l'article de franceinfo du 12/11 (S297) : source ajoutée.
# Glucksmann, franceinfo (12/11) : budget de l'audiovisuel public garanti sur cinq ans (précise : durée) ; publicité microciblée interdite sur
#  les plateformes et réseau social européen (précise : interdiction nommée ; même phrase) ; libertés : les deux propositions de 2025 non
#  reconfirmées (proportionnelle, 49.3) sortent. École : moratoire sur les fermetures d'écoles rurales sans concertation (intention, 12/11) ;
#  sort l'intention la moins récente, « Baisser le nombre d'élèves par classe en primaire ».
# Lisnard, compte rendu de Nouvelle Énergie (13/11) : notes chiffrées, évaluations en CM2, 6e et 3e, philosophie dès le primaire (précise :
#  niveaux scolaires nommés) ; le même compte rendu redit le chèque-éducation, les contractuels et la fin de la carte scolaire ; sort la dernière
#  dans l'ordre affiché des propositions de date inconnue, « Supprimer Parcoursup » (S106) ; entre au quiz à sa place.
EPPL = 'https://www.edouardphilippe.fr/programme/'
EPT = {'justice': 'Justice', 'securite': 'Sécurité', 'immigration': 'Immigration', 'travail': 'Travail et salaires', 'entreprises': 'Entreprises et industrie',
       'comptes-publics': 'Finances publiques', 'ecole': 'École', 'famille': 'Famille', 'adaptation-climatique': 'Adaptation climatique', 'energie': 'Énergie'}
EPx = {p: _s("Site de campagne d'Édouard Philippe, programme « " + t + " » (12/11)", EPPL + p) for p, t in EPT.items()}
FI_PH = _s("franceinfo, « Nos services publics », entretien d'É. Philippe (12/11)", 'https://www.franceinfo.fr/elections/presidentielle-2027-la-possibilite-de-se-syndiquer-doit-etre-interdite-dans-la-magistrature-estime-edouard-philippe_8279816.html')
FI_ZE = _s("franceinfo, « Nos services publics », entretien d'É. Zemmour (12/11)", 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-eric-zemmour-souhaite-supprimer-800-000-postes-dans-la-fonction-publique_8279303.html')
RTL_NSP = _s("RTL, direct du « grand oral » des candidats sur les services publics (12/11)", 'https://www.rtl.fr/actu/politique/en-direct-presidentielle-2027-suivez-le-grand-oral-de-huit-candidats-sur-leurs-propositions-pour-les-services-publics-7900695336')
R_LIV = _s("avecretailleau.fr, livret « Reprendre le contrôle de l'immigration » (12/11)", "https://www.avecretailleau.fr/api/media/file/LR_Reprendre%20le%20contro%CC%82le%20de%20l'immigration%20v111126-3.pdf")
R127 = _s("avecretailleau.fr, mesure « Réduire l'immigration étudiante » (12/11)", 'https://www.avecretailleau.fr/projet/mesure/n-accueillir-que-les-etudiants-dont-la-france-a-besoin')
R132 = _s("avecretailleau.fr, mesure « Faire payer aux étrangers le coût de leur venue » (12/11)", 'https://www.avecretailleau.fr/projet/mesure/faire-payer-aux-etrangers-les-couts-de-la-politique-d')
FI_AT = _s("franceinfo, « Nos services publics », entretien de G. Attal (article, 12/11)", 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-le-candidat-renaissance-gabriel-attal-promet-qu-il-n-y-aura-pas-de-poste-supprime-dans-l-education-nationale-s-il-est-elu_8278985.html')
FI_GL = _s("franceinfo, « Nos services publics », entretien de R. Glucksmann (12/11)", 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-2027-je-ne-veux-pas-d-une-societe-ou-les-grands-medias-sont-controles-par-quelques-oligarques-assure-raphael-glucksmann_8279636.html')
NE_DEST = _s("Nouvelle Énergie, D. Lisnard dans le podcast « Destinée » (compte rendu du 13/11)", 'https://www.unenouvelleenergie.fr/david-lisnard-dans-le-podcast-destinee-faire-de-la-france-une-superpuissance-educative/')
JAP = "Supprimer le juge d'application des peines"
# Philippe
_PHD = ['edouardphilippe.fr/priorites/', 'edouard-philippe-reagit-aux-emeutes']
_ps = _cur('philippe', 'securite'); assert _ps[4]['text'] == "Autoriser la reconnaissance faciale et des techniques de marquage pour identifier les casseurs" and all(p['verifiable'] and not p['old'] for p in _ps)
_put('philippe', 'securite', _ps[:4] + [_p(JAP)])
_so('philippe', 'securite', drop=_PHD, add=[EPx['justice'], FI_PH])
_so('philippe', 'sante', drop=_PHD, add=[EPx['travail'], EPx['comptes-publics']])
_txt('philippe', 'sante', 'Stabiliser les dépenses de santé en misant sur la prévention', "Mieux dépenser en santé, sans diminuer les dépenses, en misant sur la prévention", v=False)
_txt('philippe', 'ecole', "Refonder l'orientation en fin de collège et au lycée", "Refonder l'orientation dès la 5e : temps en classe pour découvrir les études et les métiers, un tuteur pour chaque élève", v=True)
_so('philippe', 'ecole', drop=_PHD, add=[EPx['ecole']])
_txt('philippe', 'environnement', 'Produire un « Canadair français » durant le quinquennat', "Construire en France des « Canadairs » contre les incendies", v=False)
_so('philippe', 'environnement', drop=_PHD, add=[EPx['adaptation-climatique'], EPx['energie']])
_so('philippe', 'logement', drop=_PHD, add=[EPx['famille']])
_ps = _cur('philippe', 'libertes'); assert [p['verifiable'] for p in _ps] == [True, True, True, False, False] and _ps[4]['text'].startswith("Combattre l'islamisme"), [p['text'] for p in _ps]
_put('philippe', 'libertes', _ps[:3] + [_p("Interdire aux magistrats de se syndiquer ; les recruter aussi hors de l'École nationale de la magistrature")] + _ps[3:4])
_so('philippe', 'libertes', drop=_PHD, add=[EPx['justice'], FI_PH])
_so('philippe', 'economie', drop=_PHD, add=[EPx['travail'], EPx['comptes-publics'], EPx['entreprises'], EPx['immigration']])
_so('philippe', 'rayonnement', drop=_PHD, add=[EPx['immigration']])
# Zemmour
_ps = _cur('zemmour', 'securite'); assert _ps[3]['text'].startswith('Faire payer les dégâts aux casseurs'), [p['text'] for p in _ps]
_put('zemmour', 'securite', _ps[:3] + _ps[4:] + [_p("Cumuler les peines au lieu de les confondre (« accumulation des peines »)")])
_so('zemmour', 'securite', add=[FI_ZE])
_ps = _cur('zemmour', 'sante'); assert all(p['old'] for p in _ps) and len(_ps) == 3
_put('zemmour', 'sante', [_p("Supprimer le numerus clausus : sélection des étudiants en médecine par un examen, non plus par un concours")] + _ps)
_so('zemmour', 'sante', add=[RTL_NSP])
_ps = _cur('zemmour', 'ecole'); assert [p['text'] for p in _ps][3:] == ["Plus d'heures de français et de mathématiques ; orientation vers le CAP dès la quatrième", 'Classes de niveau au collège'] and _ps[4]['old'], [p['text'] for p in _ps]
_put('zemmour', 'ecole', _ps[:2] + [_p("Supprimer le collège unique : orientation vers l'enseignement professionnel à partir de la 4e")] + [_ps[2], dict(_ps[3], text="Plus d'heures de français et de mathématiques")])
_so('zemmour', 'ecole', add=[FI_ZE, Z_PRIO])
# Retailleau
_ps = _cur('retailleau', 'rayonnement'); assert len(_ps) == 2
_put('retailleau', 'rayonnement', _ps + [_p("Diviser par deux le flux d'étudiants étrangers ; droits d'inscription relevés"),
     _p("Regroupement familial après deux ans de présence, contre 18 mois ; titre de séjour salarié retiré après un an de chômage, sauf motif légitime"),
     _p("Doubler le prix du titre de séjour (350 € aujourd'hui), taxe de naturalisation portée à 1 000 € ; réexamens de demande d'asile payants")])
_so('retailleau', 'rayonnement', add=[R127, R_LIV, R132])
_ps = _cur('retailleau', 'libertes'); assert _ps[2]['text'] == 'Surmonter une censure du Conseil constitutionnel par référendum ou Congrès' and len(_ps) == 5
_put('retailleau', 'libertes', _ps[:2] + _ps[3:] + [_p("Naturalisation après dix ans de résidence, contre cinq ; fin de l'acquisition de la nationalité par le mariage")])
_so('retailleau', 'libertes', add=[R_LIV])
# Attal
_so('attal', 'securite', add=[FI_AT])
# Glucksmann
_ps = _cur('glucksmann', 'libertes'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False), (True, False), (True, False), (True, True), (True, True)], [p['text'] for p in _ps]
_put('glucksmann', 'libertes', _ps[:3] + [_p("Garantir le budget de l'audiovisuel public sur cinq ans"), _p("Interdire la publicité microciblée sur les plateformes ; créer un réseau social européen")])
_so('glucksmann', 'libertes', add=[FI_GL])
_ps = _cur('glucksmann', 'ecole'); assert _ps[4]['text'] == "Baisser le nombre d'élèves par classe en primaire" and not _ps[4]['verifiable'], [p['text'] for p in _ps]
_put('glucksmann', 'ecole', _ps[:4] + [_p("Moratoire sur les fermetures d'écoles en milieu rural décidées sans concertation", False)])
_so('glucksmann', 'ecole', add=[FI_GL, dict(FI_NSP, label="franceinfo, direct « Nos services publics » : moratoire sur les fermetures d'écoles rurales (12/11)")])
# Lisnard
_ps = _cur('lisnard', 'ecole'); assert _ps[4]['text'] == 'Supprimer Parcoursup' and len(_ps) == 5
_put('lisnard', 'ecole', _ps[:4] + [_p("Rétablir les notes chiffrées ; évaluations en CM2, en 6e et en 3e ; philosophie dès l'école primaire")])
_so('lisnard', 'ecole', add=[NE_DEST])

# --- review 50 : revue du 14/11 (14/11/2026) ; registre S106, S282 (résolu), S304 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé ; une proposition nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle
# que la règle classe dernière, S106). Même test « précis » (changement de droit nommé, instrument nommé et ce qui y change, chiffre, durée,
# échéance ou niveau scolaire nommé). Sources ouvertes le 14/11.
# Positions sur l'Ukraine (rayonnement), même règle pour les trois candidats dont une source qui parle pour eux la porte en 2026 :
#  - Le Pen (franceinfo avec l'AFP, 13/11, qui la cite) : aide financière « maintenue durant six mois » après l'élection, puis « cesserait »
#    (précise : durée publiée) ; 2 → 3 ;
#  - Mélenchon (communiqué de La France insoumise, 9/11, S282) : toute cession de territoire validée par le vote des populations concernées ;
#    soutien aux plans d'aide sauf missiles longue portée, forces combattantes et adhésion à l'UE (précise : exceptions nommées, comme « aucune
#    intervention sans mandat de l'ONU ») ; après les précises de 2026, 4 → 5 ;
#  - Glucksmann (LCP, 9/10, déjà source de la fiche « Plus d'aide à l'Ukraine ») : renforcer l'aide, financée par la saisie des avoirs publics
#    russes gelés (précise : instrument nommé) ; 2 → 3. Les autres candidats : aucune position relevée dans nos sources de 2026 (registre).
# Commande publique : « priorité nationale dans la commande publique » (Le Pen, franceinfo, 13/11 ; mécanisme non publié : intention, même lecture
#  que le « Buy European Act » de Glucksmann) : thème économie plein de propositions précises de 2026, 6e, non affichée (S106). « Buy European
#  Act » redit par Glucksmann le 14/11 (franceinfo, direct du salon du Made in France) : intention de 2026, plus récente que « État d'urgence
#  industriel pour les secteurs menacés par la Chine » (LCP, 13/06), qui sort.
# Attal, émission LCI-U2P du 12/11 (direct de TF1 Info, média reconnu, propos cités) :
#  - économie : « droit au répit », aucun nouveau contrôle fiscal, social ou douanier lancé en juillet et en août (précise : règle nommée) ;
#    6e d'un thème de précises de 2026 : sort la moins récente, « Plan de 200 Md€ pour la puissance de calcul et l'IA » (Les Échos, 17/06 ;
#    « Constitution du travail », page de programme sans date, garde sa place affichée) ;
#  - école : 25 % du temps scolaire « différencié » à partir de la 4e (précise : part et niveau nommés ; entre au quiz) ; sort la moins récente,
#    « Moins de 20 élèves par classe en primaire » (Public Sénat, 30/05).
OFFICIEL['melenchon'] += ('lafranceinsoumise.fr',)
FI_LPU = _s("franceinfo avec l'AFP, M. Le Pen et l'aide à l'Ukraine (13/11)", 'https://www.franceinfo.fr/politique/marine-le-pen/si-je-peux-le-rencontrer-a-bruxelles-je-le-dirai-a-l-ambassadeur-d-ukraine-marine-le-pen-se-dit-prete-a-echanger-avec-volodymyr-zelensky_8281529.html')
LFI_UKR = _s("La France insoumise, mise au point sur la position du candidat sur la guerre en Ukraine (9/11)", 'https://lafranceinsoumise.fr/2026/11/09/mise-au-point-sur-la-position-de-la-france-insoumise-et-son-candidat-sur-la-guerre-en-ukraine/')
LCP_GUK = _s("LCP, différences entre les candidats à la primaire socialiste, dont l'aide à l'Ukraine (9/10)", 'https://lcp.fr/actualites/glucksmann-faure-royal-maurel-guedj-quelles-differences-entre-les-candidats-a-la')
FI_MIF = _s("franceinfo, direct du salon du Made in France : « Buy European Act » (14/11)", 'https://www.franceinfo.fr/elections/presidentielle-2027-raphael-glucksmann-et-teddy-riner-attendus-au-salon-du-made-in-france_8282213.html')
TF1_U2P = _s("TF1 Info, direct de l'émission de LCI avec l'U2P, G. Attal face aux petits patrons (12/11)", 'https://www.tf1info.fr/politique/elections/presidentielle/direct-video-gabriel-attal-face-aux-petits-patrons-suivez-l-emission-sur-lci-en-collaboration-avec-l-u2p-2475506.html')
# Ukraine
_ps = _cur('le-pen', 'rayonnement'); assert len(_ps) == 2 and not any(p['old'] for p in _ps), [p['text'] for p in _ps]
_put('le-pen', 'rayonnement', _ps + [_p("Maintenir l'aide financière à l'Ukraine six mois après l'élection, puis l'arrêter")])
_so('le-pen', 'rayonnement', add=[FI_LPU])
_ps = _cur('melenchon', 'rayonnement'); assert len(_ps) == 4 and _ps[2]['text'].startswith('Aucune intervention') and not _ps[3]['verifiable'], [p['text'] for p in _ps]
_put('melenchon', 'rayonnement', _ps[:3] + [_p("Ukraine : toute cession de territoire validée par le vote des populations concernées ; soutien aux plans d'aide, sauf missiles longue portée, forces combattantes et adhésion à l'UE")] + _ps[3:])
_so('melenchon', 'rayonnement', add=[LFI_UKR])
_ps = _cur('glucksmann', 'rayonnement'); assert len(_ps) == 2 and not _ps[0]['verifiable'], [p['text'] for p in _ps]
_put('glucksmann', 'rayonnement', _ps + [_p("Renforcer l'aide à l'Ukraine, financée par la saisie des avoirs publics russes gelés")])
_so('glucksmann', 'rayonnement', add=[LCP_GUK])
# Commande publique (Glucksmann ; Le Pen : S106)
_ps = _cur('glucksmann', 'economie'); assert [p['verifiable'] for p in _ps] == [True, True, True, True, False] and _ps[4]['text'].startswith("État d'urgence industriel"), [p['text'] for p in _ps]
_put('glucksmann', 'economie', _ps[:4] + [_p("« Buy European Act » : préférence européenne dans les marchés publics", False)])
_so('glucksmann', 'economie', add=[FI_MIF])
# Attal
_ps = _cur('attal', 'economie'); assert all(p['verifiable'] and not p['old'] for p in _ps) and _ps[3]['text'] == "Plan de 200 Md€ pour la puissance de calcul et l'IA", [p['text'] for p in _ps]
_put('attal', 'economie', _ps[:3] + _ps[4:] + [_p("« Droit au répit » : aucun nouveau contrôle fiscal, social ou douanier lancé en juillet et en août")])
_so('attal', 'economie', add=[TF1_U2P])
_ps = _cur('attal', 'ecole'); assert all(p['verifiable'] and not p['old'] for p in _ps) and _ps[0]['text'] == 'Moins de 20 élèves par classe en primaire', [p['text'] for p in _ps]
_put('attal', 'ecole', _ps[1:] + [_p("À partir de la 4e, 25 % du temps scolaire « différencié » : options en plus pour certains élèves, découverte des métiers et initiation aux métiers manuels pour d'autres")])
_so('attal', 'ecole', add=[TF1_U2P])

# --- review 51 : revue du 16/11 (16/11/2026) ; registre S106, S319 à S321
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé ; une proposition nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle
# que la règle classe dernière, S106). Même test « précis » (changement de droit nommé, instrument nommé et ce qui y change, chiffre, durée,
# âge, échéance ou niveau scolaire nommé). Sources ouvertes le 16/11.
# Le Pen, « Brevet présidentiel » de LCP (15/11 ; article de LCP qui rapporte précisément ses propos datés) :
#  - logement : APL réservées « aux Français et aux étrangers ayant travaillé cinq ans en équivalent temps plein en France » : texte corrigé
#    à sa place (HLM réservés et logement étudiant, sources antérieures, inchangés) ;
#  - sécurité : aucun aménagement de peine au-delà de six mois de condamnation pour les atteintes à l'intégrité physique (précise : seuil et
#    champ publiés) ; 6e du thème : sort celle que la règle classe dernière, « Supprimer les remises de peine » (2022, non reconfirmée ; S106) ;
#  - environnement (adaptation à la chaleur, même thème que les « Canadairs » de Philippe) : climatiser toutes les écoles, les Ehpad et les
#    hôpitaux (intention : ni calendrier ni moyen publié, même lecture que le « droit à la climatisation » d'Attal) ; 4 → 5, après les précises
#    de 2026.
#  Permis gratuit « pour les jeunes qui n'ont pas de casier judiciaire » : pas affiché en Vie quotidienne (ligne « non comptée » précisée).
# Philippe, entretien au Parisien (15/11), cité par franceinfo avec l'AFP : logement, 1 → 3, après la précise de 2026 déjà affichée :
#  4 millions de nouveaux logements en dix ans (précise : chiffre et durée, même forme que le million de logements en cinq ans de Retailleau) ;
#  suppression des « frais de notaire » pour les moins de 35 ans (précise : taxe et âge nommés) ; les deux entrent au quiz ; prêt à taux zéro à
#  chaque nouvel enfant redit (source ajoutée).
# Attal, entretien à Sud Ouest (11/11, compte rendu sur son site de campagne) : garantie Visale étendue à tous les locataires : version précise
#  de la « garantie universelle des loyers » déjà affichée, réécrite à sa place (instrument nommé et ce qui y change) ; texte du quiz aligné.
LCP_LP = _s("LCP, « Brevet présidentiel », entretien de M. Le Pen (15/11)", 'https://lcp.fr/actualites/permis-gratuit-apl-climatisation-des-ecoles-marine-le-pen-passe-son-brevet-presidentiel')
FI_PHL = _s("franceinfo avec l'AFP, entretien d'É. Philippe au Parisien sur le logement (15/11)", 'https://www.franceinfo.fr/politique/edouard-philippe/presidentielle-2027-edouard-philippe-veut-batir-quatre-millions-de-logements-supplementaires-en-10-ans_8283821.html')
AT_SO = _s("Site de campagne de G. Attal, entretien à Sud Ouest sur le logement (11/11)", 'https://attalpresident.fr/actualites/gabriel-attal-sud-ouest-tous-proprietaires-banque-investissement-logement')
# Le Pen
_txt('le-pen', 'logement', "Priorité nationale : HLM et APL réservés aux Français ; priorité d'accès au logement étudiant pour les jeunes Français",
     "Priorité nationale : HLM réservés aux Français ; APL réservées aux Français et aux étrangers ayant travaillé cinq ans en équivalent temps plein en France ; priorité d'accès au logement étudiant pour les jeunes Français")
_so('le-pen', 'logement', add=[LCP_LP])
_ps = _cur('le-pen', 'securite'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False)] * 4 + [(True, True)] and _ps[4]['text'] == 'Supprimer les remises de peine', [p['text'] for p in _ps]
_put('le-pen', 'securite', _ps[:4] + [_p("Aucun aménagement de peine au-delà de six mois de condamnation pour les atteintes à l'intégrité physique")])
_so('le-pen', 'securite', add=[LCP_LP])
_ps = _cur('le-pen', 'environnement'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False), (False, False), (True, True), (True, True)], [p['text'] for p in _ps]
_put('le-pen', 'environnement', _ps[:1] + [_p("Climatiser toutes les écoles, les Ehpad et les hôpitaux", False)] + _ps[1:])
_so('le-pen', 'environnement', add=[LCP_LP])
# Philippe
_ps = _cur('philippe', 'logement'); assert len(_ps) == 1 and _ps[0]['verifiable'] and not _ps[0]['old'], [p['text'] for p in _ps]
_put('philippe', 'logement', _ps + [_p("Construire 4 millions de nouveaux logements en dix ans"), _p("Supprimer les « frais de notaire » (taxes perçues à l'achat d'un logement) pour les moins de 35 ans")])
_so('philippe', 'logement', add=[FI_PHL])
# Attal
_txt('attal', 'logement', "Garantie universelle des loyers et nouvelles résidences universitaires pour les étudiants et les jeunes actifs",
     "Étendre la garantie Visale à tous les locataires ; nouvelles résidences universitaires pour les étudiants et les jeunes actifs", v=True)
_so('attal', 'logement', add=[AT_SO])

# --- review 52 : revue du 17/11, première passe (17/11/2026) ; registre S106, S322 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé ; une proposition nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle
# que la règle classe dernière, S106). Même test « précis » (changement de droit nommé, instrument nommé et ce qui y change, chiffre, durée,
# âge, échéance ou niveau scolaire nommé). Débat TF1-LCI des Restos du Cœur (16/11) ; sources ouvertes le 17/11.
# Le Pen (vidéo du 16/11 citée par l'AFP) : école, « Il faut supprimer Parcoursup », entrée dans le supérieur sur le seul baccalauréat,
#  avancé à la seconde quinzaine de mai, plus de contrôle continu en première et en terminale : version de 2026 qui remplace « Réformer
#  Parcoursup » (15/10), à sa place ; texte du quiz aligné.
# Glucksmann : logement, loger « en trois semaines » les 3 000 enfants qui dorment dans la rue (LCP, qui le cite ; précise : chiffre et délai) ;
#  3 → 4, après la précise de 2026 ; entre au quiz. Libertés (même thème que le budget de l'audiovisuel public sur cinq ans) : cadre
#  budgétaire pluriannuel sur cinq ans pour les associations et statut de leurs bénévoles (son compte Bluesky ; précise : durée) ; 6e d'un
#  thème de précises de 2026 : sort la moins récente, la convention citoyenne sur l'immigration (LCP et Public Sénat, premières lignes du
#  programme ; S106).
# Attal et Retailleau (LCP et AFP, deux médias reconnus) : priorité au travail dans l'attribution des logements sociaux, même texte pour les
#  deux (précise : critère d'attribution nommé) ; Attal 3 → 4, après les précises de 2026 ; Retailleau, 6e d'un thème de précises de 2026 à
#  date inconnue : sort la dernière dans l'ordre affiché, la fin des quotas SRU (S106) ; entre au quiz chez les deux.
# Zemmour (son compte Instagram, publications du 16/11 affichées sur le site de Reconquête) : libertés (même thème que les magistrats de
#  Philippe), magistrats sanctionnés pour faute, mise à pied et renvoi dans les cas les plus graves (précise : sanctions nommées ; version
#  précise des magistrats « responsables de leurs actes » du 12/11, S106) ; après les précises de 2026, sort la dernière des propositions de
#  2022 non reconfirmées (loi Pleven) ; sécurité : « un détenu qui se comporte mal verra sa peine prolongée », ajouté au cumul des peines
#  redit dans la même publication.
# Non affichées : statut des familles monoparentales (Glucksmann), « solidarité à la source » et pensions alimentaires défiscalisées (Attal),
#  versement automatique des prestations (Mélenchon) : aucun thème de la Vie quotidienne pour la politique familiale (registre, à trancher) ;
#  plan « pauvreté » de Mélenchon (16/11) : registre.
OFFICIEL_U['glucksmann'] += ('https://bsky.app/profile/raphaelglucksmann.bsky.social/',)  # compte officiel du candidat
OFFICIEL_U['zemmour'] += ('https://www.instagram.com/ericzemmour_/',)  # compte officiel du candidat
AFP_LPP = _s("AFP (Orange Actu), M. Le Pen veut supprimer Parcoursup et le contrôle continu (16/11)", 'https://actu.orange.fr/france/lycee-le-pen-veut-supprimer-parcoursup-le-controle-continu-et-avancer-le-bac-en-mai-CNT000002tKBlc.html')
LCP_DEB = _s("LCP, ce qu'il faut retenir du débat TF1-LCI des Restos du Cœur (16/11)", 'https://lcp.fr/actualites/logement-associations-jeunesse-ce-qu-il-faut-retenir-du-debat-presidentiel-sur-lci')
AFP_DEB = _s("AFP (Orange Actu), ce qu'il faut retenir du débat TF1-LCI des Restos du Cœur (16/11)", 'https://actu.orange.fr/politique/impots-logement-smic-ce-qu-il-faut-retenir-du-debat-entre-candidats-a-la-presidentielle-CNT000002tKH6A.html')
G_BSA = _s("Bluesky de R. Glucksmann, associations (16/11)", 'https://bsky.app/profile/raphaelglucksmann.bsky.social/post/3n2hmo34oqk2n')
Z_IGM = _s("Instagram d'É. Zemmour, responsabilité des magistrats (16/11)", 'https://www.instagram.com/ericzemmour_/reel/Dfz5nbsRw9m/')
Z_IGP = _s("Instagram d'É. Zemmour, cumul des peines (16/11)", 'https://www.instagram.com/ericzemmour_/reel/DfzWVHBN0_q/')
LS52 = "Logement social : priorité aux personnes qui travaillent dans les critères d'attribution"
# Le Pen
_txt('le-pen', 'ecole', "Réformer Parcoursup : vœux à la fin du 2e trimestre, critères de chaque formation rendus publics",
     "Supprimer Parcoursup : entrée dans le supérieur sur le seul baccalauréat, avancé à la seconde quinzaine de mai ; plus de contrôle continu en première et en terminale")
_so('le-pen', 'ecole', add=[AFP_LPP])
# Glucksmann
_ps = _cur('glucksmann', 'logement'); assert [p['text'] for p in _ps] == ['Encadrement des loyers en zones tendues', "Fonds national d'acquisition foncière", 'Fiscalité progressive sur la vacance longue'] and not _ps[0]['old'] and _ps[1]['old'] and _ps[2]['old'], [(p['text'], p['verifiable'], p['old']) for p in _ps]
_put('glucksmann', 'logement', _ps[:1] + [_p("Loger en trois semaines les 3 000 enfants qui dorment dans la rue")] + _ps[1:])
_so('glucksmann', 'logement', add=[LCP_DEB])
_ps = _cur('glucksmann', 'libertes'); assert len(_ps) == 5 and all(p['verifiable'] and not p['old'] for p in _ps) and _ps[1]['text'].startswith('Convention citoyenne'), [p['text'] for p in _ps]
_put('glucksmann', 'libertes', _ps[:1] + _ps[2:] + [_p("Donner aux associations un cadre budgétaire pluriannuel sur cinq ans ; statut pour leurs bénévoles")])
_so('glucksmann', 'libertes', add=[G_BSA])
# Attal et Retailleau
_ps = _cur('attal', 'logement'); assert [p['verifiable'] for p in _ps] == [True, True, False] and not any(p['old'] for p in _ps), [p['text'] for p in _ps]
_put('attal', 'logement', _ps[:2] + [_p(LS52)] + _ps[2:])
_so('attal', 'logement', add=[LCP_DEB, AFP_DEB])
_ps = _cur('retailleau', 'logement'); assert len(_ps) == 5 and all(p['verifiable'] and not p['old'] for p in _ps) and _ps[4]['text'].startswith('Mettre fin aux quotas SRU'), [p['text'] for p in _ps]
_put('retailleau', 'logement', _ps[:4] + [_p(LS52)])
_so('retailleau', 'logement', add=[LCP_DEB, AFP_DEB])
# Zemmour
_ps = _cur('zemmour', 'libertes'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False)] * 3 + [(True, True)] * 2 and _ps[4]['text'].startswith('Abroger la loi Pleven'), [p['text'] for p in _ps]
_put('zemmour', 'libertes', _ps[:3] + [_p("Sanctionner les magistrats pour faute : mise à pied, renvoi dans les cas les plus graves (délinquant libéré qui récidive)")] + _ps[3:4])
_so('zemmour', 'libertes', add=[Z_IGM])
_txt('zemmour', 'securite', "Cumuler les peines au lieu de les confondre (« accumulation des peines »)",
     "Cumuler les peines au lieu de les confondre (« accumulation des peines ») ; peine prolongée pour un détenu qui se comporte mal")
_so('zemmour', 'securite', add=[Z_IGP])

# --- review 53 : revue du 17/11, seconde passe (17/11/2026) ; registre S327
# Mélenchon, plan « Comment nous allons abolir la pauvreté » (melenchon2027.fr, 16/11 ; site du candidat). Même règle d'ordre et
# d'attribution que pour les propositions des autres candidats du 16/11 (5 au plus ; 2026 d'abord, précises avant intentions ; une proposition
# nouvelle se place après les précises de 2026 déjà affichées) et même test « précis » (changement de droit nommé) :
#  - logement, 3 → 5 : abrogation de la loi « Kasbarian » de 2023 (loi nommée) ; coupures d'énergie interdites toute l'année, puissance
#    minimale fixée par décret (interdiction et instrument nommés) ; le blocage des loyers, y compris commerciaux, n'est qu'un outil de
#    l'« état d'urgence sociale », dispositif provisoire déclenché par décret (déjà dans la liste non comptée) : pas affiché, comme les autres
#    mesures de cet état d'exception ;
#  - école, 4 → 5 : interdiction faite aux collectivités d'exclure un enfant de la cantine pour impayés (précise) ; pas au quiz : le même
#    programme rend la cantine gratuite (melenchon.cantine, déjà au quiz), ce qui supprime les impayés, et le quiz ne répète pas une proposition ;
#  - non affichés : frais bancaires d'incident plafonnés (niveau non publié : intention ; aucun thème bancaire), coupures d'accès aux réseaux
#    de télécommunication interdites pour impayés, guichets physiques à moins de 15 minutes, Sécurité sociale de l'alimentation (expérimentation),
#    abrogation des règles de la loi pour le plein emploi sur le RSA (aucune proposition sur le RSA en Vie quotidienne chez les 8) : liste non
#    comptée du plan (corrections.py).
LFI_PAU = _s("Mélenchon 2027, plan « Comment nous allons abolir la pauvreté » (16/11)", 'https://melenchon2027.fr/plans-thematiques/pauvrete/')
_ps = _cur('melenchon', 'logement'); assert [p['text'] for p in _ps] == ['Rénover au moins 700 000 logements par an', '200 000 logements publics par an pendant cinq ans', 'Plafonner les meublés touristiques à 60 jours par an'] and all(p['verifiable'] and not p['old'] for p in _ps), [(p['text'], p['verifiable'], p['old']) for p in _ps]
_put('melenchon', 'logement', _ps + [_p("Abroger la loi « Kasbarian » de 2023 (squats, loyers impayés et procédures d'expulsion)"),
                                     _p("Interdire les coupures d'énergie toute l'année, avec une puissance minimale garantie fixée par décret")])
_so('melenchon', 'logement', add=[LFI_PAU])
_ps = _cur('melenchon', 'ecole'); assert len(_ps) == 4 and all(p['verifiable'] and not p['old'] for p in _ps), [p['text'] for p in _ps]
_put('melenchon', 'ecole', _ps + [_p("Interdire aux collectivités d'exclure un enfant de la cantine pour impayés")])
_so('melenchon', 'ecole', add=[LFI_PAU])

# --- review 54 : revue du 18/11 (18/11/2026) ; registre S106, S339 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé ; une proposition nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle
# que la règle classe dernière, S106). Même test « précis » (changement de droit nommé, instrument nommé et ce qui y change, chiffre, durée,
# âge, échéance ou niveau scolaire nommé). Sources ouvertes le 18/11.
# Philippe, programme « Croire en nous » (volume 1, conférence de presse du 18/11 ; pages /programme/ mises à jour le 18/11 ; franceinfo, qui
#  cite le « document mis à jour de son programme ») :
#  - sécurité : contre les casseurs, les mesures de prévention du terrorisme (fichier sur le modèle du FSPRT, visites domiciliaires, mesures
#    individuelles de contrôle administratif, assignation à résidence ; précise : instruments nommés ; 18/11) ; 6e d'un thème de précises de
#    2026 : sort la moins récente, « Faire payer les dégâts aux casseurs » (Capital, 29/10, seule source ; S106). RSA suspendu automatiquement
#    pour les délinquants condamnés (page « Sécurité », date d'apparition non établie) : classé après, non affiché (S106) ;
#  - économie : règle d'or, déficit « sous 2,5 % » du PIB en fin de quinquennat (au lieu de 2 %), texte corrigé à sa place ; statut de
#    fonctionnaire limité aux fonctions régaliennes et aux enseignants, recrutement des autres agents sous contrat de droit privé (précise :
#    changement de droit nommé ; franceinfo, 18/11) : sort l'intention « Verrou Schengen » (S106) ; objectif de 30 % d'allocataires du RSA en
#    moins (page « Finances publiques », date d'apparition non établie) : classé après, non affiché (S106 ; non compté, corrections.py).
# Glucksmann (entretien au groupe EBRA, 17/11, rapporté par 6Médias avec L'Express) : régularisation de « 250 000 à 300 000 » travailleurs,
#  précision de la proposition affichée, texte corrigé à sa place (quiz aligné).
# Retailleau (Sud Radio, 18/11) : conseil juridique des étrangers en centre de rétention confié à l'OFII, à la place des associations (précise :
#  instrument nommé et ce qui y change) ; 6e d'un thème de précises de 2026 : sort la moins récente, les centres de retour dans des pays tiers
#  (communiqué du 31/07 ; S106).
# Lisnard (tribune parue dans Le Figaro, reprise par Nouvelle Énergie le 17/11) : fin des régimes spéciaux et convergence des règles de
#  retraite du public et du privé, avec des critères communs d'usure des métiers (précise : changement de droit nommé) ; sort l'intention
#  « Simplifier les taux de TVA » (S106 ; non comptée, corrections.py).
EP18 = {p: _s("Site de campagne d'Édouard Philippe, programme « " + t + " » (18/11)", EPPL + p) for p, t in (('securite', 'Sécurité'), ('comptes-publics', 'Finances publiques'))}
FI_PH18 = _s("franceinfo, présentation du programme d'É. Philippe (18/11)", 'https://www.franceinfo.fr/politique/edouard-philippe/priorite-donnee-a-l-ecole-retablissement-des-comptes-publics-edouard-philippe-met-en-lumiere-plusieurs-mesures-de-son-programme-presidentiel_8287970.html')
GL_EBRA = _s("6Médias avec L'Express (Orange Actu), entretien de R. Glucksmann au groupe EBRA (17/11)", 'https://actu.orange.fr/politique/presidentielle-2027-jean-luc-melenchon-perdra-au-second-tour-affirme-raphael-glucksmann-l-express-via-6medias-CNT000002tNlSa.html')
SR_BR = _s("Sud Radio, entretien de B. Retailleau (18/11)", 'https://www.sudradio.fr/sud-radio/bruno-retailleau-la-primaire-naura-pas-lieu-si-on-inclut-eric-zemmour')
NE_RET = _s("Nouvelle Énergie, tribune de D. Lisnard sur les retraites parue dans Le Figaro (reprise le 17/11)", 'https://www.unenouvelleenergie.fr/pour-une-reforme-des-retraites-qui-reconcilie-les-generations/')
# Philippe
_ps = _cur('philippe', 'securite'); assert [p['text'] for p in _ps][2] == "Faire payer les dégâts aux casseurs : prélèvement sur leurs salaires ou prestations sociales" and len(_ps) == 5 and all(p['verifiable'] and not p['old'] for p in _ps), [p['text'] for p in _ps]
_put('philippe', 'securite', _ps[:2] + _ps[3:] + [_p("Contre les casseurs, les mêmes mesures de prévention que contre le terrorisme : fichier sur le modèle du FSPRT, visites domiciliaires, contrôle administratif, assignation à résidence lors des manifestations à risque")])
_so('philippe', 'securite', add=[EP18['securite'], FI_PH18])
_ps = _cur('philippe', 'economie'); assert len(_ps) == 5 and [p['verifiable'] for p in _ps] == [True] * 4 + [False] and _ps[4]['text'].startswith('« Verrou Schengen »'), [p['text'] for p in _ps]
_put('philippe', 'economie', _ps[:4] + [_p("Statut de fonctionnaire limité aux fonctions régaliennes et aux enseignants ; autres agents recrutés sous contrat de droit privé, au choix des collectivités")])
_txt('philippe', 'economie', "Règle d'or budgétaire par référendum : déficit à 2 % du PIB en fin de quinquennat", "Règle d'or budgétaire par référendum : déficit sous 2,5 % du PIB en fin de quinquennat")
_so('philippe', 'economie', add=[EP18['comptes-publics'], FI_PH18])
# Glucksmann
_txt('glucksmann', 'economie', "Régulariser environ 300 000 travailleurs sans papiers : titre de séjour après six mois de travail sur les deux dernières années",
     "Régulariser 250 000 à 300 000 travailleurs sans papiers : titre de séjour après six mois de travail sur les deux dernières années")
_so('glucksmann', 'economie', add=[GL_EBRA])
# Retailleau
_ps = _cur('retailleau', 'rayonnement'); assert len(_ps) == 5 and all(p['verifiable'] and not p['old'] for p in _ps) and _ps[1]['text'].startswith('Créer des centres de retour'), [p['text'] for p in _ps]
_put('retailleau', 'rayonnement', _ps[:1] + _ps[2:] + [_p("Conseil juridique des étrangers en centre de rétention confié à l'OFII, à la place des associations")])
_so('retailleau', 'rayonnement', add=[SR_BR])
# Lisnard
_ps = _cur('lisnard', 'economie'); assert len(_ps) == 5 and [p['verifiable'] for p in _ps] == [True] * 4 + [False] and _ps[4]['text'] == 'Simplifier les taux de TVA', [p['text'] for p in _ps]
_put('lisnard', 'economie', _ps[:4] + [_p("Fin des régimes spéciaux de retraite et mêmes règles pour le public et le privé, usure des métiers évaluée selon des critères communs")])
_so('lisnard', 'economie', add=[NE_RET])

# --- review 56 : revue du 21/11 (21/11/2026) ; registre S106, S331 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé ; une proposition nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle
# que la règle classe dernière, S106). Même test « précis » (changement de droit nommé, instrument nommé et ce qui y change, chiffre, durée,
# âge, échéance ou niveau scolaire nommé). Sources ouvertes du 19 au 21/11 (veille vérifiée du 21/11).
# Attal (L'Heure de vérité, France 2, 19/11 ; franceinfo, qui le cite) : formation à l'IA de « 30 millions d'actifs », toute la population
#  active, avec les crédits du CPF et de France Travail : version de 2026 la plus récente de « Former 20 millions de Français à l'IA d'ici
#  2030 », à sa place ; « un référendum par an, sur plusieurs sujets » : redit la journée référendaire annuelle (source ajoutée).
# Philippe (page « Logement » du site de campagne, mise à jour le 20/11) : logement, 3 → 5 ; « frais de notaire » précisés (premier achat de la
#  résidence principale des moins de 35 ans), texte corrigé à sa place (quiz aligné) ; nouvelles propositions précises du 20/11, dans l'ordre des
#  questions de la page : prélèvement forfaitaire unique sur les revenus de la location longue durée et IFI supprimé sur ces logements
#  (questions 6 et 7, une proposition), puis moratoire de cinq ans sur les normes de construction, paliers de la RE2020 et interdiction de louer
#  les passoires thermiques suspendus pendant le quinquennat (questions 9 et 10, une proposition) ; au-delà de 5 (S106) : impayés de loyer
#  (question 8, intention), zones d'accélération, TVA des logements neufs affectée aux maires, foncières, RLS supprimée (fiche chiffrée,
#  corrections.py), accession des locataires du parc social, surloyers, expulsion des délinquants ; la donation pour un premier achat (question 5)
#  précise les plafonds de donation déjà listés non comptés, non affichés en Vie quotidienne comme les donations d'Attal et de Retailleau.
#  Handicap (page « Handicap », 20/11 : cumul de l'AAH et du salaire pendant un an, MDPH en deux puis trois mois, 15 jours de répit pour les
#  aidants) : aucun thème de la Vie quotidienne pour le handicap ni pour la politique familiale (S331, même traitement que les familles
#  monoparentales de Glucksmann et la « solidarité à la source » d'Attal) ; listés non comptés (corrections.py).
# Mélenchon (plan « Comment nous allons garantir les droits des enfants », 19/11, site du candidat) : sécurité, recrutement de 10 000 personnels
#  de la protection judiciaire de la jeunesse en cinq ans, 235 juges des enfants et 235 greffiers (précise : chiffres) ; 6e d'un thème de quatre
#  précises et d'une intention : sort l'intention « Rétablir la police de proximité » (S106). Aide sociale à l'enfance jusqu'à 25 ans, ratio
#  moyen de 5 enfants par adulte en crèche : aucun thème (S331) ; listés non comptés (corrections.py).
# Le Pen : rayonnement, communiqué de la candidate du 19/11 (rencontre avec l'ambassadeur d'Ukraine) : plus d'aide financière française
#  « dans les prochains mois », engagements déjà pris tenus (prêt de 90 Md€ de l'Union européenne), dons de matériel, aide humanitaire et
#  diplomatie : version de 2026 la plus récente, à la place de « Maintenir l'aide financière à l'Ukraine six mois après l'élection, puis
#  l'arrêter » ; logement, 3 → 4, Sommet de la construction de la FFB (19/11) : normes de construction abrogées par ordonnance après recensement
#  par les filières (AFP, qui la cite ; précise : instrument nommé) et sous-traitance limitée à trois niveaux (zepros et batiweb, deux médias
#  qui rapportent la même proposition ; précise : chiffre), une proposition ; critère de localisation dans les marchés publics : intention, sans
#  mécanisme (S311), non affichée ; « 100 000 logements sociaux » : sources contradictoires, registre.
# Glucksmann (même sommet, 19/11 ; AFP et zepros, qui le cite) : 420 000 logements par an et loi de programmation du logement sur cinq ans
#  (précise : chiffre et durée) ; 4 → 5, après les deux précises de 2026, avant les deux intentions non reconfirmées.
# Situation de départ (loi « rapports locatifs » adoptée définitivement le 19/11 : encadrement des loyers prolongé de deux ans) : textes de
#  l'encadrement des loyers (Glucksmann) et de sa suppression (Retailleau) inchangés, le dispositif existant ; notes du simulateur
#  (corrections.py).
MEDIAS += ('zepros.fr', 'batiweb.com')
FI_HV = _s("franceinfo, ce qu'il faut retenir de l'entretien de G. Attal dans L'Heure de vérité (19/11)", 'https://www.franceinfo.fr/politique/gabriel-attal/primaire-racisme-referendums-ia-ce-qu-il-faut-retenir-de-l-interview-de-gabriel-attal-dans-l-emission-l-heure-de-verite-sur-france-2_8290544.html')
EP20 = _s("Site de campagne d'Édouard Philippe, programme « Logement » (20/11)", EPPL + 'logement')
LFI_ENF = _s("Mélenchon 2027, plan « Comment nous allons garantir les droits des enfants » (19/11)", 'https://melenchon2027.fr/plans-thematiques/enfance/')
RN_UKR = _s("Rassemblement national, communiqué de M. Le Pen, rencontre avec l'ambassadeur d'Ukraine (19/11)", 'https://rassemblementnational.fr/communiques/rencontre-avec-lambassadeur-dukraine-en-france')
AFP_FFB = _s("AFP (La Gazette France), les candidats au Sommet de la construction de la FFB (19/11)", 'https://www.lagazettefrance.fr/article/crise-du-logement-les-candidats-a-la-presidentielle-au-chevet-de-la-construction')
ZEP_FFB = _s("Zepros Bâti, sept candidats face au bâtiment, Sommet de la construction de la FFB (19/11)", 'https://bati.zepros.fr/actu-generale/sommet-construction-ffb-sept-candidats-presidentielle-face-batiment')
BW_FFB = _s("Batiweb, propositions des candidats au Sommet de la construction (19/11)", 'https://www.batiweb.com/actualites/construction/presidentielle-2027-propositions-candidats-btp-copier-49646')
# Attal
_txt('attal', 'economie', "Former 20 millions de Français à l'IA d'ici 2030", "Former à l'IA toute la population active, 30 millions d'actifs, avec les crédits du CPF et de France Travail")
_so('attal', 'economie', add=[FI_HV])
_so('attal', 'libertes', add=[FI_HV])
# Philippe
_ps = _cur('philippe', 'logement'); assert len(_ps) == 3 and all(p['verifiable'] and not p['old'] for p in _ps), [p['text'] for p in _ps]
_put('philippe', 'logement', _ps + [_p("Location longue durée : prélèvement forfaitaire unique sur les loyers, IFI supprimé sur ces logements"),
                                    _p("Moratoire de cinq ans sur les normes de construction ; paliers de la RE2020 et interdiction de louer les passoires thermiques suspendus pendant le quinquennat")])
_txt('philippe', 'logement', "Supprimer les « frais de notaire » (taxes perçues à l'achat d'un logement) pour les moins de 35 ans",
     "Supprimer les « frais de notaire » (droits de mutation) pour le premier achat de leur résidence principale par les moins de 35 ans")
_so('philippe', 'logement', add=[EP20])
# Mélenchon
_ps = _cur('melenchon', 'securite'); assert len(_ps) == 5 and _ps[0]['text'] == 'Rétablir la police de proximité' and not _ps[0]['verifiable'] and all(p['verifiable'] for p in _ps[1:]), [(p['text'], p['verifiable']) for p in _ps]
_put('melenchon', 'securite', _ps[1:] + [_p("Recruter en cinq ans 10 000 personnels de la protection judiciaire de la jeunesse, 235 juges des enfants et 235 greffiers")])
_so('melenchon', 'securite', add=[LFI_ENF])
# Le Pen
_txt('le-pen', 'rayonnement', "Maintenir l'aide financière à l'Ukraine six mois après l'élection, puis l'arrêter",
     "Ukraine : pas d'aide financière française dans les prochains mois, engagements déjà pris tenus (prêt européen de 90 Md€) ; soutien par des dons de matériel, l'aide humanitaire et la diplomatie")
_so('le-pen', 'rayonnement', add=[RN_UKR])
_ps = _cur('le-pen', 'logement'); assert len(_ps) == 3 and all(p['verifiable'] and not p['old'] for p in _ps), [p['text'] for p in _ps]
_put('le-pen', 'logement', _ps + [_p("Construction : normes abrogées par ordonnance après recensement par les filières ; sous-traitance limitée à trois niveaux")])
_so('le-pen', 'logement', add=[AFP_FFB, ZEP_FFB, BW_FFB])
# Glucksmann
_ps = _cur('glucksmann', 'logement'); assert [p['old'] for p in _ps] == [False, False, True, True], [(p['text'], p['verifiable'], p['old']) for p in _ps]
_put('glucksmann', 'logement', _ps[:2] + [_p("Construire 420 000 logements par an ; loi de programmation du logement sur cinq ans (normes, budget, accession, aides, financements)")] + _ps[2:])
_so('glucksmann', 'logement', add=[AFP_FFB, ZEP_FFB])

# --- review 57 : revue du 23/11 (23/11/2026) ; registre S106, S341, S359 et suivants
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; à égalité ou
# à date inconnue, ordre affiché gardé ; une proposition nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle
# que la règle classe dernière, S106). Même test « précis » (changement de droit nommé, instrument nommé et ce qui y change, chiffre, durée,
# âge, échéance ou niveau scolaire nommé). Sources ouvertes du 21 au 23/11 (veille vérifiée du 23/11).
# Zemmour, discours de Toulon (21/11) :
#  - libertés : suppression de l'Arcom (franceinfo avec l'AFP, qui le cite ; précise : instrument nommé et ce qui y change) : 5e, après les
#    quatre précises de 2026 ; sort l'article 55 révisé (programme de 2022, non reconfirmé). Anonymat sur internet « préservé » et fin des
#    « contraintes » de pluralisme des chaînes de télévision (même dépêche) : intentions de 2026, classées après les précises, au-delà de 5 (S106) ;
#  - logement : « impitoyable » avec les squatteurs, fin de la « tolérance judiciaire » envers ceux qui violent le droit de propriété (Capital,
#    qui le cite ; intention, aucune mesure nommée) : de 2026, avant l'abrogation de la loi SRU (programme de 2022) ; 1 → 2 ;
#  - école : « trois filières dès la quatrième » : un seul média, sans citation (RCF) ; règle d'attribution non remplie : texte inchangé (registre).
# Philippe, pages « Outre-mer », « Intelligence artificielle » et « Protection de l'enfance » (mises à jour le 18/11 ; date d'apparition non
#  établie, même traitement que les pages « Sécurité » et « Finances publiques » le 18/11 : dans un thème plein de précises de 2026, classées
#  après et non affichées) :
#  - rayonnement (3 → 5, place libre) : moratoire total sur l'immigration à Mayotte pendant le quinquennat, immigration familiale comprise, et
#    suspension totale du droit du sol à Mayotte pendant plusieurs années (précises : durée et changement de droit nommés), dans l'ordre de la
#    page ; centre de retour en Afrique de l'Est, navires doublés aux Antilles : au-delà de 5 (S106) ;
#  - santé (3 → 4) : deuxième hôpital de plein exercice à Mayotte, à Combani (maternité, médecine, chirurgie ; précise : établissement et lieu
#    nommés), après la précise de 2026, avant les deux intentions ;
#  - sécurité, école, économie (thèmes pleins de précises de 2026) : imprescriptibilité des crimes sur mineurs, éloignement de l'adulte dès la
#    plainte, « droit de savoir », Inspection nationale de l'enfance, « zéro IA avant le collège », zones d'accélération de l'IA : non affichées
#    (S106).
FI_ZTLN = _s("franceinfo avec l'AFP, premier meeting d'É. Zemmour à Toulon (21/11)", 'https://www.franceinfo.fr/elections/je-serai-le-candidat-de-la-liberte-de-pensee-de-parler-de-dire-ce-que-vous-voyez-clame-eric-zemmour-lors-de-son-premier-meeting-de-campagne-presidentielle_8294024.html')
CAP_ZTLN = _s("Capital, discours d'É. Zemmour à Toulon (21/11)", 'https://www.capital.fr/economie-politique/vos-enfants-heriteront-ils-sans-payer-un-euro-eric-zemmour-promet-de-supprimer-tous-les-droits-de-succession-1532060')
EP_OM = _s("Site de campagne d'Édouard Philippe, programme « Outre-mer » (18/11)", EPPL + 'outre-mer')
# Zemmour
_ps = _cur('zemmour', 'libertes'); assert len(_ps) == 5 and [p['old'] for p in _ps] == [False] * 4 + [True] and _ps[4]['text'].startswith('Article 55 révisé'), [(p['text'], p['old']) for p in _ps]
_put('zemmour', 'libertes', _ps[:4] + [_p("Supprimer l'Arcom, le régulateur de l'audiovisuel")])
_so('zemmour', 'libertes', add=[FI_ZTLN])
_ps = _cur('zemmour', 'logement'); assert len(_ps) == 1 and _ps[0]['old'], [(p['text'], p['old']) for p in _ps]
_put('zemmour', 'logement', [_p("Être « impitoyable » avec les squatteurs : fin de la « tolérance judiciaire » envers ceux qui violent le droit de propriété", v=False)] + _ps)
_so('zemmour', 'logement', add=[CAP_ZTLN])
# Philippe
_ps = _cur('philippe', 'rayonnement'); assert len(_ps) == 3 and all(p['verifiable'] and not p['old'] for p in _ps), [p['text'] for p in _ps]
_put('philippe', 'rayonnement', _ps + [_p("Mayotte : moratoire total sur l'immigration pendant le quinquennat, immigration familiale comprise"),
                                       _p("Mayotte : droit du sol totalement suspendu pendant plusieurs années")])
_so('philippe', 'rayonnement', add=[EP_OM])
_ps = _cur('philippe', 'sante'); assert [p['verifiable'] for p in _ps] == [True, False, False] and not any(p['old'] for p in _ps), [(p['text'], p['verifiable']) for p in _ps]
_put('philippe', 'sante', _ps[:1] + [_p("Mayotte : deuxième hôpital de plein exercice, à Combani (maternité, médecine, chirurgie)")] + _ps[1:])
_so('philippe', 'sante', add=[EP_OM])

# --- review 58 : contrôle des manques du 15 au 23/11 (23/11/2026) ; registre S106, S271
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; une proposition
# nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle que la règle classe dernière, S106). Même test
# « précis ». Sources ouvertes le 23/11 (veille de contrôle des manques).
# Lisnard, Grand Oral BFMTV-Le Figaro (22/11, compte rendu du parti du 23/11, source qui parle pour le candidat) :
#  - école : recrutement des équipes par les chefs d'établissement, contrats mieux rémunérés pour les nouveaux enseignants, choix du statut
#    pour les enseignants en poste : précision de la proposition affichée (contractuels), texte complété à sa place ; quiz mis à jour ;
#  - économie : 1er-Mai « jour chômé, férié, payé mais en revanche, travaille qui veut » (BFMTV, via Orange) ; libertés : retour à l'anonymat
#    des parrainages (précise : changement de droit nommé) : thèmes pleins de propositions précises de 2026, classées après elles : non
#    affichées (S106, S271).
# Glucksmann, « logement d'abord » (franceinfo, 18/11, sans citation ni paramètre) : rien (intention, thème plein).
NE_GO = _s("Nouvelle Énergie, Grand Oral BFMTV-Le Figaro de D. Lisnard (22/11, compte rendu du 23/11)", 'https://www.unenouvelleenergie.fr/david-lisnard-sur-bfmtv-le-figaro-je-veux-faire-le-menage-au-sommet-de-letat/')
_ps = _cur('lisnard', 'ecole'); assert _ps[0]['text'] == "Chèque-éducation progressif (même financement public, école publique ou privée) ; nouveaux enseignants recrutés comme contractuels" and _ps[0]['verifiable'], [p['text'] for p in _ps]
_txt('lisnard', 'ecole', _ps[0]['text'], "Chèque-éducation progressif (même financement public, école publique ou privée) ; chefs d'établissement qui recrutent leurs équipes ; nouveaux enseignants recrutés comme contractuels mieux payés, choix du statut pour ceux en poste")
_so('lisnard', 'ecole', add=[NE_GO])

# --- review 60 : audit du 24/11 (24/11/2026) ; registre (audit du 24/11)
# Textes périmés ou non répercutés (règle : la source la plus récente du candidat prime et tous les textes la reprennent ; même forme pour
# les 8 ; un texte d'une proposition comptée comme reconfirmée n'est pas affiché « non reconfirmé »). Chaque source relue le 24/11.
#  - Mélenchon, environnement : effet annoncé aligné sur la proposition et le programme (« d'ici 2033 », L'Avenir en commun, chap. 1).
#  - Glucksmann, environnement : livret du 9/11 : 1 million de voitures électriques sur cinq ans, sans condition de ressources publiée (« ménages
#    modestes » retiré) ; coût de 6 Md€ annoncé par le candidat (AFP, 2/10), comme la fiche.
#  - Lisnard, économie : « entre 200 et 400 euros mensuels » pour 2 200 € net (Nouvelle Énergie, compte rendu BFMTV du 4/11), comme la fiche.
#  - Retailleau, école : effet annoncé chiffré par son camp (LR, « Éducation », 31/08 : +135 € net en début de carrière, environ +300 € au
#    cœur de carrière, plus de 3 Md€ par an en fin de quinquennat), même forme qu'Attal (« chiffrée à 2,5 Md€ par son équipe »).
#  - Zemmour, rayonnement : effet annoncé tiré d'un agrégateur (« environ 3 % du PIB ») remplacé par le programme de 2022 (p. 17 : 70 Md€ en
#    2030 ; 70 / 3 399 Md€ de PIB 2030 courant, scénario du PLF 2027, ≈ 2,1 %), marqué « (programme 2022) » comme chez Le Pen.
#  - Zemmour, santé : la suppression de l'AME est redite sur son site de 2026 (« Supprimer l'AME qui soigne les clandestins avec votre
#    argent », page « Nos priorités ») et comptée dans le total : version de 2026, précise, après la précise de 2026 déjà affichée.
#  - Zemmour, économie : impôts de production « verra disparaître les impôts de production » (discours de Toulon, 21/11, Capital, qui le
#    cite ; fiche comptée depuis le 23/11) : version de 2026, précise (instrument nommé et ce qui y change), à la place de la baisse de 30 Md€
#    de 2022 ; seule précise de 2026 du thème, placée en tête (règle d'ordre, S106).
#  - Retailleau, économie : « impôts de production supprimés » (fiche 14 du plan du 12/10, 15 Md€) = mesure n° 34 de son site (11/09) : C3S
#    supprimée, forfait social refondu, part industrielle de la CFE exonérée (la CVAE est déjà supprimée par la loi) ; texte aligné sur la fiche.
def _ind(cid, th):
    o = OVR.get((cid, th))
    if o and 'indicator' in o: return o['indicator']
    v = None
    for f in ('life-a.json', 'life-b.json', 'life-eco.json'):
        for t in J(f)['life'].get(cid, []):
            if t['theme'] == th: v = t.get('indicator')
    return html.unescape(v) if v else v
def _setind(cid, th, old, new):
    assert old in (_ind(cid, th) or ''), (cid, th, _ind(cid, th))
    OVR.setdefault((cid, th), {})['indicator'] = new
_setind('melenchon', 'environnement', "en 2030", "−65 % d'émissions de gaz à effet de serre d'ici 2033")
_setind('glucksmann', 'environnement', "ménages modestes", "1 million de voitures électriques en leasing social sur cinq ans, coût annoncé de 6 Md€")
_setind('lisnard', 'economie', "250 à 400", "200 à 400 €/mois net pour un salaire de 2 200 € net (4/11), estimation du camp")
_setind('retailleau', 'ecole', "rapprochés de la moyenne européenne", "+135 € net par mois en début de carrière, environ +300 € au cœur de carrière ; plus de 3 Md€ par an selon son camp")
_setind('zemmour', 'rayonnement', "3 % du PIB", "Défense à 70 Md€ en 2030, environ 2,1 % du PIB (programme 2022)")
_ps = _cur('zemmour', 'sante'); assert [(p['text'], p['old']) for p in _ps][3] == ("Supprimer l'AME, hors aide médicale d'urgence", True) and not _ps[0]['old'], [(p['text'], p['old']) for p in _ps]
_put('zemmour', 'sante', _ps[:1] + [_p("Supprimer l'aide médicale d'État (AME)")] + _ps[1:3])
_so('zemmour', 'sante', add=[Z_PRIO])
_ps = _cur('zemmour', 'economie'); assert [p['text'] for p in _ps][2] == "Baisser de 30 Md€ supplémentaires les impôts de production" and [(p['verifiable'], p['old']) for p in _ps] == [(False, False), (False, False), (True, True), (True, True), (True, True)], [(p['text'], p['verifiable'], p['old']) for p in _ps]
_put('zemmour', 'economie', [_p("Supprimer les impôts de production")] + _ps[:2] + _ps[3:])
_so('zemmour', 'economie', add=[_s("Capital, discours d'É. Zemmour à Toulon : CSG et impôts de production (21/11)", 'https://www.capital.fr/economie-politique/votre-salaire-augmente-de-10-sans-rien-couter-a-votre-patron-ce-qu-eric-zemmour-veut-supprimer-pour-y-arriver-1532061')])
_txt('retailleau', 'economie', 'Supprimer les impôts de production, dans 30 Md€ de baisses pour les entreprises',
     "Supprimer la C3S, refondre le forfait social et exonérer la part industrielle de la CFE, dans 30 Md€ de baisses pour les entreprises")
_so('retailleau', 'economie', add=[_s("Site de Bruno Retailleau, mesure n° 34 « Réduire de 60 % le handicap fiscal de nos entreprises » (mise à jour du 11/09)", 'https://www.avecretailleau.fr/projet/mesure/reduire-de-60-le-handicap-fiscal-de-nos-entreprises-par')])

# --- review 61 : revue du 27/11 (27/11/2026) ; registre S426, S427 (résolus), S106, S428 (mis à jour), S437
# Même règle d'ordre et d'attribution pour les 8 (5 au plus ; 2026 d'abord, précises avant intentions, puis les plus récentes ; une proposition
# nouvelle se place après les précises de 2026 déjà affichées ; au-delà de 5, sort celle que la règle classe dernière, S106). Même test
# « précis ». Sources ouvertes du 26 au 27/11 (veille vérifiée du 27/11).
# Philippe, page « Santé » du site de campagne (mise en ligne le 26/11, présentée à l'Institut Curie) : santé, 4 → 5, dans l'ordre des
#  questions de la page ; précises (durée, chiffre, obligation nommée) : obligation de solidarité d'une semaine par an et, faute d'accord en un
#  an, installation conditionnée au départ d'un confrère dans les zones denses (questions 2 et 3, une proposition) ; 14 000 médecins formés
#  par an, 20 000 assistants médicaux et 10 000 infirmiers en pratique avancée (question 4) ; vaccinations obligatoires contre les
#  papillomavirus (filles et garçons) et contre la grippe (soignants, résidents d'Ehpad) (question 7, déjà annoncée le 24/11, S426). Après les
#  deux précises de 2026 affichées ; sortent les deux intentions (« mieux dépenser », « investir dans la formation des médecins ») et, au-delà
#  de 5 (S106) : bilans de santé mentale à six et douze ans, loi « Évin des écrans », Nutri-Score obligatoire, agences sanitaires divisées par
#  deux, hôpital, Assurance maladie, dépassements d'honoraires (intention), autres questions.
# Attal, audition par la Fédération française du bâtiment (19/11, compte rendu du site de campagne du 23/11) : logement, 4 → 5 ; silence de
#  l'administration valant accord après deux mois, recours contre les projets limités à 18 mois au total (précise : durées) ; après les trois
#  précises de 2026, avant l'intention. Pages de mesure du 2/08/2026 sur le même sujet (délai de deux mois « inscrit dans la Constitution »,
#  « un seul recours possible » pour « tout projet ») : la version la plus récente du candidat, celle du 23/11 pour la construction, prime.
# Zemmour, « Objectif Élysée 2027 » (CNews et Europe 1, 26/11) : suppression de la loi SRU et « 47 provinces » rapportées par Europe 1 sans
#  citation : un seul média, sans citation, règle d'attribution non remplie (comme les filières de RCF le 23/11) : textes inchangés (registre) ;
#  loi Pleven, associations, Arcom (libertés, thème plein de précises de 2026, l'Arcom déjà affichée) : non affichées (S106).
EP_SANTE = _s("Site de campagne d'Édouard Philippe, programme « Santé » (26/11)", EPPL + 'sante')
AT_FFB = _s("attalpresident.fr, audition par la Fédération française du bâtiment (23/11)", 'https://attalpresident.fr/actualites/gabriel-attal-federation-francaise-du-batiment-nation-de-proprietaires')
# Philippe
_ps = _cur('philippe', 'sante'); assert [(p['verifiable'], p['old']) for p in _ps] == [(True, False), (True, False), (False, False), (False, False)], [(p['text'], p['verifiable']) for p in _ps]
_put('philippe', 'sante', _ps[:2] + [
    _p("Obligation de solidarité : chaque médecin, au moins une semaine par an dans les zones qui manquent de soignants ; faute d'accord en un an, installation en zone dense conditionnée au départ d'un confrère"),
    _p("Former 14 000 médecins par an ; recruter 20 000 assistants médicaux et 10 000 infirmiers en pratique avancée"),
    _p("Vaccination obligatoire contre les papillomavirus, pour les filles et les garçons, et contre la grippe pour les soignants et les résidents d'Ehpad")])
_so('philippe', 'sante', add=[EP_SANTE])
# Attal
_ps = _cur('attal', 'logement'); assert [p['verifiable'] for p in _ps] == [True, True, True, False] and not any(p['old'] for p in _ps), [(p['text'], p['verifiable']) for p in _ps]
_put('attal', 'logement', _ps[:3] + [_p("Construction : sans réponse de l'administration en deux mois, le projet est accepté ; recours contre un projet limités à 18 mois au total")] + _ps[3:])
_so('attal', 'logement', add=[AT_FFB])

# --- review 62 : suite de la revue du 27/11 (27/11/2026) ; registre S437 (résolu), S106
# Zemmour, « Objectif Élysée 2027 » (CNews et Europe 1, 26/11), écouté dans la vidéo publiée par le candidat sur sa chaîne officielle
# (@EricZemmourOff, 26/11 ; même règle que ses comptes Instagram et le programme de 2022 : source du candidat, pour lui seul) :
#  - logement : « Nous allons supprimer la loi SRU » (59 min) : l'abrogation de la loi SRU, affichée comme proposition de 2022, est reconfirmée
#    en 2026 ; précise de 2026, placée avant l'intention de 2026 (règle d'ordre, S106) ; quiz : même texte et mêmes « Pour » et « Contre » que
#    Lisnard (même mesure), famille « Objectif de zéro artificialisation et quotas de logements sociaux » ;
#  - école : « il faut de la sélection partout à l'entrée de la 6e, à l'entrée de la […] 3e avec le brevet et au bac. Un vrai baccalauréat »
#    (38 min) : le brevet passé en 3e conditionne l'entrée au lycée ; le texte affiché (« Examen d'entrée en sixième et en seconde ; « véritable
#    baccalauréat » ») est cohérent : inchangé ;
#  - « 47 provinces » (fusion des départements et des régions) : libertés, thème plein de précises de 2026 : non affiché (S106) ; économies non
#    chiffrées : rien dans la liste non comptée, comme les provinces de Lisnard.
OFFICIEL_U['zemmour'] += ('https://www.youtube.com/watch?v=zplSsiIX7mc',)  # vidéo publiée par le candidat (@EricZemmourOff)
Z_CN26 = _s("Chaîne YouTube d'Éric Zemmour, « Éric Zemmour sur CNews » (Objectif Élysée 2027, 26/11)", 'https://www.youtube.com/watch?v=zplSsiIX7mc')
_ps = _cur('zemmour', 'logement'); assert [(p['verifiable'], p['old']) for p in _ps] == [(False, False), (True, True)] and _ps[1]['text'].startswith('Abroger la loi SRU'), [(p['text'], p['old']) for p in _ps]
_put('zemmour', 'logement', [dict(_ps[1], old=False), _ps[0]])
_so('zemmour', 'logement', add=[Z_CN26])
# Attal, catalogue du site de campagne (154 pages de mesures relues les 26 et 27/11 ; chaque page porte la date de l'annonce d'origine, S428) :
#  même règle d'ordre que pour les 8 (une proposition nouvelle après les précises de 2026 déjà affichées, 5 au plus, S106) ; dans les thèmes
#  pleins de précises de 2026 (sécurité, école, environnement, économie), rien n'entre ;
#  - libertés : l'intention « Grande réforme institutionnelle soumise au vote des Français » a son contenu publié (JDD, 2/08/2026 : 350 députés
#    au lieu de 577, 200 sénateurs au lieu de 348) : version précise, à sa place ; place libre : responsabilité budgétaire du gouvernement
#    (Le Parisien, 3/07/2026 : démission si les comptes dérivent trois ans de suite ; précise : durée) ;
#  - rayonnement (3 → 5), les plus récentes d'abord : Livre blanc de la défense dès 2027 avec revue des programmes d'équipement (Rencontres
#    d'Aix, 3/07/2026 ; précise : document et échéance), dépendance extra-européenne des équipements militaires au moins divisée par deux
#    (Eurosatory, 16/06/2026 ; précise : chiffre) ; au-delà de 5 (S106) : saisie des avoirs russes gelés (annonce du 5/03/2025), dôme de fer et
#    DARPA européens, fonds d'investissement dans la défense (intentions) ;
#  - logement : « loi de programmation pour le logement sur cinq ans, d'abord pour la rénovation énergétique » (Batimat, 28/09/2026 : construction,
#    rénovation, formation des artisans ; « dès 2027 », FFB, 23/11/2026) : texte élargi à sa place (quiz aligné) ;
#  - santé : dépistage des PFAS dans les captages d'eau potable : plan eau, thème environnement (plein) : non affiché.
ATP = 'https://attalpresident.fr/programme/mesures/'
_ps = _cur('attal', 'libertes'); assert [p['verifiable'] for p in _ps] == [True, True, True, False] and _ps[3]['text'] == "Grande réforme institutionnelle soumise au vote des Français", [(p['text'], p['verifiable']) for p in _ps]
_put('attal', 'libertes', _ps[:3] + [_p("Réforme institutionnelle soumise au vote des Français : 350 députés au lieu de 577, 200 sénateurs au lieu de 348"),
                                     _p("Responsabilité budgétaire : un ministre qui ne tient pas son budget quitte ses fonctions ; le gouvernement démissionne si les comptes dérivent trois ans de suite")])
_so('attal', 'libertes', add=[_s("attalpresident.fr, mesure « 350 députés et 200 sénateurs » (JDD, 2/08)", ATP + 'trois-cent-cinquante-deputes'),
                              _s("attalpresident.fr, mesure « Responsabilité budgétaire du gouvernement » (Le Parisien, 3/07)", ATP + 'responsabilite-budgetaire-gouvernement')])
_ps = _cur('attal', 'rayonnement'); assert len(_ps) == 3 and all(p['verifiable'] and not p['old'] for p in _ps), [p['text'] for p in _ps]
_put('attal', 'rayonnement', _ps + [_p("Nouveau Livre blanc de la défense dès 2027, avec une revue complète des programmes d'équipement"),
                                    _p("Diviser au moins par deux la part des équipements militaires achetés en Europe qui dépendent de chaînes logistiques hors d'Europe (près de 10 %)")])
_so('attal', 'rayonnement', add=[_s("attalpresident.fr, mesure « Livre blanc de la défense » (Rencontres d'Aix, 3/07)", ATP + 'livre-blanc-defense-2027'),
                                 _s("attalpresident.fr, mesure « Diviser par deux la dépendance militaire » (Eurosatory, 16/06)", ATP + 'diviser-par-deux-dependance-militaire')])
_txt('attal', 'logement', 'Loi de programmation sur cinq ans pour la rénovation énergétique',
     "Loi de programmation du logement sur cinq ans dès 2027, d'abord pour la rénovation énergétique (construction, rénovation, formation des artisans)")
_so('attal', 'logement', add=[_s("attalpresident.fr, mesure « Loi de programmation pour le logement » (Batimat, 28/09)", ATP + 'loi-programmation-logement')])

# (30) Même test « précis » pour une même formulation, appliqué à toutes les propositions affichées (y compris celles réécrites plus haut) :
# un changement de droit nommé (sortie du commandement intégré de l'OTAN, fin du droit de veto, mandat de l'ONU obligatoire, instrument ou
# accord nommé et ce qui y change) est précis ; un objectif, une orientation ou une création sans paramètre (plan, pôle, fonds) reste une intention.
# Chaque entrée doit servir (merge échoue sinon) : review 34, entrées des propositions retirées ou réécrites ôtées (blocage des réseaux sociaux
# et contrôle du Conseil constitutionnel, déjà hors affichage ; FED-EDIP-SAFE, contribution à l'UE de Retailleau : S106 ; pays sûrs : texte réécrit).
VFLIP = {"Fonds national d'acquisition foncière": False,
         "commandement intégré de l'OTAN": True, "Sortir de l'OTAN": True,
         "Supprimer le droit de veto au sein de l'UE": True, "Aucune intervention militaire sans mandat de l'ONU": True,
         "Accord UE-Mercosur : en exclure l'élevage": True}

# (17) Étiquette d'efficacité calculée à partir des lectures : chaque lecture (texte exact, partagé par tous les candidats qui ont ce type de
# proposition) a un niveau, au regard de l'effet recherché par ce type de proposition : « prouvee » (les évaluations montrent l'effet recherché),
# « mitigee » (effet partiel, faible ou contrasté, obtenu avec un effet contraire notable, ou montré seulement pour une mesure voisine),
# « non_demontree » (pas d'effet, effet inverse, ou seulement un coût mesuré), « pas_d_etude » (ABSENT : la lecture constate l'absence
# d'évaluation) ; None : la lecture ne donne qu'un fait (droit existant, situation de départ). Étiquette d'un thème : aucune lecture d'étude
# ni constat d'absence → « pas d'étude » ; toutes les lectures au même niveau → ce niveau ; sinon « mitigée » (preuves partielles ou contrastées).
# Décision du 31/10 (option b, symétrique) : une étiquette extrême, « prouvée » comme « non démontrée », ne tient pas sur une seule lecture
# quand une autre lecture du même thème constate l'absence d'évaluation.
PROUV, MITIG, NONDEM, ABSENT = 'prouvee', 'mitigee', 'non_demontree', 'pas_d_etude'
NIV = {
 # sécurité
 PP: MITIG, PLACES: NONDEM, CASSE: ABSENT, HEN.strip(): NONDEM, MIN: NONDEM, CEF: ABSENT, DECH: ABSENT, RECO: ABSENT, EXPUL: NONDEM, GILL: MITIG,
 "Régulation carcérale : pas d'évaluation française identifiée.": ABSENT,
 "Cagoule en manifestation : délit depuis 2019.": None,
 "Pointage lors des manifestations : non évalué.": ABSENT,
 "Plateformes : amendes jusqu'à 6 % du chiffre d'affaires mondial et suspension temporaire du service déjà prévues par le règlement européen sur les services numériques ; effet non évalué.": ABSENT,
 CIOTTI: MITIG,  # review 38 : mesure voisine (Le Pen : autre motif ; Philippe : autre instrument)
 # santé
 "Incitations financières à l'installation : effet modéré à court terme, très faible à long terme (Irdes). Aides jugées mal ciblées (Cour des comptes, 2024).": MITIG,
 "Restrictions d'installation des infirmières en zones sur-denses : meilleure répartition (Irdes, 2022). Régulation des médecins non évaluée en France ; la Cour des comptes la juge faisable.": MITIG,
 "Prévention : résultats français « médiocres » malgré des dépenses comparables à celles des voisins (Cour des comptes, 2021).": None,
 "Propositions non chiffrées.": None,
 "Former plus de médecins : des études qui durent jusqu'à 12 ans, et une hausse qui ne garantit pas leur répartition sur le territoire (Cour des comptes, 2024).": MITIG,
 "Maisons de santé : +3,4 jeunes généralistes pour 100 000 habitants par rapport aux territoires témoins (Irdes, 2020).": PROUV,
 "Fin de la T2A : pas d'évaluation identifiée.": ABSENT,
 "Coopération médecin-infirmière Asalée : patientèle +6,6 %, consultations inchangées, qualité non mesurée (Irdes, 2019). La délégation aux pharmaciens est peu évaluée.": MITIG,
 "Jour de carence (fonction publique, 2012-2013) : absences de deux jours −50 %, absences d'une semaine à trois mois +25 %, total inchangé (Insee, 2017).": NONDEM,
 "Aides à l'installation : au moins 15 dispositifs, 205 M€ en 2023 ; plusieurs jugées coûteuses et inefficaces, d'autres utiles (Cour des comptes, 2025).": MITIG,
 "Médecins salariés par l'État et obligation de garde : pas d'évaluation française identifiée.": ABSENT,
 AME: NONDEM,
 DENT: MITIG,  # review 37 : renoncement plus fréquent sans complémentaire, peu de nouveaux patients quand le reste à charge disparaît
 BILAN: None, COCH: MITIG,  # review 38 : bilan des 18-25 ans = situation de départ ; Cochrane = adultes, mesure voisine
 # école
 PARC: MITIG, DD: MITIG, SAL: MITIG, EXAM: MITIG, EX1: PROUV, GN: NONDEM, RED: NONDEM, AUTO: MITIG, CHEQ: MITIG, CARTE: MITIG, MIXITE: MITIG, PETITES: MITIG,
 "Uniforme : climat amélioré selon 36% des directeurs, effet quasi nul sur les résultats (ministère, 2026).": MITIG,
 "Établissements pour élèves exclus (2010) : résultats mitigés, un quart des élèves sans solution en 2012, abandonnés (inspections, 2012).": MITIG,
 "Orientation : des réunions avec le chef d'établissement pour les élèves faibles de 3e et leurs parents ont réduit redoublement et décrochage de 25 à 40 % (essai aléatoire, France, 2017).": PROUV,
 "Amendes aux parents d'absentéistes : sans lien avec le niveau d'absences (pays de Galles, 2018) ; pas d'évaluation française.": NONDEM,
 FORM: MITIG,  # review 38 : écoles privées américaines, mesure voisine
 # environnement
 EPR: MITIG, RTE: MITIG, VE: MITIG,
 "Marché carbone des carburants (en place en 2028) : +10 à 15 c€ par litre à son entrée en vigueur (Institut Montaigne, 2025) ; taxe carbone suédoise : émissions des transports −11 % (2019).": MITIG,
 "RTE : scénarios sans nouveau nucléaire plus coûteux, de l'ordre de 10 Md€/an (jusqu'à 20 dans certaines variantes).": MITIG,
 "HCC 2026 : baisse requise >4 %/an, contre −2,1 % en 2025.": None,
 "HCC 2026 : France « pas prête », plan d'adaptation sous-financé, risque de « maladaptation ». Aucune évaluation d'un fonds unique d'adaptation.": ABSENT,
 "HCC 2026 : émissions −2,1 % en 2025, un rythme qui doit au moins doubler ; leasing social et MaPrimeRénov' jugés sous-dimensionnés.": None,
 # logement
 RENO: MITIG, SRU: NONDEM,
 VISALE: MITIG, DPE_ABS: ABSENT, DPE_CAE: None,  # review 38
 "Cour des comptes : la crise exige d'accroître durablement l'offre.": None,
 "Aides à l'accession : environ 15 % de ménages réellement déclenchés, forte aubaine ; PTZ associé à +7 % sur le prix des terrains (IPP, 2016).": NONDEM,
 "Encadrement des loyers : loyers −2 à −4 %. Effet sur l'offre non documenté en France, négatif à moyen terme dans la littérature internationale (Cour des comptes, 2026).": MITIG,
 "Crédit d'impôt sur les intérêts d'emprunt (TEPA, 2007) : 1,1 Md€ en 2009, « peu d'effets sur l'accession à la propriété » (Sénat, 2010).": NONDEM,
 # libertés
 "Voile interdit à l'école : diplômes des filles de culture musulmane en hausse après 1994 (IZA, 2019) ; après 2004, aucun gain de plus (IZA, 2019) ou scolarité des filles en baisse (APSR, 2020) ; aucune étude sur l'université, le sport ni les bâtiments publics.": MITIG,
 "Voile interdit à l'école : diplômes des filles de culture musulmane en hausse après 1994 (IZA, 2019) ; après 2004, aucun gain de plus (IZA, 2019) ou scolarité des filles en baisse (APSR, 2020) ; aucune étude sur l'université ni sur les dissolutions.": MITIG,
 RIC: MITIG, VOTE16: MITIG, SUISSE: MITIG, RIP: None, SECU: ABSENT, CSM: None,
 "Aucune évaluation empirique identifiée de l'effet des ordonnances ou du lien parquet-exécutif sur l'efficacité de l'action publique.": ABSENT,
 "Convention climat : 10 % des propositions reprises telles quelles, 53 % rejetées (Courant, 2021).": MITIG,
 "Proportionnelle : pas d'évaluation française récente identifiée.": ABSENT,
 PRIM: ABSENT,
 INELIG: None, PLEVEN: ABSENT,  # review 38 : droit existant et projet de loi (fait) ; fait chiffré et constat d'absence d'évaluation
 # économie
 IPROD: NONDEM, TEPA: NONDEM, CODE: ABSENT, CU: MITIG, IA: NONDEM,
 LIVRET: NONDEM,  # review 38 : même type d'instrument (avantage fiscal à l'épargne investie dans les jeunes entreprises)
 "Règle d'or : déficit réduit de 1,2 à 1,5 point de PIB selon un sous-groupe d'études, effet plus faible avec les meilleures méthodes (30 études, ZEW, 2016) ; Allemagne, dette de 81 % à 58 % du PIB (2010-2019), 60 Md€ d'emprunts annulés (2023).": MITIG,
 "Incertitude politique : suivie de moins d'investissement (États-Unis), de production et d'emploi (12 pays), sans preuve de causalité (2016) ; règle de stabilité fiscale non évaluée.": MITIG,
 "Lois Egalim : efficacité économique difficile à établir, contrats écrits peu appliqués ; part agricole du prix au détail en hausse en 2021-2023 (Assemblée nationale, 2025).": MITIG,
 "Régularisation liée à un contrat de travail (Espagne, 2005, ≈ 600 000 personnes) : cotisations +4 000 € par personne et par an, salaires des natifs peu qualifiés du secteur déclaré en hausse, pas d'afflux d'immigration mesuré, retour partiel au travail non déclaré (2025) ; délinquance des régularisés −0,6 point (Italie, 2017).": MITIG,
 "Chômage plus court de 12 %, mais emplois peu durables (Dares, 2025).": MITIG,
 "Experts SMIC (2025) : risque pour l'emploi peu qualifié, SMIC à 62,5 % du médian.": MITIG,
 "Bozio-Wasmer (2024) : supprimer ces exonérations sans recyclage coûterait ~61 000 emplois.": MITIG,
 "CAE (2021) : héritage très concentré, 35-40 % échappe à l'impôt, ~12 Md€ récupérables ; effets économiques non évalués faute de données fiables.": ABSENT,
 # rayonnement
 VED: MITIG, UEU: None, FIN: MITIG, DOUANE: NONDEM, SCH: NONDEM,
 MERCO: MITIG,  # review 38 : projection avant signature
 "Pas d'évaluation publique de cet objectif.": ABSENT,
 "Pas d'évaluation publique de l'effet d'une dénonciation de l'accord de 1968 sur les relations ou l'influence de la France.": ABSENT,
 "Cour des comptes européenne (2024), plan de relance commun : absorption en retard, 24 % des résultats attendus manquants ; France au-dessus de la moyenne.": MITIG,
}
LECT = sorted(NIV, key=len, reverse=True)
def niveau(ev, ou):
    """Étiquette d'un thème à partir de ses lectures : chaque morceau du texte doit être une lecture connue (sinon le pipeline échoue)."""
    i, lv = 0, []
    while i < len(ev):
        if ev[i] == ' ': i += 1; continue
        k = next((k for k in LECT if ev.startswith(k, i)), None)
        assert k, f"life.py : lecture sans niveau ({ou}) : {ev[i:i + 90]!r}"
        if NIV[k]: lv.append(NIV[k])
        i += len(k)
    return 'pas_d_etude' if not lv else lv[0] if len(set(lv)) == 1 else 'mitigee'

# --- review 68 : thème « Solidarités » (27/11/2026) ; registre S331 (résolu)
# Arbitrage (S331, délégation du porteur du 27/10 et demande du 27/11) : règle « une proposition dans un seul thème, le plus précis » (S117).
# Aucun des huit thèmes n'était le plus précis pour la famille, l'enfance, le handicap, les aidants et les minima sociaux ; les repères « social »
# (pauvreté, RSA, non-recours, fécondité : data/baseline.json) existaient déjà. Classer ces propositions en « économie » les aurait mises en
# concurrence, par la règle d'ordre, avec des propositions sans rapport (SMIC, 35 heures) ; d'où un 9e thème, « social » (« Solidarités »), même
# champ pour les 8 : famille et petite enfance, protection de l'enfance, handicap, proches aidants, minima sociaux et conditions d'accès aux
# prestations. Restent dans leur thème : une mesure qui vise d'abord le logement (APL, logement social, prêts pour acheter), l'école (AESH), la
# santé, une sanction (prestations retirées après une condamnation ou pour les parents de délinquants), les retraites (majoration pour enfants,
# épargne retraite exceptée quand elle est versée à la naissance). Données : data/life-social.json ; sources ouvertes le 27/11 (citations au
# registre). Règle d'ordre (S106) : 2026 d'abord, précises avant intentions, puis les plus récentes (date de la dernière annonce du candidat ;
# une page dont seule la mise à jour est datée passe après les annonces datées, sauf si la veille l'a vue paraître, comme la page « Handicap »
# de Philippe le 20/11, précédent de sa page « Logement ») ; à égalité, l'ordre de la source. Hors affichage : registre S331.
OFFICIEL['le-pen'] += ('marinelepen.com',)  # site de campagne de la candidate
MEDIAS += ('la-croix.com',)

# --- review 69 : revue du 29/11 (29/11/2026) ; registre S331 (suite)
# Attal : 19 pages de mesures mises en ligne le 27/11 au soir (173 au catalogue), datées de leur annonce d'origine ; règle du catalogue (S428) :
#  une proposition nouvelle après les précises de 2026 déjà affichées, 5 au plus. Solidarités : « Former 200 000 professionnels de la petite
#  enfance d'ici 2030 » (page « Travail et salaires », 29/09 ; précise : nombre et échéance) remplace l'intention « solidarité à la source »
#  (S331, hors affichage). Thèmes pleins de précises de 2026 (sécurité, école, environnement, libertés, économie, rayonnement) : rien n'entre
#  (épreuves terminales au bac, renforts dans les zones de grands passages, Conseil supérieur de la magistrature, marchés publics européens,
#  leasing pour les travailleurs de première ligne, salons du chiot) ; santé : l'intention sur l'infertilité (10/10) passe après les trois
#  intentions affichées (S106).
_ps = _cur('attal', 'social'); assert [p['verifiable'] for p in _ps] == [True, True, True, True, False] and _ps[4]['text'].startswith("« Solidarité à la source »"), [p['text'] for p in _ps]
_put('attal', 'social', _ps[:4] + [_p("Former 200 000 professionnels de la petite enfance d'ici 2030 pour ouvrir de nouvelles places d'accueil")])
_so('attal', 'social', add=[_s("attalpresident.fr, former 200 000 professionnels de la petite enfance (29/09)", ATP + 'former-200000-professionnels-petite-enfance')])
# Lisnard : « Plus faible salaire à temps plein supérieur d'au moins 500 € au revenu d'assistance » était déjà affiché en « économie » (même
#  proposition, S117 : un seul thème ; celui où elle était affichée est gardé) : retirée de « Solidarités » ; place libre : l'intention
#  « allocation sociale unique » (meeting de Saint-Raphaël, 3/07 ; pourcentage non publié), la plus récente des deux intentions (S331).
_ps = _cur('lisnard', 'social'); assert _ps[1]['text'].startswith('Plus faible salaire à temps plein') and len(_ps) == 4, [p['text'] for p in _ps]
_put('lisnard', 'social', _ps[:1] + _ps[2:] + [_p("Allocation sociale unique regroupant les aides sociales, plafonnée à un pourcentage du SMIC", False)])

# --- review 71 : livret universitaire de Retailleau (01/12/2026), registre S440
_RD = _s("avecretailleau.fr, « Rendre à l'université sa grandeur », novembre 2026", 'https://www.avecretailleau.fr/api/media/file/LR_Rendre%20a%CC%80%20luniversite%CC%81%20sa%20grandeur%20v261126%20(1).pdf')
_ps = _cur('retailleau', 'ecole'); assert len(_ps) == 5 and _ps[-1]['text'].startswith('Au moins un internat disciplinaire')
_put('retailleau', 'ecole', _ps[:4] + [_p('Université : environ 1 000 € par an en licence et 2 500 € en master pour les résidents en France, avec exonérations sur critères de ressources ou de mérite')])
_so('retailleau', 'ecole', add=[_RD])
_ps = _cur('retailleau', 'rayonnement'); assert _ps[1]['text'].startswith("Diviser par deux le flux d'étudiants étrangers")
_put('retailleau', 'rayonnement', _ps[:1] + [_p("Ramener le nombre d'étudiants étrangers à environ 200 000 ; droits de 11 000 à 13 000 € par an hors Union européenne, sauf exonérations ciblées")] + _ps[2:])
_so('retailleau', 'rayonnement', add=[_RD])

# --- review 74 : Attal, objectif de formation à l'IA (05/12/2026), registre S449
_txt('attal', 'economie', "Former à l'IA toute la population active, 30 millions d'actifs, avec les crédits du CPF et de France Travail", "Former 20 millions d'actifs à l'IA en trois ans")
_so('attal', 'economie', add=[_s('attalpresident.fr, débat Adopt IA du 4/12/2026', 'https://attalpresident.fr/actualites/gabriel-attal-grand-gagnant-debat-ia')])

# --- review 75 : Le Pen, reconnaissance de l'État de Palestine et OTAN (06/12/2026), registre S448
_txt('le-pen', 'rayonnement', "Sortir du commandement intégré de l'OTAN", "Sortir du commandement intégré de l'OTAN, sans quitter l'alliance ni renoncer à la défense collective (article 5)")
_ps = _cur('le-pen', 'rayonnement'); assert len(_ps) == 3
_put('le-pen', 'rayonnement', _ps + [_p("Revenir sur la reconnaissance de l'État de Palestine par la France ; la rétablir si cet État n'est plus, selon elle, aux mains du Hamas")])
_so('le-pen', 'rayonnement', add=[
    _s('LCP, déclaration sur la reconnaissance de la Palestine (3/12/2026)', 'https://lcp.fr/actualites/si-elle-est-elue-marine-le-pen-promet-de-revenir-sur-la-reconnaissance-par-la-france-d'),
    _s('TF1 Info, entretien sur LCI (5/12/2026)', 'https://www.tf1info.fr/politique/elections/presidentielle/en-bref-presidentielle-2027-ce-qu-il-faut-retenir-de-l-interview-de-marine-le-pen-a-lci-2480159.html'),
])

# --- review 76 : propositions des 6–8/12 (09/12/2026), registre S106, S370, S453 et S454
_ps = _cur('glucksmann', 'libertes'); assert len(_ps) == 5
_put('glucksmann', 'libertes', _ps[2:] + [_p("Instaurer la proportionnelle intégrale aux législatives avant toute dissolution de l'Assemblée nationale"), _p("Supprimer le 49.3 et généraliser le référendum d'initiative citoyenne délibératif")])
_so('glucksmann', 'libertes', add=[_s('TF1 Info, meeting de R. Glucksmann (6/12/2026)', 'https://www.tf1info.fr/politique/elections/presidentielle/en-bref-presidentielle-2027-ce-qu-il-faut-retenir-du-premier-grand-meeting-de-raphael-glucksmann-2480242.html')])
_txt('zemmour', 'libertes', "Supprimer l'Arcom, le régulateur de l'audiovisuel", "Privatiser tout l'audiovisuel public ; supprimer l'Arcom et les règles de répartition du temps de parole")
_so('zemmour', 'libertes', add=[_s("Public Sénat, Grand oral de l'Association de la presse présidentielle (7/12/2026)", 'https://www.publicsenat.fr/actualites/politique/en-direct-suivez-le-grand-oral-des-candidats-a-la-presidentielle-sur-la-liberte-dinformer')])
_ps = _cur('le-pen', 'economie'); assert len(_ps) == 5 and _ps[-1]['text'].startswith('Limiter à une rupture')
_put('le-pen', 'economie', _ps[:4] + [_p("Rendre gratuits les services bancaires essentiels et interdire les frais abusifs sur les incidents mineurs")])
_so('le-pen', 'economie', add=[_s('Euronews, propositions de M. Le Pen sur les frais bancaires (8/12/2026)', 'https://fr.euronews.com/2026/12/08/cette-derive-doit-cesser-marine-le-pen-sattaque-aux-frais-abusifs-des-banques'),
    _s('RTL, détail des services bancaires et du gain annoncé (8/12/2026)', 'https://www.rtl.fr/actu/politique/des-millions-d-honnetes-gens-doivent-payer-des-frais-exorbitants-ce-que-marine-le-pen-veut-imposer-aux-banques-si-elle-est-elue-7900705161')])

# --- review 77 : Grand oral de France Industrie (10/12/2026), registre S106 et S447
MEDIAS += ('lemonde.fr', 'valeursactuelles.com')
_ps = _cur('le-pen', 'ecole'); assert len(_ps) == 5 and _ps[-1]['text'] == 'Salaires des enseignants +3 % par an' and _ps[-1]['old']
_put('le-pen', 'ecole', _ps[:2] + [_p("Organiser un collège modulaire dès la 4e, avec des filières professionnelles et technologiques ouvertes aussi aux élèves les mieux classés")] + _ps[2:4])
_so('le-pen', 'ecole', add=[_s('Valeurs actuelles, Grand oral de France Industrie (2/12/2026)', 'https://www.valeursactuelles.com/economie/sirene-tacle-antiseche-les-candidats-a-la-presidentielle-face-aux-patrons-de-lindustrie')])
_ps = _cur('le-pen', 'environnement'); assert len(_ps) == 5 and _ps[-1]['text'].endswith("quitter le marché européen de l'électricité") and _ps[-1]['old']
_put('le-pen', 'environnement', _ps[:1] + [_p("Remplacer par référendum le principe de précaution de la Charte de l'environnement par un principe de réparation")] + _ps[1:4])
_so('le-pen', 'environnement', add=[_s('Le Monde avec AFP, Grand oral de France Industrie (2/12/2026)', 'https://www.lemonde.fr/election-presidentielle-2027/article/2026/12/02/environnement-marine-le-pen-veut-un-referendum-pour-retirer-le-principe-de-precaution-dans-l-objectif-de-modifier-la-constitution_6817558_6205049.html')])

# --- review 78 : calendrier et votations d'Édouard Philippe (10/12/2026), registre S106 et S457
_txt('philippe', 'libertes', "Une vingtaine d'ordonnances, session extraordinaire en juillet 2027", "Engager une vingtaine de textes dans les 180 premiers jours ; recours aux ordonnances envisagé pour certaines réformes")
_rem('philippe', 'libertes', 'Réviser la composition du CSM, « devoir de redevabilité » envers les victimes')
_put('philippe', 'libertes', _cur('philippe', 'libertes') + [_p("Soumettre chaque année de grandes orientations au vote des Français, selon des modalités non précisées")])
_so('philippe', 'libertes', add=[_s('Sud Radio avec AFP, extraits du Pari de la vérité (9/12/2026)', 'https://www.sudradio.fr/societe/presidentielle-edouard-philippe-le-pari-de-la-verite-livre-pour-rebondir')])

# --- review 85 : cahier de campagne de Glucksmann, trains des 18-25 ans de Le Pen, plans thématiques de Mélenchon (22/12/2026), registre S106, S470 et S473
# Règle d'ordre (S106) : 5 par thème ; d'abord 2026, puis les précises, puis les plus récentes ; à égalité, l'ordre affiché est gardé.
# Glucksmann, cahier de campagne de décembre. Économie : « 100 produits du quotidien à prix coûtant » (précise : nombre et règle de prix nommés)
#  entre, l'intention « Buy European Act » sort ; « transparence totale sur les marges de l'agroalimentaire » (intention, aucun changement de droit
#  nommé) : thème plein de précises de 2026, non affichée. Environnement : pass mobilité à 1 € par jour (précise : prix et âge ; livret du 9/11,
#  périmètre donné en décembre) entre après les précises de 2026 ; la proposition non reconfirmée « Loi climat » (2025) sort.
_CN = _s('Campagne de R. Glucksmann, « Cahier de Noël » (glucks2027.fr, décembre)', 'https://cahierdenoel.glucks2027.fr/wp-content/plugins/cahierdenoel-contenu/fichiers/cahier-de-noel-glucks-2027.pdf')
_ps = _cur('glucksmann', 'economie'); assert len(_ps) == 5 and _ps[4]['text'].startswith('« Buy European Act »') and not _ps[4]['verifiable'] and all(p['verifiable'] and not p['old'] for p in _ps[:4])
_put('glucksmann', 'economie', _ps[:4] + [_p("100 produits du quotidien vendus à prix coûtant")])
_so('glucksmann', 'economie', add=[_CN])
_ps = _cur('glucksmann', 'environnement'); assert len(_ps) == 5 and _ps[4]['old'] and _ps[4]['text'].startswith('Loi climat') and not _ps[3]['verifiable'] and all(p['verifiable'] for p in _ps[:3])
_put('glucksmann', 'environnement', _ps[:3] + [_p("Pass mobilité à 1 € par jour pour les moins de 25 ans : trains et transports urbains")] + _ps[3:4])
_so('glucksmann', 'environnement', add=[_CN])
# Le Pen, même test pour la mesure du même type : places invendues des trains ouvertes aux 18-25 ans (CNews et Europe 1, 15/10/2026 ; précise :
#  âge et mécanisme nommés ; jusque-là en liste non comptée seulement) entre après les précises de 2026 ; « Stopper l'éolien » (2022, non
#  reconfirmée) sort.
_ps = _cur('le-pen', 'environnement'); assert len(_ps) == 5 and _ps[4]['old'] and _ps[4]['text'].startswith("Stopper l'éolien") and [p['verifiable'] for p in _ps[:4]] == [True, True, False, False]
_put('le-pen', 'environnement', _ps[:2] + [_p("Permettre aux 18-25 ans de voyager en train sur les places invendues de la SNCF")] + _ps[2:4])
_so('le-pen', 'environnement', add=[_s('CNews, Le Pen et la jeunesse (15/10)', 'https://www.cnews.fr/france/2026-10-15/parcoursup-aides-pour-les-transports-que-propose-concretement-marine-le-pen-en')])
# Mélenchon, plans thématiques datés (handicap et eau le 1/12, laïcité le 8/12, sport le 11/12) : thèmes pleins de précises de 2026, les annonces
#  précises plus récentes remplacent les moins récentes (précédent du 9/12). Solidarités : statut de salarié en ESAT et pass Sport à 200 € entrent ;
#  sortent les deux dernières affichées du plan « féminisme » (page sans date). Logement : logements neufs tous accessibles et abonnement d'eau
#  supprimé entrent ; sortent, parmi les trois propositions du plan du 24/09, les deux dernières affichées (quiz aligné). Libertés : abrogation du
#  concordat entre ; sort la dernière affichée des propositions du programme du 6/11, le droit du sol intégral.
_PLAN = 'https://melenchon2027.fr/programme/plans-thematiques/'
_PH = _s("Mélenchon 2027, plan « Comment nous allons lever les obstacles à l'accès aux droits et en finir avec le validisme » (1/12)", _PLAN + 'handicap/')
_PE = _s("Mélenchon 2027, plan « Comment nous allons faire de l'eau un bien commun » (1/12)", _PLAN + 'eau/')
_PL = _s("Mélenchon 2027, plan « Comment nous allons remettre la laïcité au service de l'émancipation » (8/12)", _PLAN + 'laicite/')
_PS = _s("Mélenchon 2027, plan « Comment nous allons défendre un sport populaire » (11/12)", _PLAN + 'sport/')
_ps = _cur('melenchon', 'social'); assert len(_ps) == 5 and _ps[3]['text'].startswith('Majoration des allocations familiales') and _ps[4]['text'].startswith('Allocation de soutien familial')
_put('melenchon', 'social', _ps[:3] + [_p("Donner le statut de salarié aux travailleurs handicapés des ESAT"),
                                       _p("Porter le pass Sport à 200 € et l'ouvrir aux enfants de 3 à 18 ans et aux adultes à faibles revenus")])
_so('melenchon', 'social', add=[_PH, _PS])
_ps = _cur('melenchon', 'logement'); assert [p['text'] for p in _ps[1:3]] == ['200 000 logements publics par an pendant cinq ans', 'Plafonner les meublés touristiques à 60 jours par an'] and len(_ps) == 5
_put('melenchon', 'logement', _ps[:1] + _ps[3:] + [_p("Imposer 100 % de logements accessibles dans les constructions neuves, en revenant sur la loi ELAN de 2018"),
                                                    _p("Eau : supprimer l'abonnement et rendre gratuits les premiers mètres cubes")])
_so('melenchon', 'logement', add=[_PH, _PE])
_ps = _cur('melenchon', 'libertes'); assert len(_ps) == 5 and _ps[4]['text'].startswith('Droit du sol intégral')
_put('melenchon', 'libertes', _ps[:4] + [_p("Abroger le concordat d'Alsace-Moselle pour les cultes et le statut scolaire particulier")])
_so('melenchon', 'libertes', add=[_PL])

# --- review 86 : portée de la carte scolaire, aides de Lisnard et stabilité fiscale d'Attal (28/12/2026)
# L'ASPA reste au montant actuel. Les quatre autres propositions attribuées à Lisnard sont conservées.
_ps = _cur('lisnard', 'social')
assert len(_ps) == 4 and _ps[0]['text'].endswith('au moins dix ans')
assert _cur('lisnard', 'ecole')[3]['text'] == 'Supprimer la carte scolaire en ville'
_so('lisnard', 'ecole', add=[_s('Capital, entretien à Valeurs actuelles (27/12/2026)', 'https://www.capital.fr/economie-politique/carte-scolaire-supprimee-en-ville-tirage-au-sort-pour-les-ecoles-trop-demandees-ce-que-prevoit-david-lisnard-1532911')])
assert _cur('attal', 'economie')[1]['text'].startswith('Loi de stabilité fiscale et normative de cinq ans')
_so('attal', 'economie', add=[_s('Gabriel Attal, loi de paix fiscale et normative sur cinq ans (27/08/2026)', 'https://attalpresident.fr/programme/mesures/loi-de-stabilite-fiscale')])

# --- review 86 : nucléaire, même test pour les huit (28/12/2026 ; S106, S479)
# Une proposition précise passe devant les intentions. La PPE (11/02) est antérieure à la climatisation (15/11).
MEDIAS += ('lejdd.fr',)
_ps = _cur('le-pen', 'environnement')
assert [p['verifiable'] for p in _ps] == [True, True, True, False, False]
assert _ps[3]['text'].startswith('Climatiser toutes les écoles') and _ps[4]['text'] == "S'opposer à la PPE 2026, dont elle estime le coût à 300 Md€"
_put('le-pen', 'environnement', _ps[:3] + [_p('Prolonger les réacteurs existants à 60 ans et plus et lancer 14 à 20 nouveaux EPR2'), _ps[3]])
_so('le-pen', 'environnement', add=[_s('Le JDD, Aliénor Trouvé, les programmes des candidats sur le nucléaire (9/12/2026)',
    'https://www.lejdd.fr/politique/nucleaire-que-proposent-les-candidats-a-la-presidentielle-190899')])

# --- review 87 : entretien institutionnel de Lisnard, propositions déjà affichées (29/12/2026)
MEDIAS += ('legrandcontinent.eu',)
_so('lisnard', 'libertes', add=[_s('Le Grand Continent, entretien de David Lisnard (28/12/2026)',
    'https://legrandcontinent.eu/fr/2026/12/28/comment-david-lisnard-veut-presider-la-france-entretien-exclusif/')])

# --- review 91 : Vie quotidienne, sélection stable pour les huit (2/01/2027) ; S106, S476, S480, S481
# Les textes fournis sont les propositions précises de 2026 retenues après contrôle des sources et des doublons,
# par date d’annonce décroissante puis dans l’ordre du document. Corriger d’abord sur place les versions reconfirmées.
def _precision(p, vus=None):
    for extrait, precise in VFLIP.items():
        if extrait in p['text']:
            p['verifiable'] = precise
            if vus is not None: vus.add(extrait)

def _places(cid, th, textes, sources):
    ps = _cur(cid, th)
    # Même statut de départ que sur le site, y compris les corrections de VFLIP appliquées à la fusion.
    for p in ps: _precision(p)
    faibles = [i for i, p in enumerate(ps) if p['old'] or not p['verifiable']]
    # À statut égal, conserver en priorité celles affichées en premier.
    faibles.sort(key=lambda i: (not ps[i]['old'], ps[i]['verifiable'], -i))
    sorties = max(0, len(ps) + len(textes) - 5)
    assert sorties <= len(faibles), (cid, th, 'une proposition précise de 2026 ne peut pas sortir')
    # Conserver les positions des autres propositions, notamment les renvois du quiz.
    for i, texte in zip(sorted(faibles[:sorties]), textes): ps[i] = _p(texte)
    ps.extend(_p(t) for t in textes[sorties:])
    ps.sort(key=lambda p: (p['old'], not p['verifiable']))
    _put(cid, th, ps)
    _so(cid, th, add=sources)

_BOUENI = _s('Marine Le Pen, discours de Bouéni à Mayotte (13/12)', 'https://marinelepen.com/actualites/discours-de-marine-a')
_LYON = _s('Nouvelle Énergie, meeting de Lyon du 13 décembre (compte rendu du 18/12/2026)', 'https://www.unenouvelleenergie.fr/a-lyon-le-souffle-de-lespoir-15-000-francais-reunis-autour-de-david-lisnard/')
_LISNARD_GC = _s('Le Grand Continent, entretien de David Lisnard (28/12/2026)', 'https://legrandcontinent.eu/fr/2026/12/28/comment-david-lisnard-veut-presider-la-france-entretien-exclusif/')
_PLAN_SEPT = _s('budget2027.fr, plan de 140 Md€ repris par le candidat (17/09) (copie archivée)', BUDGET_ZEMMOUR_ARCHIVE)
_CARNET = _s('Éric Zemmour, carnet de Noël (décembre 2026)', 'https://www.ericzemmour.fr/noel')
_PLAN_DEC = _s('budget2027.fr, plan de Sarah Knafo repris dans le carnet de Noël (décembre 2026, copie archivée)', 'https://web.archive.org/web/20270101231335/https://www.budget2027.fr/')
MEDIAS += ('zinfos974.com', 'infooutremer.fr')
# Résumés écrits sur la chaîne de la candidate, pas les transcriptions automatiques ; comptes et copies précis.
OFFICIEL_U['le-pen'] = ('https://www.youtube.com/watch?v=fR3PVXB6m94', 'https://www.youtube.com/watch?v=Re2w_SvGyKk')
OFFICIEL_U['melenchon'] = ('https://web.archive.org/web/20261212223411id_/https://melenchon2027.fr/wp-content/uploads/2026/12/PLAN-OUTRE-MER_ST_web.pdf',)
OFFICIEL_U['zemmour'] += ('https://t.me/EricZemmourOfficiel/', _PLAN_DEC['url'])

_places('le-pen', 'sante', [
    'Créer un deuxième pôle hospitalier à Mayotte et moderniser le centre hospitalier existant',
    'Remplacer l’aide médicale de l’État par une aide médicale d’urgence',
    'Supprimer le visa pour soins',
    'Réduire de 10 % en cinq ans les postes administratifs des hôpitaux publics, à raison de 2 % par an'], [
    _BOUENI, CB_RN])
_txt('le-pen', 'ecole', 'Uniforme obligatoire du primaire à la troisième',
     "Tenue unique obligatoire à l'école", v=True, o=False)
_places('le-pen', 'ecole', [
    'Verser un chèque d’apprentissage ou d’alternance de 230 à 330 € par mois selon l’âge et autant à l’entreprise'], [
    _s('Jordan Bardella, discours d’Orléans (25/10)', 'https://marinelepen.com/actualites/discours-de-jordan-bardella-a-orleans'),
    _s('Marine Le Pen, discours aux Jeunes Bleu Marine, résumé de sa chaîne officielle (2/12)', 'https://www.youtube.com/watch?v=fR3PVXB6m94'),
    _s('Groupe RN, « La France entreprend », p. 12 (livret non daté)', 'https://rassemblementnational.fr/documents/WEB-GRN-LIVRET-ENTREPRISE.pdf')])
_places('le-pen', 'environnement', [
    'Supprimer par ordonnance ou décret les normes françaises d’environnement et de santé plus strictes que le minimum européen'], [
    _s('Zinfos974, Marine Le Pen face aux agriculteurs réunionnais (16/12)', 'https://www.zinfos974.com/face-aux-agriculteurs-reunionnais-marine-le-pen-sen-prend-a-lecologisme-radical/')])
_places('le-pen', 'logement', [
    'Rétablir l’eau courante partout à Mayotte en dix-huit mois par une loi d’urgence'], [
    _s('Marine Le Pen sur Kwezi TV, résumé de sa chaîne officielle (14/12)', 'https://www.youtube.com/watch?v=Re2w_SvGyKk'),
    _s('Mayotte La 1ère, meeting de Marine Le Pen à Bouéni (13/12)', 'https://la1ere.franceinfo.fr/mayotte/fregate-en-mer-fin-du-droit-du-sol-plus-de-crise-de-l-eau-dans-18-mois-les-annonces-de-marine-le-pen-lors-de-son-meeting-a-boueni-1767023.html')])
_places('le-pen', 'libertes', [
    'Supprimer les subventions aux associations jugées engagées politiquement et les réorienter vers les associations de quartier'], [
    _s('Info Outre-mer, entretien de Marine Le Pen à Réunion La 1ère (15/12)', 'https://infooutremer.fr/marine-le-pen-a-la-reunion-vie-chere-fiscalite-immigration-et-transports-au-coeur-de-ses-propositions')])
_places('le-pen', 'rayonnement', [
    'Suspendre les aides françaises aux Comores si elles ne coopèrent pas aux contrôles et aux réadmissions'], [
    _BOUENI])

_places('melenchon', 'rayonnement', [
    'Faire prévaloir une décision du vote populaire en cas de contradiction avec une règle européenne',
    'Ratifier la convention 169 de l’OIT sur les peuples autochtones'], [
    _s('Le Grand Continent, entretien de Jean-Luc Mélenchon (21/12)', 'https://legrandcontinent.eu/fr/2026/12/21/comment-jean-luc-melenchon-veut-presider-la-france-entretien-exclusif/'),
    _s('Mélenchon 2027, plan Outre-mer du 11/12 (copie archivée le 12/12)', 'https://web.archive.org/web/20261212223411id_/https://melenchon2027.fr/wp-content/uploads/2026/12/PLAN-OUTRE-MER_ST_web.pdf')])

_places('lisnard', 'sante', [
    'Accès direct aux spécialistes, infirmiers en pratique avancée et kinésithérapeutes sans réduction du remboursement'], [
    _LYON,
    _s('Nouvelle Énergie, Livret Santé (6/05)', 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/05/Livret-Sante-Nouvelle-Energie.pdf')])
_places('lisnard', 'environnement', [
    'Supprimer la part revenant à l’État de l’accise sur l’électricité'], [
    _LYON])
_places('lisnard', 'logement', [
    'Faire peser sur l’occupant sans titre et non le propriétaire la charge de la preuve en cas de squat',
    'Rétablir un impôt résidentiel, exonérer les ménages modestes et ne faire payer aux propriétaires occupants que la différence avec la taxe foncière',
    'Remplacer l’IFI et les droits de mutation par une taxe foncière sur la valeur réelle des biens, à taux abaissés et plafonnés par la loi'], [
    _LISNARD_GC,
    _s('LCP, propositions de David Lisnard à Lyon (14/12)', 'https://lcp.fr/actualites/presidentielle-2027-retraites-immigration-sante-que-propose-david-lisnard-446793'),
    _s('Capital, David Lisnard et l’impôt résidentiel (24/12)', 'https://www.capital.fr/immobilier/des-gros-hypocrites-accuse-de-retablir-la-taxe-d-habitation-david-lisnard-detaille-son-impot-residentiel-1532880'),
    _s('Capital, David Lisnard et la fiscalité foncière (29/12)', 'https://www.capital.fr/immobilier/frais-de-notaire-david-lisnard-veut-supprimer-les-droits-de-mutation-ce-qu-il-promet-aussi-aux-proprietaires-1532938'),
    _s('Nouvelle Énergie, « Changer de logiciel fiscal » (16/04)', 'https://www.unenouvelleenergie.fr/changer-de-logiciel-fiscal/')])
_places('lisnard', 'social', [
    'Accueillir 20 000 enfants handicapés supplémentaires dans des structures spécialisées sur le quinquennat'], [
    _s('Nouvelle Énergie, entretien de David Lisnard à Valeurs actuelles (18/12)', 'https://www.unenouvelleenergie.fr/dans-valeurs-actuelles-david-lisnard-detaille-sa-revolution-educative/')])
_txt('lisnard', 'rayonnement', 'Hausser le budget des armées, combat aérien souverain autour du Rafale F5',
     "Porter l'effort de défense à 3 % du PIB en trois ans", v=True, o=False)
_places('lisnard', 'rayonnement', [
    'Inscrire une charte de l’immigration dans le préambule de la Constitution pour autoriser des quotas et modifier le regroupement familial'], [
    _LYON, _LISNARD_GC])

_places('glucksmann', 'securite', [
    'Investir un milliard d’euros dans la sécurité civile dès juin 2027 contre les incendies et les canicules'], [
    G_LIVRET])
_places('glucksmann', 'ecole', [
    'Augmenter tous les enseignants d’au moins 10 %, jusqu’à 25 % en milieu de carrière, notamment en primaire',
    'Ne supprimer aucun poste et réduire le nombre d’élèves par classe, d’abord en primaire'], [
    _CN, FI_GL])
_places('glucksmann', 'environnement', [
    'Passer des contrats avec les régions pour au moins doubler les capacités de production d’énergie renouvelable d’ici 2035'], [
    _CN, G_LIVRET])
_places('glucksmann', 'logement', [
    'Proposer un million de pompes à chaleur à 1 € par jour, en priorité aux logements chauffés au fioul ou au gaz ou exposés aux fortes chaleurs'], [
    _CN, G_LIVRET])
_places('glucksmann', 'rayonnement', [
    'Instaurer un service civique obligatoire de dix mois pour les jeunes Français, avec un volet militaire volontaire',
    'Imposer des clauses de réciprocité sur les normes sociales, sanitaires et environnementales dans les accords commerciaux',
    'Créer un dispositif européen pour imposer en quelques jours quotas et droits de douane en cas de surcapacités industrielles'], [
    _CN,
    _s('Public Sénat, propositions Glucksmann', 'https://www.publicsenat.fr/actualites/politique/fiscalite-ecole-immigration-ce-que-propose-raphael-glucksmann'),
    _s('LCP, premières lignes du programme', 'https://lcp.fr/actualites/presidentielle-raphael-glucksmann-devoile-les-premieres-lignes-de-son-possible-programme'),
    G_LIVRET,
    _s('Le Grand Continent, Raphaël Glucksmann et les surcapacités industrielles (6/10)', 'https://legrandcontinent.eu/fr/2026/10/06/quelle-geopolitique-pour-la-primaire-socialiste/')])

_places('philippe', 'ecole', [
    'Créer un statut d’école publique autonome pour les établissements volontaires'], [
    _s("Site de campagne d'Édouard Philippe, programme « École » (12/11)", 'https://www.edouardphilippe.fr/programme/ecole'),
    _s('Sud Radio avec AFP, extraits du Pari de la vérité (9/12/2026)', 'https://www.sudradio.fr/societe/presidentielle-edouard-philippe-le-pari-de-la-verite-livre-pour-rebondir')])
_places('philippe', 'environnement', [
    'Exclure l’industrie de l’objectif de zéro artificialisation nette'], [
    _s('Édouard Philippe devant France Industrie (2/12)', 'https://www.edouardphilippe.fr/actualites/devant-france-industrie-edouard-philippe-veut-redonner-aux-industriels-un-cadre-stable-et-favorable')])

_txt('attal', 'sante', 'Élargir les compétences des pharmaciens et autres soignants non médecins',
     'Confier aux infirmiers, pharmaciens et kinésithérapeutes le renouvellement d’ordonnances, certaines prescriptions d’antibiotiques et le traitement des affections bénignes', v=True, o=False)
_places('attal', 'sante', [
    'Porter le nombre d’assistants médicaux à plus de 20 000',
    'Affecter 3 000 docteurs juniors aux territoires où les médecins manquent'], [
    _s('Attal Président, lettre de Jean-François Rousset aux médecins et soignants (20/12)', 'https://attalpresident.fr/actualites/jean-francois-rousset-lettre-medecins-soignants')])
_places('attal', 'logement', [
    'Créer une Banque nationale pour le logement qui achèterait avec les ménages jusqu’à la moitié de leur logement'], [
    _s('Attal Président, Banque nationale pour le logement (31/12)', 'https://attalpresident.fr/actualites/gabriel-attal-video-resolutions-devenir-proprietaire')])

_places('zemmour', 'sante', [
    'Exonérer d’impôt les revenus d’activité des médecins retraités qui reprennent le travail',
    'Autoriser les pharmaciens et les infirmiers à traiter les petites affections',
    'Supprimer les agences régionales de santé (ARS)'], [
    _s('Le JDD, entretien d’Éric Zemmour (15/11)', 'https://www.lejdd.fr/politique/eric-zemmour-au-jdd-tout-faire-pour-que-notre-avenir-soit-francais-188724'),
    FI_ZE,
    _PLAN_SEPT])
_txt('zemmour', 'ecole', "Retour à la dictée, au calcul mental et à la récitation ; autonomie des chefs d'établissement ; concurrence entre public et privé",
     '75 % du temps en primaire consacré au français et aux mathématiques ; méthode syllabique, dictée et calcul mental chaque jour', v=True, o=False)
_rem('zemmour', 'ecole', "Plus d'heures de français et de mathématiques")  # fusion avec la dictée
_places('zemmour', 'ecole', [
    'Doubler le nombre d’élèves en CAP en cinq ans'], [
    _CARNET])
_txt('zemmour', 'environnement', 'Abroger le marché carbone européen sur les carburants et le chauffage (SEQE 2) avant 2028', o=False)
_txt('zemmour', 'environnement', 'Renégocier le calendrier européen de fin des voitures thermiques neuves en 2035',
     "Abroger l'interdiction de vendre des voitures thermiques neuves dès 2035", v=True, o=False)
_places('zemmour', 'environnement', [
    'Baisser d’un tiers l’accise sur les carburants pour les ménages et les entreprises'], [
    _s('Éric Zemmour, pétition sur les carburants, canal officiel (17/09)', 'https://t.me/EricZemmourOfficiel/7784'),
    _s('Éric Zemmour, voitures thermiques, canal officiel (14/10)', 'https://t.me/EricZemmourOfficiel/7863'),
    _CARNET])
_places('zemmour', 'logement', [
    'Mettre fin à la politique de la ville',
    'Supprimer MaPrimeRénov’ et l’Agence nationale de l’habitat (Anah)',
    'Exclure les étrangers en situation irrégulière de l’hébergement d’urgence'], [
    _CARNET, _PLAN_DEC, _PLAN_SEPT])
_places('zemmour', 'economie', [
    'Réduire les dépenses publiques de 280 Md€ par an et les impôts de 140 Md€ ; viser un excédent de 0,7 % en 2032',
    'Supprimer la CSG sur les revenus d’activité des salariés, fonctionnaires et indépendants',
    'Supprimer les droits de succession entre parents et enfants',
    'Supprimer l’impôt sur la fortune immobilière (IFI)'], [
    _CARNET, _PLAN_DEC])
_txt('zemmour', 'social', 'Doubler le plafond du quotient familial, allocations familiales universelles',
     'Doubler le plafond du quotient familial', o=True)
_places('zemmour', 'social', [
    'Rétablir les allocations familiales pour toutes les familles, sans condition de ressources'], [
    _s('Éric Zemmour, allocations familiales, canal officiel (12/11)', 'https://t.me/EricZemmourOfficiel/7998')])
_txt('zemmour', 'rayonnement', 'Défense à 70 Md€ par an en 2030',
     'Augmenter le budget de la défense de 16 Md€ par an en 2032', v=True, o=False)
# même plafond : la version du 22/12 remplace celle du 10/11 au lieu de s'y ajouter
_txt('zemmour', 'rayonnement', "Réduire à « quelques milliers » le nombre d'étudiants étrangers, par référendum sur la politique migratoire",
     'Limiter à quelques milliers les visas familiaux et étudiants au total, sans préciser la part de chacun')
_places('zemmour', 'rayonnement', [
    'Ramener à 25 000 par an le nombre d’entrées d’étrangers en France et contrôler les frontières',
    'Réduire de deux millions le nombre d’étrangers en France sur le quinquennat',
    'Renvoyer les étrangers au chômage depuis plus de six mois'], [
    _PLAN_DEC, _CARNET,
    _s('TF1 Info, « Je renvoie également les chômeurs étrangers de plus de six mois » (JT du 10/11)',
       'https://www.tf1info.fr/international/verif-les-etats-unis-et-la-suisse-expulsent-ils-les-etrangers-depuis-plus-de-six-mois-au-chomage-comme-l-affirme-eric-zemmour-2475294.html')])

_places('retailleau', 'sante', [
    'Rembourser une thérapie préventive confidentielle pour les personnes attirées par les enfants, via 27 centres spécialisés, avec évaluation indépendante',
    'Rendre obligatoire la prise en compte des risques de violences sexuelles sur enfants par la protection maternelle et infantile',
    'Après la fin d’activité ou un départ, maintenir l’assurance maladie des étrangers au prorata de la durée de cotisation, dans la limite d’un plafond'], [
    _s('Bruno Retailleau, prévenir le passage à l’acte pédocriminel (15/12)', 'https://www.avecretailleau.fr/projet/mesure/prevenir-le-passage-a-l-acte-pedocriminel'),
    _s('Bruno Retailleau, « Protéger nos enfants » (14/12)', 'https://www.avecretailleau.fr/api/media/file/BR%20Dossier%20presse%20Proteger%20nos%20enfants.pdf'),
    R_LIV])

CAMP = {'melenchon': 'melenchon2027.fr', 'philippe': 'edouardphilippe.fr', 'attal': 'attalpresident.fr', 'lisnard': 'lisnard.cards'}

def merge(D):
    parts = [f for f in ('life-a.json', 'life-b.json', 'life-eco.json', 'life-social.json') if os.path.exists(os.path.join(H, 'data', f))]
    if not parts: return D
    ev = J('evidence_levels.json') if os.path.exists(os.path.join(H, 'data', 'evidence_levels.json')) else {}
    WEAKD[:] = D.get('weak_domains', [])
    # étiquetage des sites faibles (la Vie quotidienne peut ne plus en citer aucun : le mécanisme est vérifié ici, review 34)
    assert (NOFF('https://votons-2027.fr/x', 'x'), NOFF('https://www.wikiglucksmann.fr/x', 'x'), NOFF('https://www.franceinfo.fr/x', 'x'), NOFF('https://votons-2027.fr/x', 'x (agrégateur)')) \
        == (' (agrégateur)', ' (non officiel)', '', ''), "life.py : étiquetage des agrégateurs et des sites non officiels"
    life = {}; used = set(); vused = set()
    for f in parts:
        x = J(f)
        for cid, arr in x['life'].items():
            for th in arr:
                th['proposals'] = [norm_prop(p) for p in th.get('proposals', []) if (p['text'] if isinstance(p, dict) else p).strip()]
                th['evidence'] = html.unescape(th.get('evidence') or '')
                if th.get('indicator'): th['indicator'] = html.unescape(th['indicator'])
                lvl = ev.get(cid, {}).get(th['theme']) or th.get('evidence_level')
                if lvl not in ('prouvee', 'mitigee', 'non_demontree', 'pas_d_etude'): lvl = None
                if not th['proposals']: lvl = None
                th['evidence_level'] = lvl
                th['sources'] = [dict(s, label=html.unescape(s.get('label', '')) + NOFF(s.get('url',''), s.get('label',''))) for s in th.get('sources', []) if s.get('url', '').startswith('http')]
                # pas de site d'un camp rival comme source d'un candidat
                own = {d for k, d in CAMP.items() if k == cid}
                keep = [x for x in th['sources'] if not any(d in x['url'] for k, d in CAMP.items() if k != cid)]
                if keep: th['sources'] = keep
                o = OVR.get((cid, th['theme']))
                if o:
                    th.update({k: v for k, v in o.items() if k not in ('add', 'drop')})
                    th['sources'] = [x for x in th['sources'] if not any(d in x['url'] for d in o.get('drop', []))]
                    th['sources'] += [s for s in o.get('add', []) if s['url'] not in {x['url'] for x in th['sources']}]
                # test « précis » appliqué après les réécritures (review 32) : toutes les propositions affichées
                th['proposals'] = [dict(p) for p in th['proposals']]
                assert len(th['proposals']) <= 5, (cid, th['theme'], 'plus de cinq propositions')
                for p in th['proposals']: _precision(p, vused)
                olds = [d for d in ORIG if any(d in x['url'] for x in th['sources'])]
                if olds:
                    used.update(olds)
                    th['sources'] = [x for x in th['sources'] if not any(d in x['url'] for d in olds)]
                    th['sources'] += [dict(s) for s in {ORIG[d]['url']: ORIG[d] for d in olds}.values() if s['url'] not in {x['url'] for x in th['sources']}]
                # une année et un titre par source (review 32) ; étiquette des sites non officiels et des agrégateurs sur toutes les sources
                th['sources'] = [dict(x, label=TITRE_S[x['url']][0], year=TITRE_S[x['url']][1]) if x['url'] in TITRE_S else x for x in th['sources']]
                th['sources'] = [dict(x, label=x['label'] + NOFF(x['url'], x['label'])) for x in th['sources']]
                # étiquette d'efficacité calculée à partir des lectures (review 32) ; aucune proposition → pas d'étiquette
                th['evidence_level'] = niveau(th['evidence'], f"{cid}.{th['theme']}") if th['proposals'] else None
                life.setdefault(cid, {})[th['theme']] = th
        if 'baseline' in x: D.setdefault('baseline', {}).update({k: [dict(i, label=html.unescape(i['label'])) for i in v] for k, v in x['baseline'].items()})
    assert used == set(ORIG), f"ORIG sans effet : {set(ORIG) - used}"
    morte = [k for k in NIV if not any(k in th['evidence'] for v in life.values() for th in v.values())]
    assert not morte, f"life.py : lecture de NIV qui ne sert plus (texte réécrit ?) : {morte[0][:80]!r}"
    assert vused == set(VFLIP), f"life.py : entrée de VFLIP qui ne sert plus (proposition retirée ou réécrite ?) : {sorted(set(VFLIP) - vused)}"
    # une source qui parle pour le candidat, pour chaque proposition affichée (review 34 ; règle et ATTR_OK plus haut)
    A, vus = J('life-attribution.json'), set()
    for cid, v in life.items():
        for th, t in v.items():
            aff = {x['url'] for x in t['sources']}
            for p in t['proposals']:
                us = A.get(cid, {}).get(th, {}).get(p['text'])
                assert us, f"life-attribution.json : proposition sans source qui parle pour le candidat ({cid}.{th}) : {p['text']!r}"
                vus.add((cid, th, p['text']))
                for u in us:
                    assert u in aff, f"life-attribution.json : source non affichée dans le thème ({cid}.{th}) : {u}"
                    assert not host_in(u, NONOFF) and not host_in(u, WEAKD), f"life-attribution.json : agrégateur ou site non officiel ({cid}.{th}) : {u}"
                    assert ATTR_OK(cid, u), f"life-attribution.json : ni le candidat ou son parti, ni un média reconnu, ni une fiche de programme, ou bien une étude ({cid}.{th}) : {u}"
    reste = [f"{c}.{th} : {x!r}" for c, v in A.items() for th, w in v.items() for x in w if (c, th, x) not in vus]
    assert not reste, f"life-attribution.json : proposition qui n'est plus affichée (texte réécrit ?) : {reste[:3]}"
    ids = [c['id'] for c in D['candidates']]
    themes = [t for t in THEMES if any(t in v for v in life.values())]
    D['life_themes'] = themes
    # Bloc « études » retiré de l'affichage (décision du porteur du projet, 8/11/2026 : textes trop longs, exemples étrangers peu comparables) :
    # les lectures d'études (OVR, NIV) restent contrôlées ici pour garder l'historique, mais le site ne publie que les propositions et les
    # sources qui parlent pour le candidat (life-attribution.json), sans texte ni étiquette d'efficacité. Même règle pour les 8.
    for cid, v in life.items():
        for th, t in v.items():
            att = {u for us in A.get(cid, {}).get(th, {}).values() for u in us}
            t['sources'] = [x for x in t['sources'] if x['url'] in att]
            t.pop('evidence', None); t.pop('evidence_level', None)
    D['life'] = {cid: [life.get(cid, {}).get(t) or {'theme': t, 'proposals': [], 'indicator': None, 'sources': []} for t in themes] for cid in ids}
    b = J('baseline.json'); b.update(D.get('baseline', {})); D['baseline'] = b
    return D
