import json,random,re
D=json.load(open('base.json'))
C={c['id']:c for c in D['candidates']}
def M(cid,mid): return next(m for m in C[cid]['measures'] if m['id']==mid)
def K(cid,mid,central,low,high,formula=None,note=None,inputs_add=None):
    k=M(cid,mid)['claude']; k.update(central=central,low=low,high=high)
    if formula: k['formula']=formula
    if note is not None: k['note']=note
    if inputs_add: k['inputs']=k.get('inputs',[])+inputs_add
POST="Règle commune : 61,6 k€ par poste (362,1 Md€ / 5,88 M d'agents), moitié rendue aux agents, 70 % du plan réalisé en 2030 (3,5 ans sur 5)"
IN_POST={"label":"Masse salariale et effectifs publics","value":"362,1 Md€ ; 5,88 M d'agents","source":"Cour des comptes (Journal de l'économie)","url":"https://www.journaldeleconomie.fr/?p=49417"}
R62="Retour à 62 ans en 2030 : 13,6 Md€ (médiane de 11,8 Montaigne, 13,6 CNAV, 14,1 étude d'impact), valeur commune à tous les candidats"
IN62=[{"label":"Rendement de la réforme 2023 en 2030","value":"11,8 Md€","source":"Institut Montaigne","url":"https://www.institutmontaigne.org/legislatives-2024/ensemble-majorite-presidentielle/repousser-lage-de-depart-a-la-retraite-a-64-ans-avec-des-exemptions-pour-les-situations-de-penibilite-et-de-carrieres-longues"},
      {"label":"Report à 64 ans en 2030","value":"13,6 Md€","source":"CNAV (Public Sénat)","url":"https://www.publicsenat.fr/actualites/politique/reforme-des-retraites-combien-pourrait-rapporter-le-report-de-l-age-legal-a-65"},
      {"label":"Abrogation en 2030","value":"14,1 Md€","source":"Étude d'impact (MoneyVox)","url":"https://www.moneyvox.fr/retraite/actualites/98707/abroger-la-reforme-des-retraites-et-le-depart-a-64-ans-combien-ca-coute"}]
# --- retraites harmonisées
k=M('le-pen','retraites')['claude']; k.update(central=-17.6,low=-40,high=-14,formula=R62+" ; + départ à 60 ans des carrières précoces ≈ 4 Md€ (iFRAP) ; total ≈ −17,6",inputs=IN62+[{"label":"60 ans pour les carrières longues","value":"≈4 Md€","source":"iFRAP","url":"https://www.ifrap.org/retraite/retraites-et-si-lon-arretait-de-mentir-aux-francais"}],note="Borne basse : version Montaigne 2024 plus large (26,5 Md€ pour les carrières précoces). « Corrections » de 15-20 Md€ annoncées par le RN non détaillées, non comptées")
k=M('glucksmann','retraites')['claude']; k.update(central=-13.6,low=-14.1,high=-10.4,formula=R62,inputs=IN62,note="Départs anticipés pour pénibilité non chiffrés")
k=M('melenchon','retraites')['claude']; k.update(central=-34,low=-58,high=-13.6,formula=R62+" ; passage à 60 ans « plus tard dans le mandat » : moitié du surcoût en 2030 (50 à 58 Md€ à pleine charge) ; total ≈ −34",inputs=IN62+[{"label":"Retour à 60 ans à pleine charge","value":"50 à 58 Md€","source":"iFRAP / Institut Montaigne","url":"https://www.institutmontaigne.org/legislatives-2024/nouveau-front-populaire/synthese"}],note="Même règle de montée en charge que pour Philippe : la mesure est comptée à son état prévu en 2030")
# --- Zucman unique
ZU="Taxe Zucman : valeur commune +5 Md€ (médiane de 20 selon Zucman, 5 et 5,5 selon les critiques, 1,25 si IS imputé)"
k=M('glucksmann','zucman'); k['claude'].update(formula=ZU); k['a_confirmer']=True
k=M('melenchon','fiscalite')['claude']; k.update(central=21.4,low=9,high=35,formula="ISF climatique 4 + Zucman 5 (valeur commune) + héritages 9 + fin de la flat tax 3,4 = +21,4 Md€")
# --- SMIC base 2026
k=M('melenchon','smic')['claude']; k.update(central=-20,low=-23,high=-4,formula="Base SMIC juin 2026 (1 477,93 € net) : 1 700 € = +15 % ; Montaigne ≈ 19 Md€ pour +13,2 % → ≈ −20 Md€",inputs=[{"label":"SMIC à 1 600 € net (base 2024)","value":"19 Md€ pour +13,2 % de brut","source":"Institut Montaigne","url":"https://www.institutmontaigne.org/legislatives-2024/nouveau-front-populaire/augmenter-le-smic-a-1600-e-net"},{"label":"SMIC au 1er juin 2026","value":"1 867,02 € brut","source":"FFB","url":"https://www.ffbatiment.fr/actualites-batiment/actualite/augmentation-smic-juin-2026"}])
k=M('glucksmann','smic')['claude']; k.update(central=-11,low=-17,high=-3,formula="Base SMIC juin 2026 (1 477,93 € net) : 1 600 € = +8,3 % ; Montaigne ≈ 19 Md€ pour +13,2 % → ≈ −11 Md€",inputs=M('melenchon','smic')['claude']['inputs'],note="Étalement sur deux ans : effet en 2030 à pleine charge")
# --- CVAE déjà supprimée en 2030
CV={"label":"CVAE supprimée d'ici 2030 par la loi actuelle","value":"LF 2025, confirmée en LF 2026","source":"Légifiscal","url":"https://www.legifiscal.fr/actualites-fiscales/4401-plf-2026-49-3-baisse-cvae-2026.html"}
k=M('le-pen','production'); k['claude'].update(central=-13,low=-17,high=-5.1,formula="CFE + C3S (+ autres) ≈ 17 Md€ − CVAE déjà supprimée en 2030 (≈4) ≈ −13 Md€",inputs=k['claude']['inputs']+[CV])
k=M('lisnard','impots'); k['claude'].update(central=-5.1,low=-5.4,high=-4,formula="C3S seule (≈5,1 Md€) : la CVAE est déjà supprimée en 2030",inputs=k['claude']['inputs']+[CV]); k['verdict']='faisable'
k=M('zemmour','production'); k['claude'].update(central=-21,low=-26,high=-19.8,formula="30,4 Md€ − 6 Md€ d'IS récupéré − CVAE déjà supprimée (≈4) ≈ −21 Md€",inputs=k['claude']['inputs']+[CV]); k['claimed_md']=None; k['a_confirmer']=True; k['verdict']='faisable'
k=M('retailleau','production'); k['claude'].update(central=-10,low=-16,high=-8,formula="Détail du camp : C3S 5,3 + forfait social 2,8 + CFE industrielle 1,9 + heures sup ≈ 10 Md€ en 2030 (CVAE 4,3 retirée : déjà supprimée par la loi)",inputs=k['claude']['inputs']+[CV])
# --- fonction publique : règle commune
def post(cid,mid,c,l,h,f): k=M(cid,mid)['claude']; k.update(central=c,low=l,high=h,formula=POST+" ; "+f); k['inputs']=[IN_POST]+[i for i in k.get('inputs',[]) if 'Masse salariale' not in i['label']]
post('philippe','fonction',5.4,2.7,8,"250 000 postes × 70 % × 30,8 k€ ≈ +5,4 Md€")
post('retailleau','etat',10.3,5,18,"400 000 postes × 70 % × 30,8 k€ = 8,6 + agences 1,6 + carence 0,1 ≈ +10,3 Md€")
post('attal','fonctionnaires',2.2,1.5,4.3,"100 000 postes × 70 % × 30,8 k€ ≈ +2,2 Md€")
post('lisnard','fonction',5.9,3,11,"1 départ sur 3 non remplacé (hypothèse) : 160 000 postes × 30,8 k€ = 4,9 + agences ≈ 1 → +5,9 Md€")
post('zemmour','fonctionnaires',12,6,17,"800 000 × 70 % × 30,8 k€ = 17,2 au maximum ; central 12 car les départs hors secteurs épargnés ne suffisent pas")
post('le-pen','etat',5,0.5,13.5,"200 000 postes × 70 % × 30,8 k€ = 4,3 + agences ≈ 0,7 → +5 Md€")
for cid,mid in [('lisnard','fonction'),('philippe','fonction'),('retailleau','etat'),('attal','fonctionnaires')]: M(cid,mid)['verdict']='sous_conditions'
M('zemmour','fonctionnaires')['verdict']='tres_difficile'
# --- verdicts révision constitutionnelle / capitalisation
for cid,mid,ob in [('retailleau','immigration',"Chemin : révision de la Constitution par l'article 89 (vote identique de l'Assemblée et du Sénat, puis référendum) ; l'article 11 ne le permet pas en l'état."),
                   ('lisnard','referendum',"Chemin : révision de la Constitution par l'article 89, accord des deux chambres requis."),
                   ('melenchon','constituante',"Chemin : révision par l'article 89 (accord du Sénat) ; la voie de l'article 11 est contestée par les constitutionnalistes.")]:
    m=M(cid,mid); m['verdict']='bloque'; m['obstacle']=ob
M('lisnard','retraites')['verdict']='sous_conditions'
# --- Retailleau : effets annuels 2030 (rampe linéaire sur 5 ans : 2030 = 4/15 du cumul)
k=M('retailleau','retraites')['claude']; k.update(central=3.2,low=0,high=11.2,formula="Décote : 12 Md€ cumulés sur 5 ans, montée linéaire → 4/15 × 12 ≈ +3,2 Md€ en 2030 ; plan complet 42 Md€ → 11,2 au maximum",note="Aucune estimation indépendante publiée ; capitalisation : coût de transition non chiffré")
k=M('retailleau','immigration')['claude']; k.update(central=1.5,low=0,high=2.7,formula="10 Md€ cumulés → 4/15 × 10 ≈ 2,7 en 2030 ; hors part liée au référendum ≈ 1,5")
m=M('retailleau','travail'); m['estimates']=[e for e in m['estimates'] if 'Décodeurs' not in e['source'] and 'acrobatique' not in e['value']]
C['retailleau']['claude_total']['missing']="assurance chômage, capitalisation, audiovisuel public, aide au développement, et des postes du plan non vérifiés : collectivités 10, fraude 5, budget base zéro 11,5, santé 4, formation professionnelle 6 Md€ (cumulés)"
# --- divers
k=M('melenchon','prix'); k['claude'].update(central=-9,low=-24,high=0,formula="Chiffrage Montaigne de la mesure NFP : 9 Md€/an ; une estimation de presse à 24 Md€ en borne basse"); k['consensus']='divergent'
M('glucksmann','heritages')['claimed_md']=0
M('philippe','profs')['claimed_md']=None
M('zemmour','famille')['a_confirmer']=True
m=M('le-pen','ue'); 
for i in m['claude']['inputs']:
    if 'Prélèvement' in i['label']: i['value']="31,2 Md€ en 2027 ; solde net −9,5 Md€"
# Lisnard cotisations = 60 % des économies identifiées
ids={'fonction':5.9,'retraites':4,'allocation':22,'ame':0.7}
s=sum(ids.values()); c=-round(0.6*s,1)
k=M('lisnard','cotisations')['claude']; k.update(central=c,low=-48,high=-12,formula=f"Règle du candidat : 60 % des économies rendues. Économies identifiées dans l'app : {str(round(s,1)).replace('.',',')} Md€ → −{abs(c)} Md€ ; borne basse : 48 Md€ promis dès l'an 1",note="Le gain de 400 €/mois n'est atteint que si les 200 Md€ d'économies sont réalisés")
M('lisnard','cotisations')['verdict']='sous_conditions'
M('lisnard','depense')['claimed']="80 Md€ la 1re année, 200 Md€ par an en fin de mandat"
M('lisnard','depense')['proposal']="80 Md€ d'économies dès l'an 1, puis 200 Md€ par an ; 60 % rendus en salaires nets, 20 % en baisse d'impôts de production, 20 % pour la dette."
# --- review 3 : sources et fraîcheur (vérification du 26/10/2026)
m=M('philippe','fonction'); m['proposal']="Ne pas remplacer un départ à la retraite sur trois, ≈250 000 postes en moins sur 5 ans ; regrouper les opérateurs."
for e in M('philippe','retraites')['estimates']:
    if e['source'].startswith('Trésor'): e['source']='Gouvernement (via Public Sénat)'
m=M('melenchon','point_indice'); m['proposal']="Revaloriser de 10 % le point d'indice des fonctionnaires des trois versants."
m['claimed']="+10 % = 17 Md€/an"; m['claimed_md']=-17
m['estimates'].insert(0,{"source":"LFI, note sur les comptes publics","year":2026,"value":"+10 % du point d'indice = 17 Md€","low_md":-17,"high_md":-17,"url":"https://melenchon2027.fr/wp-content/uploads/2026/10/Comment-nous-allons-remettre-de-l-ordre-dans-les-comptes-publics.pdf"})
for i in M('le-pen','ue')['claude']['inputs']:
    if 'Prélèvement' in i['label']: i['value']="30,9 Md€ en 2027 ; solde net −9,5 Md€"
for i in M('le-pen','immigration')['claude']['inputs']:
    if 'fragile' in i['label']: i['label']="Montant RN non documenté, fragile ou sans effet"; i['value']="92 % de 29 Md€, dont 18,1 Md€ juridiquement fragiles"
for e in M('le-pen','immigration')['estimates']:
    if e['source']=="Institut de l'Entreprise": e['value']="92 % du poste non documenté, fragile ou sans effet ; 18,1 Md€ juridiquement fragiles"
for e in M('le-pen','fraude')['estimates']:
    if e['source']=="Institut de l'Entreprise": e['value']="100 % du montant sans mode opératoire documenté (catégorie B)"
for i in M('le-pen','fraude')['claude']['inputs']:
    if 'TVA' in i['label']: i.update(value="12,1 Md€ (2023)",source="Commission européenne, VAT gap report 2025 (via La Grande Conversation)",url="https://www.lagrandeconversation.com/politique/rn-les-mauvais-comptes-dun-budget-dope-a-lia/")
m=M('le-pen','retraites'); m['claimed']="1,9 Md€ en 2027, 9,5 Md€ en 2031 selon le RN ; détail annoncé pour le 17 novembre 2026"; m['claimed_md']=-9.5
m=M('glucksmann','heritages'); m['proposal']="Taxer le 1 % des plus gros héritages pour hausser les salaires nets / baisser la CSG."
for e in M('glucksmann','heritages')['estimates']+M('glucksmann','retraites')['estimates']:
    e['source']=e['source'].replace('Brut (7 économistes)','Brut (économistes)')
for c0 in D['candidates']:
    for m in c0['measures']:
        for e in m['estimates']:
            if e['source'].startswith("Institut de l'Entreprise") and 'Zucman' in (m['title']+m['proposal']+e['value']):
                e['source']="Institut de l'Entreprise (note de plaidoyer)"; e['value']=e['value'].replace('≈25 %','14 à 34 %')
        for i in (m.get('claude') or {}).get('inputs',[]):
            if i['source'].startswith("Institut de l'Entreprise") and 'Zucman' in (m['title']+m['proposal']+i['label']):
                i['source']="Institut de l'Entreprise (note de plaidoyer)"; i['value']=i['value'].replace('≈25 %','14 à 34 %')
M('retailleau','etat')['claimed']="25 Md€ (400 000 départs non remplacés) + 12,5 Md€ (agences), cumulés d'ici 2032"
for mid in ('csg','succession'):
    m=M('zemmour',mid); m['a_confirmer']=True; m['proposal']=m['proposal'].replace(' ; principe confirmé en 2026','').replace(' (annonce 2026)','')+" Reprise en août 2026 dans un livre de Sarah Knafo (Reconquête), pas encore dans un programme du candidat."
    m['estimates'].append({"source":"CNews (livre de S. Knafo)","year":2026,"value":"CSG et droits de succession parmi 15 mesures proposées","low_md":None,"high_md":None,"url":"https://www.cnews.fr/france/2026-08-30/impots-depenses-csg-droits-de-succession-sarah-knafo-devoile-15-mesures-pour"})
C['zemmour']['sim']['salaire_net']=None
C['zemmour']['sim']['salaire_note']="Baisse de la CSG sur les salaires jusqu'à 2 000 € net (programme 2022, non reconfirmée en 2026) : non comptée ici."
C['zemmour']['sim']['heritage']=[{"seuil":100000,"effet":"Abolition des droits de succession (programme 2022, non reconfirmée en 2026) ; la plupart des héritages en ligne directe sous 100 000 € par enfant ne sont déjà pas taxés."}]
C['melenchon']['sim']['point_indice_pct']=10
C['melenchon']['sim']['extra_min']=4000
for c0 in D['candidates']:
    if c0['id']=='le-pen': c0['poll']='32-33,5 %'
D['statu_quo']['smic_url']="https://www.legisocial.fr/reperes-sociaux/montant-smic-2026-taux-horaire-net-brut.html"
# salaire net moyen de référence, valeur commune lue par le simulateur et par les répartitions au prorata plus bas : placée ici, avant ses
# usages (registre S206, 02/11/2026) ; Insee Première n° 2132 (22/10/2026), secteur privé, 2025, en EQTP, au lieu de 2 733 € (2024, relais)
assert D['statu_quo']['salaire_moyen']==2733
D['statu_quo'].update(salaire_moyen=2797,salaire_moyen_url="https://www.insee.fr/fr/statistiques/9087193")
# nouvelle mesure annoncée le 8 octobre 2026
if not any(m['id']=='jeunes_parents' for m in C['philippe']['measures']):
    C['philippe']['measures'].append({"id":"jeunes_parents","theme":"fiscalite","title":"Zéro impôt pour les jeunes parents","proposal":"Pas d'impôt sur le revenu pendant 3 ans pour les jeunes parents des classes moyennes.","claimed":"3 Md€/an","claimed_md":-3,
      "estimates":[{"source":"Site de campagne (L'Heure de vérité)","year":2026,"value":"Coût annoncé : 3 Md€ par an","low_md":-3,"high_md":-3,"url":"https://www.edouardphilippe.fr/actualites/trois-principales-annonces-dedouard-philippe-a-lheure-de-verite"}],
      "consensus":"isolé","verdict":"faisable","obstacle":"Par la loi de finances ; plafond de revenus « classes moyennes » non précisé, coût non vérifié indépendamment.",
      "claude":{"id":"jeunes_parents","central":-3,"low":-4.5,"high":-2,"method":"camp","formula":"Seul chiffrage disponible : 3 Md€/an (camp) ; fourchette ±50 % faute de plafond de revenus publié","inputs":[{"label":"Coût annoncé","value":"3 Md€/an","source":"Édouard Philippe","url":"https://www.edouardphilippe.fr/actualites/trois-principales-annonces-dedouard-philippe-a-lheure-de-verite"}],"note":"Aucun chiffrage indépendant publié"}})
m=M('philippe','heures_sup'); m['proposal']="Heures au-delà de 35 h défiscalisées, plus aucune cotisation au-delà de 37 h ; durée du travail fixée par accord."
# --- statu quo retraite, contexte
D['statu_quo']['retraite']['taux_plein']=67
D['statu_quo']['retraite']['url']="https://manouvellevie.groupama.fr/s-informer-retraite/tout-savoir-age-depart-retraite/suspension-reforme-des-retraites-beneficiaires"
D['context'][2]={"v":"≈ 5 %","l":"taux d'emprunt à 10 ans, plus haut depuis 2002 (oct. 2026)"}
WEAK=['francebudget.fr','dettedelafrance.fr','votons-2027.fr','moicombien.fr','elyseescope.com','lessentieldeleco.fr','revueconflits.com','renseignementeconomique.fr','planetegrandesecoles.com','patrimoine-magazine.eu','algerie360.com','info.fr/','economiematin.fr','monvote2027','politograph','wikiglucksmann']
D['weak_domains']=WEAK
# --- review 2 : verdicts et cohérence
M('glucksmann','smic')['verdict']='faisable'
M('glucksmann','smic')['obstacle']="Un décret suffit ; coût des allègements de cotisations et effet sur l'emploi peu qualifié."
M('melenchon','fiscalite')['verdict']='tres_difficile'
m=M('lisnard','allocation'); m['proposal']="Allocation sociale unique plafonnée à un pourcentage du SMIC (non précisé)."
m=M('lisnard','ame'); m['verdict']='bloque'; m['proposal']="AME remplacée par une aide d'urgence ; titres de séjour divisés par 8 ; aides non contributives réservées aux résidents de plus de 5 ans."
m['obstacle']="Chemin : révision de la Constitution (égalité devant les aides, censurée en 2024) et renégociation de la CEDH et du droit de l'UE."
k=M('le-pen','immigration')['claude']; k.update(central=8.3,low=2.6,high=15,formula="Si la mesure passe : allocations familiales 3,8 + RSA 2,6 + asile 1,2 + AME 0,7 = 8,3 Md€ (Montaigne) ; borne basse 2,6 (variante restreinte), haute 15 (montant 2027 du RN)",note="Même règle que pour Zemmour : comptée si elle passe ; bloquée en l'état du droit (voir le total « si les révisions sont bloquées »)")
k=M('lisnard','cotisations')['claude']; k['formula']=k['formula'].replace('.',',',1) if False else k['formula']
ORD=['le-pen','melenchon','glucksmann','philippe','retailleau','attal','lisnard','zemmour']
D['candidates'].sort(key=lambda c:ORD.index(c['id']))
# --- simulateur : cohérence avec le chiffrage
sr=C['retailleau']['sim']; sr['alloc_familiales']=None
sr['famille']="« Revenu familial » de 240 € par enfant dès le 1er enfant, qui remplace 12 aides familiales : le gain ou la perte dépend des aides que vous touchez aujourd'hui ; non chiffré ici."
sr.pop('minima_cut',None)  # « −30 % » sans source : remplacé par le plafond publié (review 5)
C['melenchon']['sim']['jeunes_alloc']={"montant":1337,"label":"Garantie d'autonomie jusqu'à 1 337 €/mois (18-25 ans en formation, sous conditions)"}
C['philippe']['sim']['alloc_familiales']={"unique":350,"degress_above":3000,"degress_factor":0.5,"note":"Allocation unique de 350 €/mois dès le 1er enfant ; moitié supposée au-delà de 3 000 € net (dégressivité non publiée, même hypothèse que notre chiffrage)"}
C['le-pen']['sim'].pop('ir_exempt_under',None)
C['le-pen']['sim']['jeunes']="Moins de 30 ans exonérés d'impôt sur le revenu : mesure de 2022, non reconfirmée en 2026, donc non comptée ici."
C['le-pen']['sim']['minima_sociaux']="Prestations réindexées ; minimum vieillesse à 1 000 €/mois (il est déjà de 1 043,59 € en 2026) ; aides de solidarité réservées en priorité aux Français."
C['philippe']['sim']['overtime']={"label":"2 h sup par semaine exonérées (chiffre du camp : ≈1 000 €/an au SMIC)","annual_at_smic":1000}
C['retailleau']['sim']['overtime']={"label":"2 h sup par semaine exonérées (même base que Philippe, faute de chiffre comparable)","annual_at_smic":1000}
C['attal']['sim']['gel_pct']=1.8; C['attal']['sim']['gel_min']=1200; C['attal']['sim']['gel_status']=['retraite','minima']
C['attal']['sim']['gel_note']="Pensions et prestations non revalorisées en 2028 (inflation prévue 1,8 %) ; petites retraites épargnées, seuil supposé à 1 200 € (non publié)"
C['lisnard']['sim']['minima_sociaux']="Allocation sociale unique plafonnée à un pourcentage du SMIC : baisse possible, non chiffrée ici car le plafond n'est pas publié."

# --- review 3 : chiffres et neutralité (relecture indépendante du 26/10/2026)
def SET(cid,mid,c,l,h,f=None,**kw):
    m=M(cid,mid); k=m['claude']; k.update(central=c,low=l,high=h)
    if f: k['formula']=f
    for a,v in kw.items():
        if a in ('verdict','obstacle','proposal','claimed','a_confirmer','title'): m[a]=v
        else: k[a]=v
R62="Retour à 62 ans en 2030 : 11,8 Md€, valeur commune à tous (rendement de la réforme 2023 en 2030 : 13,6 Md€, médiane Montaigne 11,8 / CNAV 13,6 / étude d'impact 14,1 ; moins 1,8 Md€ déjà perdus par la suspension votée en 2025)"
SET('le-pen','retraites',-15.8,-38.2,-12.2,R62+" ; + départ à 60 ans des carrières précoces ≈ 4 Md€ (iFRAP) ; total ≈ −15,8",method='ascendant')
SET('melenchon','retraites',-32.2,-56.2,-11.8,R62+" ; passage à 60 ans « plus tard dans le mandat » : moitié du surcoût en 2030 (50 à 58 Md€ à pleine charge), ≈ 20,4 ; total ≈ −32,2")
SET('glucksmann','retraites',-11.8,-12.3,-8.6,R62)
SET('lisnard','retraites',5.8,1.8,8.8,"Fin de la suspension ≈ +1,8 Md€ + 64 → 65 ans ≈ 6,8 Md€ par année d'âge, montée en charge partielle en 2030 (≈ +4) = +5,8 Md€ (même base que Philippe et Zemmour)")
# règle : paramètre clé non publié → non chiffrable, fourchette indicative en note
for cid,mid,note in [('attal','retraites',"Fourchette indicative : de −11,8 (retour de fait à 62 ans) à 0 (décotes neutres) ; paramètres non publiés"),
                     ('glucksmann','ecole',"Indicatif : +10 % de salaire des enseignants ≈ 3,3 Md€ ; ampleur non publiée"),
                     ('glucksmann','ukraine',"Indicatif : doubler l'aide de 2024 ≈ 3 Md€, en partie financés par les avoirs russes ; ampleur non publiée"),
                     ('melenchon','niches',"Indicatif : les trois niches pèsent ≈ 20 Md€ ; taux de rabot non publié"),
                     ('lisnard','fonction',"Indicatif : 1 départ sur 3 non remplacé ≈ +4,9 Md€, agences ≈ +1 ; proportion non publiée"),
                     ('lisnard','allocation',"Indicatif : +12 à +34 Md€ selon le plafond (scénarios iFRAP) ; plafond non publié")]:
    k=M(cid,mid)['claude']; k.update(central=0,low=0,high=0,nc=True,note=note)
k=M('retailleau','travail')['claude']; k['note']="Indicatif : +12 à +34 Md€ selon le plafond (scénarios iFRAP) ; même règle que pour Lisnard"
ident=5.8+0.7
SET('lisnard','cotisations',-round(0.6*ident,1),-48,-2,f"Règle du candidat : 60 % des économies rendues. Économies chiffrables à ce jour : {str(ident).replace('.',',')} Md€ (retraites, AME) → −{str(round(0.6*ident,1)).replace('.',',')} Md€ ; borne basse : 48 Md€ promis dès l'an 1",note="Le gain de 400 €/mois n'est atteint que si les 200 Md€ d'économies sont réalisés")
# SMIC : règle proportionnelle appliquée exactement
SET('melenchon','smic',-21.6,-23.9,-19.4,"Base SMIC juin 2026 (1 477,93 € net) : 1 700 € = +15,0 % ; Montaigne ≈ 19 Md€ pour +13,2 % → 19 × 15,0/13,2 ≈ −21,6 Md€",obstacle="Un décret suffit ; coût des allègements de cotisations et effet sur l'emploi peu qualifié.")
SET('glucksmann','smic',-11.9,-13.1,-10.6,"Base SMIC juin 2026 (1 477,93 € net) : 1 600 € = +8,3 % ; Montaigne ≈ 19 Md€ pour +13,2 % → 19 × 8,3/13,2 ≈ −11,9 Md€")
SET('melenchon','point_indice',-20.7,-22,-17,"+1 % de point d'indice = 2,07 Md€ ; +10 % (publié) ≈ −20,7 Md€ ; le camp annonce 17 Md€")
SET('retailleau','production',-12,-18,-10,"Détail du camp : C3S 5,3 + forfait social 2,8 + CFE industrielle 1,9 = 10 ; + heures sup sans cotisations ≈ 2 (même valeur que Philippe) ≈ −12 Md€ (CVAE retirée : déjà supprimée par la loi)")
SET('retailleau','energie',1.0,0,3,"Hausse évitée du soutien aux ENR ≈ 1 Md€/an sur 2028-2030")
# enseignants : 3,3 Md€ par +10 %, montée en charge 70 %
SET('philippe','profs',-4.6,-6.6,-2.3,"+10 % = 3,3 Md€ (Montaigne) ; +20 % = 6,6 Md€ ; 70 % en vigueur en 2030 (règle commune) = −4,6")
def ADD(cid,m): 
    if not any(x['id']==m['id'] for x in C[cid]['measures']): C[cid]['measures'].append(m)
PROF_IN=[{"label":"+10 % pour tous les enseignants","value":"≈3,3 Md€/an","source":"Institut Montaigne","url":"https://www.institutmontaigne.org/presidentielle-2022/legislatives-2022/ensemble/revaloriser-les-salaires-des-enseignants-de-10"}]
ADD('lisnard',{"id":"profs","theme":"social","title":"Enseignants +20 %","proposal":"Hausse de 20 % des salaires des enseignants en cinq ans, en échange d'une réorganisation.","claimed":"Non chiffré","claimed_md":None,
  "estimates":[{"source":"Institut Montaigne (+10 %)","year":2022,"value":"+10 % = 3,3 Md€/an","low_md":-3.3,"high_md":-3.3,"url":PROF_IN[0]['url']}],"consensus":"isolé","verdict":"sous_conditions","obstacle":"Financement lié aux économies du plan, non identifiées.",
  "claude":{"id":"profs","central":-4.6,"low":-6.6,"high":-2.3,"method":"ascendant","formula":"+20 % = 6,6 Md€ ; 70 % en vigueur en 2030 (règle commune) = −4,6","inputs":PROF_IN}})
ADD('attal',{"id":"profs","theme":"social","title":"Enseignants +200 à 500 €","proposal":"+200 € net par mois pour les enseignants, jusqu'à 500 € en milieu de carrière.","claimed":"2,5 Md€","claimed_md":-2.5,
  "estimates":[{"source":"La Gazette (équipe Attal)","year":2026,"value":"Coût annoncé : 2,5 Md€","low_md":-2.5,"high_md":-2.5,"url":"https://www.lagazettefrance.fr/article/attal-assume-de-vouloir-augmenter-le-salaire-des-enseignants-via-d-autres-economies-notamment-sur-le-social"}],"consensus":"isolé","verdict":"faisable","obstacle":"Par la loi de finances ; financement par d'autres économies, notamment sociales.",
  "claude":{"id":"profs","central":-2.5,"low":-4,"high":-1.6,"method":"camp","formula":"Seul chiffrage : 2,5 Md€ (équipe du candidat) ; borne basse ≈ 4 Md€ si les 500 € concernent une large part des enseignants","inputs":PROF_IN}})
# immigration : comptée si elle passe, AME séparée (loi ordinaire)
R35="montée en charge : 3,5/15 du cumulé (règle commune, 70 % en 2030)"
SET('retailleau','retraites',2.8,0,9.8,f"Décote : 12 Md€ cumulés sur 5 ans, {R35} → +2,8 Md€ en 2030 ; plan complet 42 Md€ → 9,8 au maximum")
SET('retailleau','immigration',1.6,0,1.6,f"10 Md€ cumulés, {R35} ≈ 2,3 en 2030, comptés si la mesure passe (même règle que Le Pen et Zemmour), dont AME 0,7 comptée à part → 1,6")
SET('le-pen','immigration',7.6,1.9,14.3,"Si la mesure passe : allocations familiales 3,8 + RSA 2,6 + asile 1,2 = 7,6 Md€ (Montaigne) ; AME comptée à part ; bornes 1,9 et 14,3 (montant 2027 du RN, hors AME)")
AME_IN=[{"label":"Crédits AME 2026","value":"1,21 Md€","source":"Public Sénat","url":"https://www.publicsenat.fr/actualites/sante/budget-2026-le-senat-durcit-l-aide-medicale-d-etat"}]
for cid in ('le-pen','retailleau'):
    ADD(cid,{"id":"ame","theme":"immigration","title":"AME remplacée par une aide d'urgence","proposal":"Remplacer l'aide médicale d'État par une aide médicale d'urgence.","claimed":"Inclus dans le volet immigration","claimed_md":None,
      "estimates":[{"source":"Institut Montaigne","year":2024,"value":"≈0,7 Md€/an","low_md":0.7,"high_md":0.7,"url":"https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/synthese"}],"consensus":"concordant","verdict":"sous_conditions","obstacle":"Une loi suffit ; report de dépenses vers l'hôpital (soins urgents).",
      "claude":{"id":"ame","central":0.7,"low":0.6,"high":1.2,"method":"mediane","formula":"Montaigne ≈ 0,7 Md€ ; plafond = crédits totaux de l'AME (≈1,2)","inputs":AME_IN}})
m=M('lisnard','ame'); m.update(title="AME remplacée par une aide d'urgence",proposal="Remplacer l'aide médicale d'État par une aide médicale d'urgence.",verdict='sous_conditions',obstacle="Une loi suffit ; report de dépenses vers l'hôpital (soins urgents).")
m['claude'].update(formula="Montaigne ≈ 0,7 Md€ ; plafond = crédits totaux de l'AME (≈1,2)",inputs=AME_IN)
ADD('lisnard',{"id":"aides5","theme":"immigration","title":"Aides après 5 ans de résidence","proposal":"Titres de séjour divisés par 8 ; aides non contributives réservées aux résidents de plus de 5 ans.","claimed":"Non chiffré","claimed_md":None,"estimates":[],"consensus":"isolé","verdict":"bloque",
  "obstacle":"Chemin : révision de la Constitution (égalité devant les aides, censurée en 2024) et renégociation de la CEDH et du droit de l'UE.","claude":{"id":"aides5","central":0,"low":0,"high":0,"method":"nc","formula":"Non chiffrable : publics et seuils non précisés","inputs":[],"nc":True}})
SET('attal','annee_blanche',5.0,1.8,6.0,"Chiffrages 2026 (3,6 et 4,3 Md€ pour ≈1,3 % d'inflation) rapportés à 1,8 % d'inflation ≈ +5 Md€ ; 1,8 si la plupart des pensions sont exemptées")
SET('glucksmann','heritages',-3.6,-8,0,"Recette : médiane des chiffrages indépendants 7 ; 9 ; 13,8 ; 19 = 11,4 Md€ (le chiffre du camp n'entre pas dans la médiane) − 15 Md€ de baisse de CSG promise = −3,6 Md€")
m=M('le-pen','tva'); m['verdict']='tres_difficile'; m['obstacle']="Électricité : possible par la loi. Gaz, fioul et carburants : la directive 2022/542 interdit les taux réduits sur les énergies fossiles à partir de 2030 ; il faudrait l'unanimité des 27 pour la changer."
ADD('le-pen',{"id":"enr","theme":"energie","title":"Fin des subventions aux renouvelables","proposal":"Supprimer les subventions aux énergies renouvelables, arrêter l'éolien.","claimed":"5 Md€ dès la 1re année","claimed_md":5,
  "estimates":[{"source":"Planète Grandes Écoles (contre-budget RN)","year":2026,"value":"5 Md€ annoncés","low_md":5,"high_md":5,"url":"https://www.planetegrandesecoles.com/budget-marine-le-pen-2027-mesures-contre-budget-rn"}],"consensus":"isolé","verdict":"sous_conditions","obstacle":"Contrats signés maintenus ; seuls les nouveaux soutiens peuvent être arrêtés.",
  "claude":{"id":"enr","central":1.0,"low":0,"high":3,"method":"ascendant","formula":"Même règle que Retailleau : hausse évitée du soutien aux ENR ≈ 1 Md€/an en 2030, les contrats signés étant maintenus","inputs":[]}})
for cid,mid,ob in [('philippe','immigration',"Chemin : le moratoire sur le regroupement familial exige une révision de la Constitution (Préambule de 1946) et une renégociation de la directive 2003/86 ; le reste relève de la loi."),
                   ('attal','immigration',"Chemin : des quotas votés par le Parlement ont été censurés (décision 2023-863 DC) ; il faut réviser la Constitution, et un accord européen pour Schengen."),
                   ('retailleau','securite',"Chemin : inscrire des peines minimales dans un « pacte constitutionnel » suppose une révision de la Constitution (individualisation des peines).")]:
    m=M(cid,mid); m['verdict']='bloque'; m['obstacle']=ob
# ton : même formulation pour une même situation
M('melenchon','jeunes')['obstacle']="15,5 Md€ selon notre calcul, contre 9,5 Md€ annoncés ; une seule source indépendante."
for cid,mid in [('lisnard','depense'),('retailleau','travail')]:
    m=M(cid,mid); m['obstacle']=m['obstacle'].replace(' ; effet récessif','').replace(', effet récessif','').replace(' ; forte contestation probable','').replace(', forte contestation probable','')
C['le-pen']['total']['independent']=C['le-pen']['total']['independent'].replace('seulement ','')
for cid in ('glucksmann','lisnard','melenchon'): C[cid]['total']['low_md']=None; C[cid]['total']['high_md']=None
# mesures annoncées non chiffrées : listées
ADDM={'le-pen':"exonération des hausses de salaire jusqu'à 10 %, impôt sur la fortune financière à la place de l'IFI, donations tous les 10 ans, prêt à taux zéro à la place de MaPrimeRénov'",
 'melenchon':"pension minimale au niveau du SMIC, indexation des pensions sur les salaires, APL +10 %, minimum vieillesse au seuil de pauvreté, abrogation des réformes de l'assurance chômage",
 'glucksmann':"leasing social d'un million de voitures (≈6 Md€ selon le camp)",
 'philippe':"réduction d'impôt à la naissance, deux jours de carence",
 'lisnard':"TVA unique à 25 %, 20 000 places de prison",
 'retailleau':"baisses d'impôts des ménages (21 Md€ cumulés selon le camp), intérêts d'emprunt déductibles"}
for cid,txt in ADDM.items():
    t0=C[cid]['claude_total']; t0['missing']=(t0.get('missing','')+', '+txt).strip(', ')
# --- review 4 : liens morts, sources et formulations (27/10/2026)
FIG="https://www.ofce.sciences-po.fr/pdf-articles/actu/Le-Figaroel.pdf"
URLFIX={
 "https://place-publique.eu/wp-content/uploads/2025/06/20250623_Projet_placepublique_acte1_BAT_BaDef.pdf":"https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf",
 "https://www.publicsenat.fr/actualites/sante/budget-2026-le-senat-durcit-l-aide-medicale-d-etat":"https://www.publicsenat.fr/actualites/sante/budget-2026-le-senat-durcit-les-conditions-de-laide-medicale-detat-et-vote-une-baisse-de-ses-credits-de-200-millions",
 "https://ofce.sciences-po.fr/blog/une-revue-recente-de-la-litterature-sur-les-multiplicateurs-budgetaires-la-taille-compte/?print=pdf":"https://web.archive.org/web/20251007054924/https://www.ofce.sciences-po.fr/blog/une-revue-recente-de-la-litterature-sur-les-multiplicateurs-budgetaires-la-taille-compte/",
}
USED=set()
def fix_urls(o):
    if isinstance(o,dict):
        if o.get('url') in URLFIX:
            USED.add(o['url']); o['url']=URLFIX[o['url']]
            if 'web.archive.org' in o['url']: o['source']=o.get('source','')+' (copie archivée)'
        for v in o.values(): fix_urls(v)
    elif isinstance(o,list):
        for v in o: fix_urls(v)
fix_urls(D)
assert USED==set(URLFIX), f"URLFIX sans effet : {set(URLFIX)-USED}"
# Mélenchon, point d'indice : la coupure de presse archivée par l'OFCE n'existe plus ; chiffrage OFCE à la place
m=M('melenchon','point_indice')
m['estimates']=[e for e in m['estimates'] if e['url']!=FIG]+[{"source":"OFCE (Geerolf et Plane)","year":2024,"value":"+10 % : ≈ 23 Md€/an, dont 7 Md€ pour les collectivités","low_md":-23,"high_md":-23,"url":"https://www.ofce-legislatives2024.fr/analyses/Indice_FP.html"}]
m['claude'].update(low=-23,note="Le camp chiffre +10 % à 17 Md€, soit ≈ +8 % au coût de la Cour des comptes",formula="+1 % de point d'indice = 2,07 Md€ (Cour des comptes) ; +10 % (publié) ≈ −20,7 Md€ ; fourchette de 17 (camp) à 23 Md€ (OFCE) ; Montaigne 20")
# Mélenchon, blocage des prix : formule fidèle au chiffrage Montaigne (9 à 38 Md€, médiane 24 sur 2022-2024)
m=M('melenchon','prix'); MP="https://www.institutmontaigne.org/legislatives-2024/nouveau-front-populaire/bloquer-les-prix-des-produits-de-premiere-necessite/"
for e in m['estimates']:
    if e['source'].startswith('Institut Montaigne'): e.update(value="9 à 38 Md€/an selon les prix de l'énergie, médiane 24 (moyenne des boucliers 2022-2024) ; sans compensation aux producteurs et distributeurs, « neutre pour les finances publiques »",low_md=-38,high_md=-9,url=MP)
k=m['claude']; k['inputs']=[i for i in k['inputs'] if i['url']!=FIG]
for i in k['inputs']:
    if i['source']=='Institut Montaigne': i.update(label="Blocage des prix de l'énergie, prix en baisse",value="9 Md€/an",url=MP)
k['inputs'].append({"label":"Blocage des prix de l'énergie, médiane 2022-2024","value":"24 Md€/an","source":"Institut Montaigne","url":MP})
k['formula']="Institut Montaigne (mesure NFP, 2024) : 9 à 38 Md€/an selon les prix de l'énergie, médiane 24 = moyenne des boucliers 2022-2024 ; retenu : 9 Md€, hypothèse de prix de l'énergie en baisse ; borne basse : la médiane de crise (24)"
# Retailleau : formulation neutre
k=M('retailleau','production')['claude']
assert k.get('note','').startswith('Incohérence interne du camp'); k['note']="Chiffres du camp différents selon les documents (51 Md€ cumulés contre 40 Md€ par an)"
# Attal, retraites : borne de retour à 62 ans = valeur commune
k=M('attal','retraites')['claude']; assert "retour à 62 ans (−14,1)" in k['formula']; k['formula']=k['formula'].replace("retour à 62 ans (−14,1)","retour à 62 ans (−11,8, valeur commune)")
# sources primaires pour les trois mesures qui ne reposaient que sur des sources faibles
CRE={"label":"Soutien aux ENR électriques (métropole)","value":"7,29 Md€ (2026) → 8,38 Md€ (2027), ≈ +1 Md€/an","source":"CRE, délibération n° 2026-149","url":"https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260715_2026-149_CSPE_2026-2027.pdf"}
for cid,mid in (('le-pen','enr'),('retailleau','energie')):
    k=M(cid,mid)['claude']; k['inputs']=k.get('inputs',[])+[CRE]
m=M('le-pen','enr')
m['estimates']=[{"source":"Contre-budget 2027 du RN (Vert)","year":2026,"value":"Plus de 5 Md€ dès la 1re année : fin des subventions, moratoire sur les nouveaux projets, surtaxe sur l'éolien","low_md":5,"high_md":5,"url":"https://vert.eco/chaleurs-actuelles/marine-le-pen-presente-le-contre-budget-du-rn-pour-2027-une-attaque-contre-les-renouvelables-et-les-agences-environnementales/"},
 {"source":"Contre-budget 2026 du RN","year":2025,"value":"Fin des tarifs de rachat des énergies intermittentes : 7,2 Md€ en 2026","low_md":7.2,"high_md":7.2,"url":"https://rassemblementnational.fr/documents/GRN-CONTRE-BUDGET-2026.pdf"}]
m['claude']['note']="Les 7,2 Md€ du contre-budget 2026 ≈ tout le soutien 2026 aux ENR électriques en métropole (7,29 Md€, CRE), contrats en cours compris"
m=M('glucksmann','ukraine'); PP="https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf"
m['proposal']="Augmenter « drastiquement » l'aide militaire à l'Ukraine ; financement par la saisie des avoirs russes gelés proposé en 2025, non repris dans le programme."
m['obstacle']="Saisie des avoirs russes non décidée : faute d'accord, notamment avec la Belgique où Euroclear détient l'essentiel des avoirs, l'UE a choisi en décembre 2025 un prêt de 90 Md€ financé par emprunt commun."
m['estimates']=[{"source":"Place publique, projet « Acte I »","year":2025,"value":"« Augmenter drastiquement l'aide militaire à l'Ukraine » ; montant non précisé","low_md":None,"high_md":None,"url":PP},
 {"source":"R. Glucksmann, lettre « Cap clair »","year":2025,"value":"Armes européennes « drastiquement » augmentées ; saisir les 200 Md€ d'avoirs russes gelés","low_md":None,"high_md":None,"url":"https://raphaelglucksmann.kessel.media/posts/pst_bde552542ce94673b5d60ad3fd1e33c3/je-vous-ecris-dukraine-la-ou-se-joue-lavenir-de-leurope"},
 {"source":"Toute l'Europe","year":2025,"value":"Pas d'accord sur un prêt adossé aux avoirs ; prêt de 90 Md€ à taux zéro par emprunt commun pour 2026-2027","low_md":None,"high_md":None,"url":"https://www.touteleurope.eu/l-ue-dans-le-monde/faute-d-accord-sur-les-avoirs-russes-les-vingt-sept-debloquent-un-pret-de-90-milliards-d-euros-pour-l-ukraine/"}]
m['claude'].update(formula="Non chiffrable : ampleur de la hausse non publiée ; pour ordre de grandeur, doubler les livraisons françaises de 2025 ≈ −0,9 Md€",
 note="Indicatif : matériels livrés 0,86 Md€ en 2024 et 0,94 Md€ en 2025, soutien militaire total 6,5 Md€ de 2022 à 2025 (ministère des Armées) ; l'accord de février 2024 prévoyait « jusqu'à 3 Md€ » pour 2024",
 inputs=[{"label":"Matériels livrés à l'Ukraine ; soutien militaire 2022-2025","value":"0,86 Md€ (2024), 0,94 Md€ (2025) ; 6,5 Md€ au total","source":"Ministère des Armées, rapport au Parlement 2026","url":"https://www.defense.gouv.fr/sites/default/files/ministere-armees/Rapport%20au%20Parlement%202026%20sur%20les%20exportations%20d%E2%80%99armement%20de%20la%20France%20(12082026).pdf"},
 {"label":"Accord de sécurité France-Ukraine","value":"Jusqu'à 3 Md€ d'aide militaire supplémentaire en 2024","source":"Élysée","url":"https://www.elysee.fr/emmanuel-macron/2024/02/16/visite-de-volodymyr-zelensky-president-de-lukraine"}])
m=M('attal','travail')
m['proposal']="Supprimer le contingent annuel d'heures supplémentaires (220 h par salarié à défaut d'accord) et réformer l'assurance chômage pour inciter au travail."
m['estimates']=[{"source":"attalpresident.fr, travail et salaires","year":2026,"value":"Fin du plafond d'heures sup ; réforme de l'assurance chômage : +100 000 emplois, sans chiffrage en euros","low_md":None,"high_md":None,"url":"https://attalpresident.fr/programme/travail-salaires"},
 {"source":"Proposition de loi n° 1791 (cosignée par G. Attal)","year":2025,"value":"Affiliation 8 mois sur 20, durée maximale 15 mois : 3,6 Md€ d'économies (estimation 2024)","low_md":3.6,"high_md":3.6,"url":"https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf"}]
m['claude'].update(note="Indicatif : si la réforme reprend la proposition de loi de 2025, ≈ +3,6 Md€ ; le programme n'en donne pas les paramètres. Au-delà de 220 h, les heures sup sont déjà possibles avec un repos compensateur",
 inputs=[{"label":"Contingent annuel d'heures supplémentaires","value":"220 h par salarié à défaut d'accord","source":"Service-public.fr","url":"https://www.service-public.gouv.fr/particuliers/vosdroits/F2391"}])
# --- review 5 : simulateur, pertes et gains manquants (27/10/2026)
SQ=D['statu_quo']
SQ['carence_public']=1; SQ['carence_url']="https://www.service-public.gouv.fr/particuliers/vosdroits/F13861"
SQ['chomage_mois']=18; SQ['chomage_url']="https://www.service-public.gouv.fr/particuliers/vosdroits/F14860"
SQ['courses_url']="https://www.insee.fr/fr/statistiques/5370353"
SQ['rsa_etrangers_url']="https://www.service-public.gouv.fr/particuliers/vosdroits/F19778"
# aides réservées : même règle de calcul pour les quatre candidats qui en proposent (perte des allocations familiales et des minima selon la condition propre à chacun)
for cid,rule in (('le-pen',{"af":"nonfr","minima":"lt5"}),('zemmour',{"af":"hors","minima":"hors"}),('lisnard',{"af":"lt5","minima":"lt5"}),('retailleau',{"af":"lt5","minima":"lt5"})):
    s=C[cid]['sim']; s.pop('alloc_perte_etrangers',None); s.pop('alloc_perte_scope',None); s['etr']=rule
# enseignants : les hausses chiffrées dans nos totaux apparaissent aussi dans le simulateur
C['lisnard']['sim']['enseignants_pct']=20; C['lisnard']['sim']['enseignants_note']="+20 % en cinq ans, en échange d'une réorganisation des missions"
C['attal']['sim']['enseignants_eur']={"montant":200,"note":"+200 € net par mois, jusqu'à 500 € en milieu de carrière (montant minimal retenu)"}
C['philippe']['sim']['enseignants_note']="+20 % d'ici la fin du mandat"
# TVA supprimée sur les produits de première nécessité (comptée dans le total)
C['le-pen']['sim']['tva_courses']={"part":0.75,"note":"TVA de 5,5 % supprimée sur une centaine de produits de première nécessité, soit environ les trois quarts du panier (notre chiffrage rapporté à la TVA sur l'alimentation à domicile), si la baisse est répercutée"}
# jours de carence des agents publics, durée d'indemnisation du chômage
C['philippe']['sim']['carence_jours']=2; C['retailleau']['sim']['carence_jours']=3; C['zemmour']['sim']['carence_jours']=3
C['philippe']['sim']['chomage_duree']={"mois":12,"avant":50}
# jeunes parents : mesure comptée dans le total (−3 Md€), absente du simulateur
C['philippe']['sim']['ir_jeunes_parents']={"note":"Pas d'impôt sur le revenu pendant 3 ans pour les jeunes parents des classes moyennes","max":2*SQ.get('salaire_moyen',2733)}
# simulateur, review 5 bis : audit indépendant du 27/10/2026
D['asof']='29 octobre 2026'
for k,v in (('smic_url',"https://www.service-public.gouv.fr/particuliers/vosdroits/F2300"),):
    SQ[k]=v
SQ['alloc_familiales']['url']="https://www.service-public.gouv.fr/particuliers/vosdroits/F13213"
SQ['ir']['url_decote']="https://www.service-public.gouv.fr/particuliers/vosdroits/F34328"
SQ['retraite']['url']="https://www.service-public.gouv.fr/particuliers/vosdroits/F14043"
SQ['salaries']=26965000; SQ['salaries_url']="https://www.insee.fr/fr/statistiques/8733039?sommaire=8733125"
# heures sup : seules la CSG et la CRDS restent dues (impôt et cotisations salariales déjà exonérés)
C['philippe']['sim']['overtime']={"label":"Heures sup sans impôt ni cotisation"}
C['retailleau']['sim']['overtime']={"label":"Heures sup sans cotisation (même calcul que Philippe, faute de précision)"}
# jeunes parents : exonération sous 3 000 € d'impôt, réduction de 3 000 € au-delà (source du camp, 8/10/2026)
C['philippe']['sim']['ir_jeunes_parents']={"note":"Pas d'impôt sur le revenu pendant les 3 premières années de l'enfant","plafond":3000}
# allocation unique : 350 € par mois et par enfant, dégressive (source du camp) ; aides fusionnées non déduites
af=C['philippe']['sim']['alloc_familiales']; af['par_enfant']=True
af['note']="Allocation unique de 350 €/mois par enfant dès le 1er enfant ; moitié supposée au-delà de 3 000 € net (dégressivité non publiée) ; les aides qu'elle remplace (supplément familial, prime de naissance…) ne sont pas déduites"
# Retailleau : plafond publié des aides non contributives (70 % du SMIC net par adulte)
C['retailleau']['sim']['plafond_aides']={"pct":0.7,"note":"Total des aides non contributives plafonné à 70 % du SMIC net par adulte (foyer d'un adulte supposé)"}
C['retailleau']['sim']['minima_sociaux']="RSA, prime d'activité et ASS fusionnés, avec 15 h d'activité ; total des aides non contributives plafonné à 70 % du SMIC net par adulte."
C['retailleau']['sim']['tous']=["Fin de MaPrimeRénov' : plus d'aide de l'État pour isoler un logement ou changer de chauffage."]
C['retailleau']['sim']['etr']={"af":"lt5w","minima":"lt5w"}
C['le-pen']['sim']['etr']={"af":"nonfr","minima":"lt5w"}
# Mélenchon : taux publiés (note LFI d'octobre 2026)
C['melenchon']['sim']['fonctionnaires']="Hausse du point d'indice de 10 % ; 10 000 enseignants et 10 000 soignants recrutés."
C['melenchon']['sim']['minima_sociaux']="Toutes les prestations indexées ; allocations familiales et APL +10 % (non comptés dans notre total) ; minimum vieillesse porté au seuil de pauvreté."
C['melenchon']['sim']['carburant']={"prix":1.70,"actuel":2.21,"note":"Prix du carburant bloqué à 1,70 €/l par décret, contre ≈ 2,21 €/l en octobre 2026 (SP95, relevé du ministère) ; blocage de 6 mois au plus par décret"}
C['melenchon']['sim']['patrimoine']=[{"seuil":300000,"effet":"Fin de la flat tax : dividendes et intérêts imposés au barème de l'impôt sur le revenu."}]+C['melenchon']['sim'].get('patrimoine',[])
m=M('melenchon','prix'); m['proposal']="Bloquer les prix de l'alimentation et de l'énergie de base ; carburant ramené à 1,70 €/l par décret."
# Glucksmann : baisse de CSG financée par l'impôt sur les héritages, entièrement comptée dans le total
C['glucksmann']['sim']['salaire_net']={"gain_mensuel":round(15e9/SQ['salaries']/12,1),"ref":SQ.get('salaire_moyen',2733),"prorata":True,"sans_plafond":True,"public":"salariés",
 "note":"Baisse de la CSG sur les salaires : 15 Md€ répartis au prorata des salaires (27 millions de salariés, Insee), soit ≈ 46 €/mois au salaire moyen (notre calcul)"}
C['glucksmann']['sim'].pop('salaire_note',None)
C['glucksmann']['sim']['service_jeunes']="Service obligatoire de 10 mois : indemnité supposée égale à celle du service civique actuel"
# Attal : 1 000 € à la naissance (compté dans le total)
C['attal']['sim']['bebe']="1 000 € placés par l'État sur un compte retraite à la naissance, bloqués jusqu'à la retraite"
C['attal']['sim']['jeunes']="Réseaux sociaux interdits aux moins de 15 ans."
# Zemmour : jours de carence hors de la mesure chiffrée, donc en note seulement (même règle que les ruptures conventionnelles de Retailleau)
C['zemmour']['sim'].pop('carence_jours',None)
# Le Pen : donations, droit actuel précisé
C['le-pen']['sim']['heritage']=[{"seuil":100000,"effet":"Donations exonérées jusqu'à 100 000 € par enfant tous les 10 ans, contre tous les 15 ans aujourd'hui (version 2024)."}]
# --- review 6 : arbitrages tranchés par les règles communes et les faits (27/10/2026), relus par une relecture indépendante
# Philippe, allocation unique : 350 € par enfant (source du camp), dégressivité et aides fusionnées non publiées
# → paramètre clé non publié : non chiffrable, fourchette indicative en note (même règle que l'allocation unique de Lisnard)
PHI="https://www.edouardphilippe.fr/actualites/trois-principales-annonces-dedouard-philippe-a-lheure-de-verite"
SET('philippe','famille',0,0,0,"Non chiffrable : 350 € par mois et par enfant, dégressifs selon le revenu (seuils non publiés), « à coût constant » en fusionnant des aides existantes (liste non complète)",
    note="Indicatif : de 0 (coût constant annoncé par le camp) à environ −17,5 Md€ : 350 € par enfant pour les familles d'un et deux enfants (3,58 M × 4 200 € + 3,04 M × (700 − 152 €) × 12, allocations familiales actuelles déduites), divisé par 2 pour la dégressivité (hypothèse) ; familles de 3 enfants et plus et autres aides fusionnées non comptées",
    proposal="350 €/mois par enfant dès le premier enfant, dégressive selon le revenu, à coût constant en fusionnant des aides existantes.")
m=M('philippe','famille'); m['claimed']="À coût constant, selon le camp"
m['claude']['inputs'].append({"label":"Annonce du camp","value":"350 €/mois par enfant, dégressive avec le revenu, à coût constant","source":"Site d'Édouard Philippe (8/10/2026)","url":PHI})
# Retailleau, fusion des minima : le « −30 % » est sourcé (présentation du camp, Public Sénat 7/01/2026) → calcul ascendant
# inchangé (+5,5) ; il recoupe l'objectif du camp (30 Md€ sur 5 ans, chômage compris, ≈ 7 Md€ en 2030 par la règle 3,5/15).
# Le plafond à 70 % du SMIC reste non compté : le seul chiffrage (iFRAP) porte sur un autre dispositif.
PS1="https://www.publicsenat.fr/actualites/politique/la-fete-est-finie-bruno-retailleau-veut-supprimer-les-35-heures-inciter-a-la-reprise-dactivite-et-plafonner-les-aides-sociales-pour-relancer-lemploi"
PS2="https://www.publicsenat.fr/actualites/economie/presidentielle-2027-bruno-retailleau-sengage-sur-un-plan-deconomies-de-pres-de-200-milliards-deuros-sil-est-elu"
k=M('retailleau','travail')['claude']; assert k['central']==5.5 and k['method']=='ascendant'
k['note']="Plafond à 70 % du SMIC non compté : son seul chiffrage (iFRAP, 12 à 34 Md€ selon le plafond) porte sur un autre dispositif, une allocation unique versée en crédit d'impôt qui s'éteint au 8e décile. Objectif du camp : 30 Md€ sur cinq ans pour le chômage et les prestations, soit ≈ 7 Md€ en 2030 selon la règle commune"
k['inputs']+=[{"label":"Allocation fusionnée","value":"−30 %","source":"Public Sénat, présentation du plan (7/01/2026)","url":PS1},
              {"label":"Objectif du camp, chômage et prestations","value":"30 Md€ sur cinq ans","source":"Public Sénat, plan de 197 Md€ (12/10/2026)","url":PS2}]
sr=C['retailleau']['sim']
sr['baisse_minima']={"pct":30,"note":"RSA, prime d'activité et ASS fusionnés et réduits de 30 % (présentation du camp)"}
sr['minima_sociaux']="RSA, prime d'activité et ASS fusionnés et réduits de 30 %, avec 15 h d'activité ; total des aides non contributives plafonné à 70 % du SMIC net par adulte."
# Mélenchon, blocage des prix : médiane des chiffrages publiés, Institut Montaigne (médiane 24 Md€) et Gouvernement (≈ 20 Md€),
# soit 22 ; l'hypothèse basse de 9 Md€ (prix de l'énergie en baisse) est contredite par les prix pétroliers d'octobre 2026
NPG="https://www.ecologie.gouv.fr/sites/default/files/documents/NPG-2026.10.23.pdf"
m=M('melenchon','prix'); k=m['claude']; MONT=k['inputs'][0]['url']; assert 'institutmontaigne' in MONT
k.update(central=-22,low=-38,high=0,method="médiane",formula="Médiane des chiffrages publiés : Institut Montaigne (2024), médiane 24 Md€/an (moyenne des boucliers 2022-2024, « risque budgétaire en cas de résurgence d'une crise énergétique ») et Gouvernement (2024), ≈ 20 Md€/an, soit 22 ; hypothèse basse de 9 Md€ (prix en baisse) écartée, les prix pétroliers d'octobre 2026 étant au niveau de la crise de 2022 (SP95 2,18 €/l, gazole 2,35 €/l, Brent 119 $) ; borne haute 0 si le blocage se fait sans compensation publique",
    note="Carburant à 1,70 €/l par décret (note LFI d'octobre 2026), rangé parmi les dépenses du programme ; prix de l'électricité et du gaz de 2026 non relevés ici")
k['inputs']=[i for i in k['inputs'] if '9 Md€' not in i.get('value','')]+[
    {"label":"Estimation du Gouvernement (2024)","value":"≈ 20 Md€/an","source":"Institut Montaigne, citant le Gouvernement","url":MONT},
    {"label":"Prix à la pompe, semaine du 23 octobre 2026","value":"SP95-E5 2,18 €/l ; gazole 2,35 €/l ; Brent 119 $","source":"Ministère de la Transition écologique, prix et marges des produits pétroliers","url":NPG}]
m['estimates'].append({"source":"Gouvernement (cité par l'Institut Montaigne)","year":2024,"value":"≈ 20 Md€/an","low_md":-20,"high_md":-20,"url":MONT})
cb=C['melenchon']['sim']['carburant']; assert cb['actuel']==2.21
cb.update(actuel=2.18,note="Prix du carburant bloqué à 1,70 €/l par décret, contre 2,18 €/l pour le SP95 la semaine du 23 octobre 2026 (relevé du ministère) ; blocage de 6 mois au plus par décret")
# Le Pen, TVA sur l'énergie : même règle que les héritages de Glucksmann (le chiffre du camp n'entre pas dans la médiane)
# et que pour Mélenchon (chiffrages crédibles seulement : francebudget.fr est classé source faible) → médiane Bercy 16,8 / Montaigne 11,3
k=M('le-pen','tva')['claude']; assert k['central']==-14.5 and k['note'].startswith("Le périmètre")
IDEP=[i['url'] for i in k['inputs'] if 'institut-entreprise' in i['url']][0]
k.update(central=-14.1,low=-16.8,high=-11.3,formula="Médiane des chiffrages indépendants : Bercy 16,8 et Institut Montaigne 11,3 Md€ = 14,1 Md€ (le chiffre du camp, 12,2 Md€, et le simulateur francebudget.fr, 17,4 Md€, source faible, n'entrent pas dans la médiane)")
k['note']+=" ; Bercy et l'Institut Montaigne chiffrent aux prix de 2024 ; le coût « progresse avec les prix » (Institut de l'Entreprise, octobre 2026, Brent au-dessus de 100 $)"
for i in k['inputs']:
    if i['url']==IDEP: i.update(label="Chiffre du camp (contre-budget), repris par l'Institut de l'Entreprise",source="Institut de l'Entreprise (2026)")
# simulateur : plus de gain pour l'allocation de Philippe (mesure non chiffrable), une note à la place
sp=C['philippe']['sim']; sp.pop('alloc_familiales',None)
sp['famille']="Allocation unique de 350 €/mois par enfant dès le 1er enfant, dégressive selon le revenu, en remplacement d'aides existantes : non chiffrable (seuils et aides remplacées non publiés), donc non comptée ici."
# --- review 7 : décisions prises sur délégation du porteur du projet (27/10/2026)
# S053 : le simulateur applique tout paramètre publié et confirmé, compté ou non dans le total (pertes comme gains) ;
# si un paramètre clé manque, une note le dit. Mélenchon : allocations familiales et APL +10 % (note LFI d'octobre 2026).
SQAF=D['statu_quo']['alloc_familiales']; sm=C['melenchon']['sim']; assert sm.get('alloc_familiales') is None
sm['alloc_familiales']={**{n:round(SQAF[n]*1.1,2) for n in ('1','2','3','par_enfant_sup')},"note":"Allocations familiales +10 % (note LFI d'octobre 2026), hors de notre total"}
# logement (même règle S053) : APL calculées à partir du montant indiqué ; notes pour les mesures sans paramètre publié
sm['apl_pct']=10; sm['apl_note']="APL +10 % (note LFI d'octobre 2026), hors de notre total"
for cid,r in [('le-pen','nonfr'),('retailleau','lt5w'),('lisnard','lt5'),('zemmour','hors')]: C[cid]['sim']['etr']['apl']=r
C['le-pen']['sim']['logement']=[{"when":["credit","proprio"],"t":"MaPrimeRénov' remplacée par un prêt à taux zéro « 100 % rénov » : conditions non publiées, non calculé ici."}]
C['retailleau']['sim']['logement']=[{"when":["credit"],"kids":True,"t":"Intérêts d'emprunt de la résidence principale déductibles à 50, 75 ou 100 % selon le nombre d'enfants : forme et plafond non publiés, non calculé ici."},
    {"when":["loc"],"t":"Fin de l'encadrement des loyers là où il s'applique (Paris, Lyon, Lille…) : effet sur votre loyer non chiffré."}]
C['philippe']['sim']['logement']=[{"when":["loc","credit","proprio","heberge"],"kids":True,"t":"Prêt à taux zéro pour acheter plus grand à l'arrivée d'un enfant : montant et conditions non publiés, non calculé ici."}]
# --- review 8 : simulateur, second audit indépendant (27/10/2026) ; sources relues
SQ['retraite'].update(duree=43,duree_des=1966,duree_url="https://www.cor-retraites.fr/sites/default/files/2026-06/RA_Part1_Chap2.pdf")
SQ['chomage_url']="https://www.service-public.gouv.fr/particuliers/vosdroits/F14860"
# heures sup : « zéro cotisation et zéro impôt… hormis CSG et CRDS » (Retailleau, Public Sénat 7/01/2026) ; « défiscalisées et exonérées de cotisation » (Philippe) :
# pour le salarié, impôt et cotisations sont déjà exonérés, aucune baisse de CSG n'est annoncée → plus de gain calculé (même règle pour les deux)
C['philippe']['sim']['overtime']={"label":"Heures sup sans impôt au-delà de 35 h et sans cotisation au-delà de 37 h"}
C['retailleau']['sim']['overtime']={"label":"Heures sup sans cotisation ni impôt, hors CSG et CRDS, au-delà de 1 607 h par an"}
# APL « réservées » aux Français (Sud Radio, discours d'Hénin-Beaumont, 13/09/2026)
e=C['le-pen']['sim']['etrangers']; assert "AAH et APL après 5 ans de travail ; allocations familiales réservées aux foyers avec un parent français ;" in e
C['le-pen']['sim']['etrangers']=e.replace("AAH et APL après 5 ans de travail ; allocations familiales réservées aux foyers avec un parent français ;","AAH après 5 ans de travail ; allocations familiales réservées aux foyers avec un parent français ; APL réservées aux Français ;")
# durée de cotisation publiée pour le taux plein
for cid,n in (('le-pen',42),('melenchon',40),('philippe',45)): C[cid]['sim']['retraite']['duree']=n
# jour de carence « d'ordre public » dans le privé (Public Sénat, 12/10/2026)
C['retailleau']['sim']['carence_prive']="1 jour de carence « d'ordre public » que l'employeur ne pourra plus prendre en charge ; perte seulement si votre employeur couvre aujourd'hui la carence et si vous êtes arrêté"
# plafond : « le total des aides non contributives qu'un Français peut percevoir » ; modulation familiale non publiée
C['retailleau']['sim']['plafond_aides']={"pct":0.7,"note":"Total des aides non contributives (minima et APL) plafonné à 70 % du SMIC net, calculé pour une personne seule",
  "famille":"Total des aides non contributives plafonné à 70 % du SMIC : modulation selon la famille non publiée (exemple du camp : un couple avec deux enfants passerait de 2 375 à 1 685 € d'aides) ; non calculé ici"}
ch=C['retailleau']['sim']['chomeurs']; assert "ruptures conventionnelles limitées à 6 mois" in ch
C['retailleau']['sim']['chomeurs']=ch.replace("ruptures conventionnelles limitées à 6 mois","indemnisation limitée et plafonnée après une rupture conventionnelle (durée non publiée)")
# Mélenchon (note LFI d'octobre 2026) : pension minimale au niveau du SMIC pour une carrière complète ; cantine scolaire gratuite (3,6 Md€)
sm=C['melenchon']['sim']; sm['pension_min']={"montant":sm['smic_net'],"note":"Pension minimale au niveau du SMIC pour une carrière complète (note LFI d'octobre 2026), hors de notre total"}
sm['famille']="Cantine scolaire gratuite (note LFI d'octobre 2026, 3,6 Md€) : gain selon vos frais de cantine, non calculé ici ; hors de notre total."
sm['retraites_actuels']+=" Minimum vieillesse porté au seuil de pauvreté."
C['le-pen']['sim']['retraites_actuels']+=" Minimum vieillesse à 1 000 €/mois (il est déjà de 1 043,59 € en 2026)."
cb=sm['carburant']; cb['note']=cb['note'].replace("blocage de 6 mois au plus par décret","blocage de 6 mois au plus par décret, supposé prolongé par la loi comme dans notre chiffrage")
# Le Pen : TVA à 5,5 % sur le gaz et le carburant contraire à la directive 2022/542 après 2030 (notre obstacle)
sr=C['retailleau']['sim']; sr['minima_sociaux']=sr['minima_sociaux'].replace('plafonné à 70 % du SMIC net par adulte','plafonné à 70 % du SMIC net par personne')
C['le-pen']['sim']['tva_energie_cond']="si la baisse est répercutée ; pour le gaz et le carburant, au-delà de 2030, seulement si les 27 changent la directive"
# Zemmour : mesures de 2022 non reconfirmées, signalées comme telles
sz=C['zemmour']['sim']
sz['fonctionnaires']=sz['fonctionnaires'].replace("trois jours de carence.","trois jours de carence (programme 2022, non reconfirmé).")
sz['minima_sociaux']=sz['minima_sociaux'].replace("RSA limité à 3 ans pour les personnes aptes au travail ;","RSA limité à 3 ans pour les personnes aptes au travail (programme 2022, non reconfirmé) ;")
sz['independants']=sz['independants'].replace("(paramètres 2022).","(programme 2022, non reconfirmée en 2026, non comptée).")
assert 'non reconfirmé' in sz['fonctionnaires'] and 'non reconfirmé' in sz['minima_sociaux'] and 'non comptée' in sz['independants']

# --- review 9 : audit de cohérence des chiffres (27/10/2026) ; corrections vérifiées
# Philippe, retraites : la formule donne 1,8 + 4 = 5,8 (même base que Lisnard et Zemmour), pas 6
k=M('philippe','retraites')['claude']; assert k['central']==6; k['central']=5.8
k['formula']="Fin de la suspension ≈ +1,8 Md€ + 65 ans au lieu de 64 en 2030 (17,6 − 13,6 = +4) = +5,8 Md€"
# Mélenchon, retraites : passage à 60 ans rendu reproductible (moitié du surcoût au-delà de 62 ans en 2030)
k=M('melenchon','retraites')['claude']; assert k['central']==-32.2; k['central']=-32.0
k['formula']=k['formula'].replace("moitié du surcoût en 2030 (50 à 58 Md€ à pleine charge), ≈ 20,4 ; total ≈ −32,2","moitié du surcoût au-delà de 62 ans en 2030 : (54 − 13,6) / 2 ≈ 20,2 (retour à 60 ans : 50 à 58 Md€ à pleine charge, médiane 54 ; 13,6 déjà rendus par le retour à 62 ans) ; total ≈ −32,0")
assert '−32,0' in k['formula']
# Zemmour, impôts de production (hors total) : 30,4 − 6 − 4 = 20,4
k=M('zemmour','production')['claude']; assert k['central']==-21; k['central']=-20.4; k['formula']="30,4 Md€ − 6 Md€ d'IS récupéré − CVAE déjà supprimée (≈4) = −20,4 Md€"
# Le Pen : note contraire à la règle commune (CVAE déjà supprimée) ; proposition alignée sur le chiffre du camp affiché
k=M('le-pen','production')['claude']; assert 'CVAE pourrait' in k['note']; k['note']="Suppose la CFE incluse ; CVAE retirée, déjà supprimée par la loi en 2030 (règle commune)"
m=M('le-pen','ue'); assert 'autour de 5 Md€' in m['proposal']; m['proposal']="Réduire la contribution française au budget européen (9 Md€ en 2027, 13 Md€ en 2031 selon le contre-budget)."
# Retailleau, peines planchers : même lecture que le quiz et le volet Vie quotidienne (IPP 2024)
m=M('retailleau','securite'); e=m['estimates'][0]; assert e['source'].startswith('Terra Nova')
e['value']="2007-2014 : ≈4 000 années de détention de plus par an"
m['estimates'].insert(1,{"source":"IPP (note n° 105)","year":2024,"value":"Peines planchers de 2007 : récidive ciblée −13 % à quatre ans ; prononcées dans 38 % des cas possibles","low_md":None,"high_md":None,"url":"https://www.ipp.eu/wp-content/uploads/2024/03/Note_IPP_105_peines_planchers.pdf"})
# mesures non chiffrables : même formule pour toutes (« Non chiffrable : paramètre non publié »), l'ordre de grandeur reste en note
for cid,mid,f in (('glucksmann','ecole',"Non chiffrable : ampleur des hausses de salaire et des recrutements non publiée (règle commune : 3,3 Md€ par tranche de +10 % de salaire des enseignants)"),
                  ('melenchon','niches',"Non chiffrable : taux de rabot non publié (les trois niches visées pèsent ≈ 20 Md€ : crédit d'impôt recherche 7,65, Dutreil ≈ 5,3, emploi à domicile 6,86)"),
                  ('lisnard','fonction',"Non chiffrable : part des départs non remplacés non publiée (règle commune : 61,6 k€ par poste, moitié rendue aux agents, 70 % du plan en 2030)"),
                  ('lisnard','allocation',"Non chiffrable : plafond non publié (scénarios iFRAP : 12 à 34 Md€ selon le plafond)")):
    k=M(cid,mid)['claude']; assert k.get('nc'), (cid,mid); k['formula']=f
# « Ce qui n'est pas compté » : pas de mesure comptée dans la liste
t0=C['attal']['claude_total']; assert 'salaires des enseignants, ' in t0['missing']; t0['missing']=t0['missing'].replace('salaires des enseignants, ','')
t0=C['philippe']['claude_total']; assert "réduction d'impôt à la naissance, " in t0['missing']; t0['missing']=t0['missing'].replace("réduction d'impôt à la naissance, ","")

# --- review 10 : simulateur, précision de l'impôt (27/10/2026) ; service-public F34328 (revenus 2025)
# net imposable = net + CSG non déductible (2,4 %) et CRDS (0,5 %) sur 98,25 % du brut, brut ≈ net / 0,78 → ≈ net × 1,036
SQ['ir'].update(net_imposable=1.036,plafond_demi_part=1807,plafond_parent_isole=4262)
C['melenchon']['sim'].setdefault('tous',[]).append("Prix de l'alimentation et de l'énergie de base bloqués : produits et niveaux non publiés, effet sur vos dépenses non calculé ici (seul le carburant à 1,70 €/l l'est).")

# --- review 11 : audit des programmes, vérifié à la source et tranché par les règles communes (27/10/2026) ; registre S070
# Règles : une mesure se juge reconfirmée mesure par mesure ; budgets publiés ligne à ligne (RN, LFI, Retailleau, Zemmour) : toute
# ligne d'au moins 1 Md€ non couverte par une fiche est ajoutée ; dépenses et baisses d'impôts au montant (médiane indépendante, sinon
# chiffre du camp ±50 %, une enveloppe vaut son montant) ; recettes et économies seulement avec un chiffrage indépendant ou un paramètre
# publié, sinon listées « non comptées » ; une suppression d'aide compte pour sa seule part publique ; même calcul pour les postes publics.
NEW=json.load(open('data/ajouts_programmes.json'))  # mesures ajoutées, sources et formules relues (prog/*.out.json de la session)
for x in NEW: ADD(x['candidat'],x['mesure'])
# Glucksmann : coût des enseignants publié (30/08/2026) → chiffrable, règle commune ; Ukraine : saisie des avoirs russes (octobre 2026)
m=M('glucksmann','ecole'); m['claude'].pop('nc',None)
SET('glucksmann','ecole',-4.2,-6.0,-2.3,"+10 % pour tous = 3,3 Md€ (règle commune) ; avec la hausse graduée jusqu'à +25 % en milieu de carrière, ≈ 6 Md€ selon le candidat, soit ≈ +18 % en moyenne au barème commun (6 / 3,3 × 10) ; hausse planifiée sur 5 ans : 70 % en vigueur en 2030 (règle commune) = −4,2 ; bornes : −6 (hausse complète dès 2030) et −2,3 (+10 % seul, 70 %)",method='camp',note="Seul chiffrage de la hausse graduée : celui du candidat (aucun chiffrage indépendant) ; la part +10 % pour tous suit la valeur commune. Baisse des effectifs par classe (à effectif enseignant constant selon le camp) et rénovation des écoles non chiffrées. Simulateur : enseignants_pct = 10, note « jusqu'à +25 % en milieu de carrière dans le primaire » (même champ que Lisnard). Fermer S011.",title='Enseignants +10 % à +25 %',proposal="Loi quinquennale pour l'école : +10 % de salaire pour tous les enseignants, puis hausse graduée jusqu'à +25 % en milieu de carrière dans le primaire ; moins d'élèves par classe grâce à la baisse démographique ; rénovation des écoles.",claimed='≈ 6 Md€ (candidat, France 2, 30/08/2026)')
m['claude']['inputs']=m['claude'].get('inputs',[])+[{'label': 'Hausse annoncée', 'value': "+10 % pour tous, jusqu'à +25 % en milieu de carrière ; « près de 6 milliards »", 'source': 'Capital (France 2, 30/08/2026)', 'url': 'https://fr.finance.yahoo.com/actualites/salaires-enseignants-rapha%C3%ABl-glucksmann-assure-184327007.html'}]
m['estimates'].append({'source': 'Capital (France 2)', 'year': 2026, 'value': '+10 % pour tous, jusqu’à +25 % ; « près de 6 milliards » selon le candidat', 'low_md': -6, 'high_md': -6, 'url': 'https://fr.finance.yahoo.com/actualites/salaires-enseignants-rapha%C3%ABl-glucksmann-assure-184327007.html'})
m=M('glucksmann','ukraine'); m['proposal']="Augmenter « drastiquement » l'aide militaire à l'Ukraine, financée par la saisie des avoirs publics russes gelés en Europe (proposée de nouveau en octobre 2026)."; m['estimates'].append({'source': 'LCP', 'year': 2026, 'value': 'Propose de saisir les avoirs publics russes gelés pour financer l’aide (octobre 2026)', 'low_md': None, 'high_md': None, 'url': 'https://lcp.fr/actualites/glucksmann-faure-royal-maurel-guedj-quelles-differences-entre-les-candidats-a-la'})
t=C['glucksmann']['claude_total']; assert "leasing social d'un million de voitures (≈6 Md€ selon le camp)" in t['missing']
t['missing']=t['missing'].replace("leasing social d'un million de voitures (≈6 Md€ selon le camp)","leasing social pour 100 000 auxiliaires de vie (« moins de 1 Md€ par an » selon le camp)")
C['glucksmann']['sim'].setdefault('tous',[]).append("Chèque énergie triplé (500 € par an) et ouvert aux classes moyennes : seuils non publiés, non calculé ici.")
# Philippe : 3 jours de carence (site officiel), fonds climat net des fonds qu'il remplace
SET('philippe','chomage',3.1,1.1,6.1,'Chômage : entre iFRAP (≈1) et Unédic (≈6), ajusté des réductions déjà votées ≈ +3 ; carence de 1 à 3 jours dans la fonction publique : +0,1 (216 − 108 M€, même valeur que Retailleau) ≈ +3,1 Md€',proposal='Indemnisation maximale de 12 mois (contre 18) avant 50 ans ; 3 jours de carence pour tous les arrêts maladie, dans le privé comme dans le public.',note="Dans le privé, les 3 jours de carence existent déjà pour les indemnités de la Sécurité sociale ; le site ne dit pas que l'employeur ne pourra plus les couvrir (à la différence du jour « d'ordre public » de Retailleau) : aucun effet compté. Simulateur : carence_jours = 3 ; sim.fonctionnaires « trois jours de carence ». Liste « non compté » : retirer « deux jours de carence ».")
SET('philippe','fonds_climat',-0.9,-1.1,-0.6,"2 Md€ − crédits actuels des deux fonds : fonds Barnier 0,29 + Fonds vert 0,84 (loi de finances 2026, autorisations d'engagement) = 1,13 → −0,9 Md€ ; bornes : Fonds vert gelé à 0,65 (−1,1) ; Fonds vert en crédits de paiement 1,085 (−0,6)",proposal="Fonds unique d'adaptation au changement climatique de 2 Md€ par an, réunissant le fonds Barnier et le Fonds vert.",note="Le Fonds vert finance aussi d'autres projets que l'adaptation ; la fusion les reprend tous. Recoupé par l'annonce d'un « doublement du Fonds vert » (iFRAP).")
t=C['philippe']['claude_total']; assert ', abondement de 500 € au premier contrat, deux jours de carence' in t['missing']
t['missing']=t['missing'].replace(', abondement de 500 € au premier contrat, deux jours de carence','').replace('défense','défense hors réservistes et volontaires',1)
sp=C['philippe']['sim']; sp['carence_jours']=3; sp['fonctionnaires']=sp['fonctionnaires'].replace('deux jours de carence','trois jours de carence')
# Retailleau : MaPrimeRénov' à sa seule part publique ; 15 Md€ de cotisations patronales (montants « entreprises » annuels) ; heures sup comprises dans ces 15 Md€
SET('retailleau','fin_maprimerenov',2.0,1.2,2.1,"Part de MaPrimeRénov' payée par des fonds publics en 2026 : dotation de l'État à l'Anah 1,45 Md€ (programme 135) + recettes des quotas carbone ≈ 0,6 Md€ ≈ +2,0 Md€ ; la part financée par les certificats d'économies d'énergie (≥ 1 Md€) est payée par les fournisseurs d'énergie, hors budget, donc sans effet sur le solde ; borne basse : dotation prévue au PLF 2027 seule (1,23 Md€)",note="Le chiffre du camp (2 Md€) coïncide avec la part publique annuelle : il se lit comme un montant annuel, pas comme un cumul (voir le point sur le plan de 197 Md€). La source « quotas carbone 600 M€ » est sectorielle (Effy) : à remplacer par le document budgétaire de l'Anah.")
SET('retailleau','production',-10,-16,-8,"Détail du camp : C3S 5,3 + forfait social 2,8 + CFE industrielle 1,9 = −10 Md€ (CVAE retirée : déjà supprimée par la loi ; l'exonération patronale des heures sup est comptée dans la baisse de 15 Md€ de cotisations patronales)")
ADD('retailleau',{'id': 'menages', 'theme': 'fiscalite', 'title': "Baisses d'impôts des ménages", 'proposal': "Rendre 21 Md€ aux ménages (heures sup mieux payées, facture d'électricité réduite, logement), sans détail publié.", 'claimed': '21 Md€ (plan du 12/10/2026, annuels ou cumulés non précisés)', 'claimed_md': None, 'estimates': [{'source': 'Capital (12/10/2026, copie shango.media)', 'year': 2026, 'value': '21 Md€ rendus aux ménages, 30 aux entreprises', 'low_md': None, 'high_md': None, 'url': 'https://www.shango.media/capital-bruno-retailleau-devoile-son-plan-de-197-milliards-deuros-deconomies-dici-2032-11939708'}], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Instruments non publiés.', 'claude': {'id': 'menages', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'nc': True, 'formula': 'Non chiffrable : instruments et calendrier non publiés (« annuels ou cumulés » non précisé)', 'note': 'Indicatif : de −4,9 (21 Md€ cumulés, 3,5/15) à −14,7 (21 Md€ par an, 70 % en 2030), moins ≈ 2 Md€ déjà compris dans la baisse des cotisations patronales (heures sup)', 'inputs': []}})
t=C['retailleau']['claude_total']; assert ", baisses d'impôts des ménages (21 Md€ cumulés selon le camp)" in t['missing'] and 'fraude 5, ' in t['missing']
t['missing']=t['missing'].replace(", baisses d'impôts des ménages (21 Md€ cumulés selon le camp)",'').replace('fraude 5, ','')
sr=C['retailleau']['sim']; sr['famille']+=" Congé de naissance prolongé jusqu'aux 6 mois de l'enfant, à 70 % du salaire."
# Attal : même montée en charge que les autres hausses des enseignants (70 % en 2030) ; textes du total (lettre du 15/10/2026)
SET('attal','profs',-1.9,-2.8,-1.1,"Seul chiffrage : 2,5 à 3 Md€ (candidat) ; hausse sur le quinquennat, 70 % en vigueur en 2030, comme les hausses des enseignants de Philippe, Lisnard et Glucksmann : ≈ −1,9 ; bornes : −2,8 (4 Md€ si les 500 € concernent une large part des enseignants) et −1,1",method='camp')
C['attal']['total']['claimed']="150 Md€ d'économies sur le quinquennat, dont un « frein d'urgence » de 20 Md€ dès l'élection, sans hausse d'impôts ; Sécurité sociale à l'équilibre en 3 ans ; déficit sous 3 % avant 2032, équilibre en 2037"
M('attal','annee_blanche')['claimed']="Inclus dans les 150 Md€ d'économies du quinquennat"
t=C['attal']['claude_total']; t['missing']+=", reste du plan de 150 Md€ non ventilé, dont le frein d'urgence de 20 Md€ (contenu non publié)"
# Le Pen : lignes du contre-budget couvertes par une fiche, recettes sans chiffrage indépendant listées ; simulateur (moins de 30 ans, donations)
m=M('le-pen','tva-produits-essentiels'); m['claimed']='3,5 Md€/an (contre-budget 2027 du groupe RN)'; m['claimed_md']=-3.5; m['claude']['note']=(m['claude'].get('note','')+' ; '+"Chiffre du camp (3,5) hors médiane, comme pour la TVA énergie ; l'Institut de l'Entreprise rappelle que l'essentiel d'une baisse de TVA peut être capté par les marges (Benzarti et Carloni, 2019)").strip(' ;')
M('le-pen','ue')['claude']['note']='Unanimité des 27 requise ; la ligne « droits de douane » (2,2 Md€ en 2027) relève de la même décision sur les ressources propres : 0, comme la contribution'
t=C['le-pen']['claude_total']; assert "impôt sur la fortune financière à la place de l'IFI, donations tous les 10 ans, " in t['missing']
t['missing']=t['missing'].replace("impôt sur la fortune financière à la place de l'IFI, donations tous les 10 ans, ",'')+", recettes et économies du contre-budget sans chiffrage indépendant (chiffres du camp pour 2027) : impôt sur les sociétés assis sur le chiffre d'affaires 3,75, Autorité de la concurrence 1,2, dividendes d'EDF sur les exportations 3,7, économies sur le TURPE 2, économies sur la Sécurité sociale ≈ 20, droits de douane rendus 2,2 ; dépenses de moins de 1 Md€ (AAH au-dessus du seuil de pauvreté, permis gratuit, prime d'activité étudiante, demi-part des veufs…)"
spl=C['le-pen']['sim']; spl['ir_exempt_under']=30; spl['ir_exempt_max']=round(4*SQ['smic_net'])
spl['jeunes']="Moins de 30 ans exonérés d'impôt sur le revenu jusqu'à 4 SMIC (contre-budget 2027 du groupe RN)."
spl['heritage']=[{'seuil':100000,'effet':"Donations des parents et des grands-parents exonérées jusqu'à 100 000 € par enfant tous les 10 ans (contre 15 ans, et 31 865 € pour les grands-parents, aujourd'hui) — version 2026."},{'seuil':100000,'effet':"Logement transmis exonéré de droits de succession jusqu'à 300 000 € (contre-budget 2027)."}]
spl.setdefault('tous',[]).append("Taxe sur les carburants ramenée à son niveau de 2017 : baisse du prix à la pompe non calculée ici (tarifs à vérifier).")
# Mélenchon : lignes de la note du 14/10/2026 ; recettes sans paramètre publié listées ; allocations et APL +10 % désormais comptées
m=M('melenchon','niches'); m['claimed']="+22 Md€ en 2027 (note LFI d'octobre 2026)"; m['claude']['note']='Paramètre publié pour une partie : fin des exonérations de cotisations au-dessus de 2 SMIC (note LFI du 14/10/2026) ; aucun chiffrage indépendant trouvé : reste non chiffrable. Indicatif : les trois niches fiscales visées pèsent ≈ 20 Md€'
t=C['melenchon']['claude_total']
for x in ('planification écologique, ','taxe sur les transactions financières, ','APL +10 %, ',", abrogation des réformes de l'assurance chômage"): assert x in t['missing'], x; t['missing']=t['missing'].replace(x,'')
t['missing']=t['missing'].replace('10 000 enseignants et 10 000 soignants','10 000 enseignants (0,5 Md€)')+", recettes annoncées sans paramètre publié (chiffres du camp) : CVAE des grandes entreprises 3, taxe sur les multinationales 5, taxe Gafam 3,9, superprofits 5, rachats d'actions 2,5, crypto-actifs 1"
sm=C['melenchon']['sim']; sm['alloc_familiales']['note']="Allocations familiales +10 % (note LFI d'octobre 2026)"; sm['apl_note']="APL +10 % (note LFI d'octobre 2026)"
sm['minima_sociaux']=sm['minima_sociaux'].replace(' (non comptés dans notre total)',''); sm['famille']=sm['famille'].replace('hors de notre total','comptée dans notre total')
assert 'non comptés' not in sm['minima_sociaux'] and 'comptée dans' in sm['famille']
# Zemmour : plan de 140 Md€ repris le 17/09/2026 ; postes au même calcul que les autres candidats
SET('zemmour','fonctionnaires',17.2,9.7,17.2,"Règle commune : 61,6 k€ par poste, moitié rendue aux agents, 70 % du plan en 2030 : 800 000 × 70 % × 30,8 k€ = +17,2 Md€ (même calcul que Philippe, Retailleau, Attal, Le Pen) ; le camp compte toutes les sorties (2,3 M en 5 ans), donc l'objectif n'est pas limité par les départs à la retraite. Borne basse : départs à la retraite seuls, hors secteurs épargnés : 144 000 × 3,5 ans × (5,9 − 2,2)/5,9 × 30,8 k€ ≈ +9,7 Md€",proposal='Ne pas remplacer 800 000 départs « administratifs » en cinq ans, hors enseignants, soignants, policiers et militaires.',claimed='40 Md€/an (plan de 140 Md€ d’économies, budget2027.fr)')
M('zemmour','fonctionnaires')['claude']['note']="Reprise par le candidat le 17/09/2026 (BFMTV) ; plan publié sur budget2027.fr. La faisabilité (départs disponibles hors secteurs épargnés) relève du verdict, comme pour les autres candidats"
m=M('zemmour','aides'); m['proposal']='Supprimer les prestations non contributives (RSA, APL, allocations familiales, minimum vieillesse) pour les étrangers ; « aux citoyens français » dans le plan de 140 Md€ repris en septembre 2026.'; m['claude']['note']="Reconfirmée le 17/09/2026. Le plan dit « aux citoyens français » (ressortissants de l'UE compris), plus large que la version de 2022 chiffrée par l'Institut Montaigne (étrangers extra-européens) : exclure les ressortissants de l'UE exige de changer le droit de l'UE (le verdict « Exige une révision » le dit déjà)."
t=C['zemmour']['claude_total']; assert 'reste du plan de 130 Md€' in t['missing']
t['missing']=t['missing'].replace('reste du plan de 130 Md€',"reste du plan de 140 Md€ (budget2027.fr : lignes d'économies sans chiffrage indépendant)")
C['zemmour']['total']['claimed']="140 Md€ d'économies par an (plan publié sur budget2027.fr, repris par le candidat le 17/09/2026)"
C['zemmour']['sim'].setdefault('tous',[]).append("Taxe sur les carburants baissée d'un tiers : baisse du prix à la pompe non calculée ici (tarifs à vérifier).")
# Lisnard : tribune du 16/04/2026 comptée mesure par mesure ; aides après 5 ans de séjour : étude de la même condition (Montaigne 2022)
m=M('lisnard','aides5'); m['claude'].pop('nc',None)
SET('lisnard','aides5',2.1,1.6,2.7,"Si la mesure passe : même condition (5 ans de séjour régulier) que la mesure chiffrée par l'Institut Montaigne en 2022 : aides au logement 0,76 + allocations familiales 0,89 + accueil du jeune enfant 0,48 ≈ 2,1 Md€ (1,6 à 2,7) ; RSA, prime d'activité et minimum vieillesse déjà soumis à 5 ans de séjour",method='médiane',proposal='Titres de séjour divisés par 8 ; prestations non contributives réservées aux étrangers résidant régulièrement en France depuis au moins cinq ans.',claimed='8 Md€/an (discours de La Gagne, 29/08/2026)',note="Facteur 4 d'écart avec le chiffre du camp. Comptée « si la révision passe » ; verdict « Exige une révision » inchangé (décision du Conseil constitutionnel sur le RIP de 2024).")
M('lisnard','is20')['claude']['note']="Taux local au choix des collectivités, non compté : appliqué partout à 5 %, il ramènerait le taux total à 25 % et le coût pour l'ensemble des administrations à ≈ 0 ; chaque point appliqué partout ≈ +1,8 Md€."
sl=C['lisnard']['sim']; sl['ir_reforme']={'ni':1.0,'noCap':True,'note':"Quotient familial sans plafond et CSG-CRDS déductibles de l'impôt sur le revenu (tribune du 16/04/2026)"}
sl['heritage']=[{'seuil':100000,'effet':"Plus de droits de succession en ligne directe (tribune du 16/04/2026)."}]

# --- review 12 : sources consolidées (28/10/2026) : sources des mesures modifiées le 27/10, montant annoncé des mesures ajoutées,
# recoupements (Institut de l'Entreprise pour le contre-budget RN, iFRAP pour le plan Retailleau), copies d'agrégateur signalées
for x in json.load(open('data/sources_complements.json')):
    m=M(x['candidat'],x['mesure'])
    if 'claimed' in x: m['claimed']=x['claimed']; m['claimed_md']=x['claimed_md']
    have={i['url'] for i in m['claude'].get('inputs',[])}
    m['claude']['inputs']=m['claude'].get('inputs',[])+[i for i in x.get('inputs',[]) if i['url'] not in have]
# Le Pen, moins de 30 ans : l'Institut Montaigne a publié deux chiffrages (2022 : 3,7, « sujet à caution » ; 2024 : 0,7, en partie sur la base de 2022) → médiane
MT24="https://institutmontaigne.org/ressources/documents/synthese-legislatives-2024-micro-chiffrages-institut-montaigne-rn.pdf"
SET('le-pen','ir-moins-30-ans',-2.2,-3.7,-0.7,"Médiane des deux chiffrages de l'Institut Montaigne : 3,7 Md€ (2022, sans plafond, « sujet à caution ») et 0,7 Md€ (2024, « en partie » sur la base de 2022) ≈ −2,2 ; le plafond de 4 SMIC de la version 2026 réduit peu le coût ; chiffre du camp (2,0) hors médiane",method='médiane')
m=M('le-pen','ir-moins-30-ans'); m['claude']['inputs'].append({"label":"Exonérer les moins de 30 ans d'impôt sur le revenu","value":"0,7 Md€/an","source":"Institut Montaigne, synthèse des micro-chiffrages RN (législatives 2024)","url":MT24})
m['estimates'].append({"source":"Institut Montaigne (2024)","year":2024,"value":"Exonérer les moins de 30 ans : 0,7 Md€/an","low_md":-0.7,"high_md":-0.7,"url":MT24})

# --- review 13 : Zemmour et Sarah Knafo (28/10/2026) ; registre S074. S. Knafo, secrétaire générale de Reconquête, n'a pas de rôle de
# campagne officiel connu : ses propositions restent « à confirmer » tant que le candidat ne les reprend pas (règle : mesure par mesure) ;
# les fiches « à confirmer » montrent la version la plus récente publiée dans le camp, signalée comme telle
SET('zemmour','csg',-101.6,-110.4,-80.6,"CSG sur les revenus d'activité 2025, tous affectataires : 110,4 Md€ (DSS, PLFSS 2025, annexe 3) ; les 6,8 points déductibles (110,4 × 6,8/9,2 = 81,6 Md€) redeviennent imposables : impôt sur le revenu récupéré au même ratio que la CSG déductible de Lisnard (iFRAP 2023 : 2,0 Md€ pour 18,64 Md€, soit 10,7 %) ≈ 8,8 Md€ → −101,6 Md€ ; borne basse −110,4 (sans retour d'impôt sur le revenu) ; borne haute −80,6 (périmètre du camp, 87,5 Md€ hors parts de la Cades et de l'Unédic, même retour d'impôt)",proposal="Supprimer la CSG sur les revenus d'activité (9,2 %), salariés, fonctionnaires et indépendants ; proposé en 2026 par Sarah Knafo (livre « Le Casse du siècle », entretiens), pas repris par le candidat. En 2022, le candidat proposait 9,2 % → 2,5 % jusqu'à 2 000 € net.",claimed="87,5 Md€ de recettes sociales (livre, selon Le Diplomate) ; financée par 130 à 140 Md€ d'économies selon l'autrice",title='Fin de la CSG sur les salaires',method='ascendant')
m=M('zemmour','csg'); m['claude']['inputs']=m['claude'].get('inputs',[])+[{'label': "Proposition de l'autrice", 'value': "« la suppression de la CSG sur les revenus d'activité » (CNews, 30/08/2026) ; « ces 130 milliards que j'avance pour financer la mesure majeure » (TF1, 07/09/2026)", 'source': 'Capital', 'url': 'https://www.capital.fr/economie-politique/130-milliards-d-economies-sarah-knafo-propose-une-reforme-choc-de-la-csg-1529910'}]; assert m.get('a_confirmer')
SET('zemmour','production',-13,-17,-5.1,'Même calcul que Le Pen : CFE + CVAE + C3S ≈ 17 Md€ − CVAE déjà supprimée en 2030 (≈ 4) ≈ −13 Md€ ; borne haute : C3S seule (5,1)',proposal='Supprimer CFE, CVAE et C3S ; proposé en 2026 par Sarah Knafo (livre), pas repris par le candidat ; en 2022, baisse de 30 Md€.',title='Fin des impôts de production',method='médiane',note="Hors total. Version 2022 gardée en note ; à aligner : la formule 2022 déduit 6 Md€ d'impôt sur les sociétés récupéré, alors que Le Pen, Lisnard et Retailleau sont comptés sans ce retour : avec la même règle, la version 2022 vaudrait −26,4 (30,4 − 4).")
assert M('zemmour','production').get('a_confirmer')
m=M('zemmour','succession'); m['proposal']='Abolir les droits de succession ; proposé en 2026 par Sarah Knafo (livre, entretiens), pas repris par le candidat ; en 2022, abattements de 200 000 € et exonération des entreprises familiales.'; m['claude']['note']="Hors total : non reprise par le candidat. Base à revoir pour Zemmour et Lisnard ensemble : la Cour des comptes donne 16,6 Md€ en 2023, l'exposé de l'amendement (DGFiP) 15 Md€ en 2024 ; avec 16,6, Zemmour −16,6 et Lisnard −10,8 (au lieu de −9,8). Rouvrir si l'article du JDD du 15/09 est lu et cite le candidat."
m=M('zemmour','famille'); m['proposal']="Doubler le plafond du quotient familial et rendre les allocations familiales universelles (programme 2022, non repris en 2026)."
ADD('zemmour',{'id': 'rsa3', 'theme': 'social', 'title': 'RSA limité à 3 ans', 'proposal': 'Limiter le RSA à trois ans pour les bénéficiaires en capacité de travailler (plan de 140 Md€, repris le 17/09/2026).', 'claimed': '4,8 Md€/an (budget2027.fr)', 'claimed_md': 4.8, 'estimates': [{'source': 'BFMTV (17/09/2026)', 'year': 2026, 'value': 'Le candidat prône « le plafonnement à trois ans du RSA »', 'low_md': None, 'high_md': None, 'url': 'https://www.bfmtv.com/politique/elections/presidentielle/presidentielle-immigration-voile-marine-le-pen-ce-qu-il-faut-retenir-de-l-interview-d-eric-zemmour-sur-bfmtv_AV-202609170966.html'}, {'source': 'budget2027.fr (plan de S. Knafo, repris le 17/09)', 'year': 2026, 'value': "Limitation à trois ans de l'allocation RSA : 4,8 Md€", 'low_md': 4.8, 'high_md': 4.8, 'url': 'https://www.budget2027.fr/'}], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Part des allocataires concernés non publiée ; droit aux minima garanti par le préambule de 1946 (accompagnement à prévoir).', 'claude': {'id': 'rsa3', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'nc': True, 'formula': "Non chiffrable en l'état : part des allocataires « en capacité de travailler » non publiée, part au-delà de 3 ans à relever à la DREES (site inaccessible le 28/10). Indicatif, même base que Retailleau (RSA 12 Md€) : 12 × ≈ 40 % (camp, d'après la DREES) × 87 % (hors étrangers) ≈ +4,2 Md€ ; borne haute : chiffre du camp 4,8", 'note': "Fourchette indicative 0 à +4,8. À compter (≈ +4,2) dès que la part au-delà de 3 ans est relevée à la DREES, la condition « en capacité de travailler » étant lue comme l'obligation actuelle d'inscription à France Travail. Verdict proposé : sous conditions (loi ; droit à des « moyens convenables d'existence », alinéa 11 du Préambule de 1946, pour qui ne peut pas travailler). Retirer « RSA limité à 3 ans » de « reste du plan » et corriger le simulateur : « RSA limité à 3 ans pour les personnes aptes au travail (repris le 17/09/2026) ».", 'inputs': [{'label': 'Dépense de RSA 2024', 'value': '12,0 Md€', 'source': 'DREES (même base que la fiche Retailleau « Aides plafonnées »)', 'url': 'https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/CPS2025%20-%20Fiche%2011%20-%20Le%20risque%20pauvret%C3%A9%20et%20exclusion%20sociale.pdf'}, {'label': 'Ancienneté au RSA (cité par le camp)', 'value': '≈ 50 % < 2 ans, 25 % de 2 à 5 ans, 17 % ≥ 10 ans', 'source': "sarahknafo.fr, preuve n° 105 (d'après la DREES ; à vérifier à la source)", 'url': 'https://sarahknafo.fr/preuves'}]}})
M('zemmour','fonctionnaires')['estimates'].append({'source': 'Fipeco (F. Ecalle), cité par franceinfo', 'year': 2026, 'value': "Une réduction effective de 800 000 emplois rapporterait de l'ordre de 30 à 40 Md€ par an (effet complet)", 'low_md': 30, 'high_md': 40, 'url': 'https://www.franceinfo.fr/vrai-ou-fake/vrai-ou-faux-sarah-knafo-a-t-elle-raison-de-denoncer-dans-son-livre-un-casse-du-siecle-orchestre-par-l-etat-au-detriment-des-contribuables_8175293.html'})
m=M('zemmour','fonctionnaires'); m['claude']['note']=(m['claude'].get('note') or '')+" Fipeco (30 à 40 Md€) chiffre l'effet complet d'une réduction effective, sans part rendue aux agents ni montée en charge ; la règle commune (moitié rendue, 70 % du plan en 2030) vaut pour tous les plans de postes."
t=C['zemmour']['claude_total']; t['missing']=t['missing'].replace("reste du plan de 140 Md€ (budget2027.fr : lignes d'économies sans chiffrage indépendant)","renforcement des armées (sans montant), réforme des allocations chômage (non détaillée), reste du plan de 140 Md€ (budget2027.fr, économies sans chiffrage indépendant : intelligence artificielle 5, politique de la ville 8, France Travail 4, étudiants étrangers 4, audiovisuel 4, Ademe 3,4, fraude 2 à 3, associations 1 à 2, ARS et autres agences 2)")
assert 'politique de la ville 8' in t['missing']
C['zemmour']['total']['claimed']="140 Md€ d'économies par an (plan de Sarah Knafo publié sur budget2027.fr, repris par le candidat le 17/09/2026) ; selon son autrice, ce plan doit financer la suppression de la CSG sur les salaires (≈ 100 Md€), que le candidat n'a pas reprise à ce jour"
sz=C['zemmour']['sim']; sz['minima_sociaux']=sz['minima_sociaux'].replace("RSA limité à 3 ans pour les personnes aptes au travail (programme 2022, non reconfirmé) ;","RSA limité à 3 ans pour les personnes aptes au travail (repris le 17/09/2026, non chiffrable à ce jour) ;")
assert 'repris le 17/09/2026' in sz['minima_sociaux']

# --- review 14 : mesures comptées au seul chiffre du camp (28/10/2026) ; registre S075. Règle commune : médiane des chiffrages
# indépendants ; à défaut, quand le paramètre est publié et qu'une donnée publique donne le coût unitaire, calcul ascendant (le chiffre du
# camp sert de borne, comme pour l'accise de Zemmour) ; sinon chiffre du camp ±50 %. Situation de départ en 2030 : droit en vigueur, décrets compris
SET('melenchon','chomage',-6.5,-8.0,-3.0,"Économies des réformes abrogées, estimations Unédic en régime de croisière : 2019-2021, conditions d'accès 0,8 + calcul de l'allocation 1,0 + dégressivité 0,5 = 2,3 ; 2023 (durée −25 %), moindres allocations 4,2 (les 0,3 de cotisations aux retraites complémentaires sont un transfert entre administrations, sans effet sur le solde) ; total ≈ −6,5. Borne basse −8,0 : avec la convention 2024 (−1,5 en régime de croisière, Unédic), si elle est comprise dans l'abrogation ; borne haute : chiffre du camp (−3), hors calcul",method='ascendant',proposal="Abroger les réformes de l'assurance chômage depuis 2017 (conditions d'accès, calcul de l'allocation, dégressivité, durée).",note='Estimations Unédic en euros de 2021 et 2023, non revalorisées (sous-estimation légère en 2030). La démission-reconversion (+0,3) et le financement de France Travail (transfert) ne sont pas comptés. Même source (Unédic) que la fiche chômage de Philippe. Le chiffrage Montaigne 2024 portait sur la seule réforme alors prévue.',inputs=[{'label': 'Réforme 2019-2021 (axes 1 à 3)', 'value': '−0,8 −1,0 −0,5 = −2,3 Md€/an', 'source': 'Unédic (mars 2025)', 'url': 'https://unedic.org/storage/uploads/2025/04/03/Synthese-Principaux-enseignements-de-l-evaluation_uid_67ee965e4dfb9.pdf'}, {'label': 'Réforme 2023 (contracyclicité)', 'value': "−4,2 Md€ d'allocations + −0,3 Md€ de retraite complémentaire en 2027", 'source': 'Unédic (février 2023)', 'url': 'https://www.unedic.org/storage/uploads/2023/07/19/Effets-de-ladaptation-des-rgles-dassurance-chmage--la-conjoncture---synthse_uid_64b7e3c56ad39.pdf'}, {'label': 'Convention du 15/11/2024', 'value': '−1,5 Md€ en régime de croisière', 'source': "Unédic, étude d'impact (février 2025)", 'url': 'https://www.unedic.org/publications/etude-d-impact-de-la-convention-d-assurance-chomage-du-15-novembre-2024'}, {'label': 'Chômage prévu 2026-2028', 'value': '8,3 % puis 8,0 %, sous le seuil de la contracyclicité', 'source': 'Unédic, prévisions de juin 2026', 'url': 'https://s3.eusc-de-east-1.amazonaws.eu/unedic-eks-prod-cms/2026/06/17/situation-financiere-assurance-chomage-a-horizon-2028-juin-2026_uid_6a32884bd3186.pdf'}, {'label': 'Note budgétaire LFI (2027)', 'value': "3 Md€ « dès l'année prochaine »", 'source': 'La France insoumise (14/10/2026)', 'url': 'https://melenchon2027.fr/wp-content/uploads/2026/10/Comment-nous-allons-remettre-de-l-ordre-dans-les-comptes-publics.pdf'}])
SET('melenchon','universites',-3.1,-3.5,-2.5,"250 000 places × 12 250 € (dépense moyenne par étudiant à l'université, IUT compris, 2023) ≈ 3,1 Md€ ; borne haute : coût de 2019 (10 100 €, SIES) ≈ 2,5 ; borne basse : chiffre du camp (3,5), hors calcul",method='ascendant',proposal="Créer 250 000 places à l'université.",note="Coût moyen et non marginal ; dépense de toutes origines (l'essentiel est public). Le chiffre du camp (3,5) correspond à 14 000 € par place.",inputs=[{'label': 'Note budgétaire LFI (2027)', 'value': '250 000 places pour 3,5 Md€', 'source': 'La France insoumise (14/10/2026)', 'url': 'https://melenchon2027.fr/wp-content/uploads/2026/10/Comment-nous-allons-remettre-de-l-ordre-dans-les-comptes-publics.pdf'}, {'label': "Dépense moyenne par étudiant à l'université (2023, provisoire)", 'value': '12 250 €', 'source': "Ministère de l'Éducation nationale via l'Observatoire des inégalités", 'url': 'https://www.inegalites.fr/Ecole-combien-coutent-les-eleves-et-les-etudiants'}, {'label': "Coût moyen d'un étudiant à l'université (2019)", 'value': '10 100 €', 'source': "SIES, Note d'information 21.05 (DIE dans l'enseignement supérieur)", 'url': 'https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/NI202185-_DIE-ESup.num_1407847.pdf'}])
SET('le-pen','ticpe',-2.2,-3.9,-2.0,'Écart de tarif 2026 − 2017 (€/hl) : gazole 6,33, essences 3,22, fioul domestique 4,50 ; × volumes 2025 : gazole 32 Mm³ moins 8,4 Mm³ déjà remboursés aux poids lourds et aux autocars (1 178 M€ / 15,56 €/hl et 183 M€ / 21,56 €/hl : leur tarif réduit ne change pas) = 23,6 Mm³ → 1,49 ; essences 15,6 Mm³ → 0,50 ; fioul 4 Mm³ → 0,18 ; accise ≈ 2,18 Md€ ; + TVA sur cette part, à mi-chemin entre 0 (entreprises) et le taux du programme (5,5 %) : 0,06 → ≈ −2,2. Borne haute −2,0 : volumes 2030 si les tendances 2025 continuent (gazole −3,4 %, essence +5,7 %, fioul −3,2 % par an) ; borne basse : chiffre du camp (−3,9), hors calcul',method='ascendant',proposal='Ramener la taxe sur les carburants et le fioul (TICPE) à ses tarifs de 2017.',note="Le RN inscrit 3,9 Md€ en 2027 seulement ; l'Institut de l'Entreprise prolonge ce chiffre sans le réévaluer. Le gazole non routier (36,79 €/hl hors agriculture en 2026, 15,09 en 2017) n'est pas compté : sa hausse vient de la suppression progressive de son tarif réduit, une autre mesure, et ses volumes non agricoles ne sont pas publiés. En Île-de-France l'écart est plus faible (4,44 et 2,20 €/hl) : léger biais à la hausse. Simulateur (S071) : baisse par litre de 6,33 c€ HT sur le gazole, 3,22 c€ HT sur l'essence, 4,50 c€ HT sur le fioul, TVA en plus.",inputs=[{'label': 'Tarifs 2026 (gazole / SP95-E5 et SP98 / E10 / fioul domestique)', 'value': '60,75 / 69,02 / 67,02 / 16,39 €/hl', 'source': 'Douanes, circulaire du 27/02/2026 (identique au 1/10/2026)', 'url': 'https://www.douane.gouv.fr/sites/default/files/ba_files/da/2026-02/BOD%20DetT%20mars%202026.pdf'}, {'label': 'Tarifs 2017 (gazole / SP95-E5 et SP98 / E10 / fioul domestique)', 'value': '54,42 / 65,80 / 63,80 / 11,89 €/hl', 'source': 'Douanes, circulaire du 22/08/2017', 'url': 'https://www.douane.gouv.fr/sites/default/files/dana/files/F2_17-033.pdf'}, {'label': 'Livraisons 2025', 'value': 'gazole 32 Mm³ (−3,4 %), super sans plomb 15,6 Mm³ (+5,7 %)', 'source': 'CPDP via AFP / Connaissance des énergies', 'url': 'https://www.connaissancedesenergies.org/afp/la-consommation-francaise-de-carburants-en-baisse-en-2025-le-diesel-en-recul-mais-toujours-dominant-260115'}, {'label': 'Combustibles liquides 2025', 'value': '4 Mm³ ; fioul domestique −3,2 % en 2025', 'source': 'Ufip Énergies et Mobilités ; Connaissance des énergies', 'url': 'https://www.energiesetmobilites.fr/uploads/pdf/PRES_2026_Appro_de_la_France_en_%C3%A9nergies_liquides_DEF.pdf'}, {'label': 'Remboursements de gazole 2024 (poids lourds ≥ 7,5 t / transport public de voyageurs)', 'value': '1 178 M€ / 183 M€', 'source': 'Voies et moyens tome II, PLF 2026 (800221, 800222)', 'url': 'https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087933/file/Voies_et_moyens_Tome_2_2026.pdf'}, {'label': 'Remboursement poids lourds 2026', 'value': '15,56 €/hl (accise nationale − 45,19)', 'source': 'CNR, actualité accise, janvier 2026', 'url': 'https://cnr.fr/download/file/publications/CNR%20-%20TRM%20-%20Actualite%CC%81%20accise%20-%20Janvier%202026.pdf'}, {'label': 'Ligne du contre-budget (2027)', 'value': '3,9 Md€', 'source': 'Groupe RN, contre-budget 2027 (annexe)', 'url': 'https://nicolasdragon.com/wp-content/uploads/2026/10/grn-contre-budget-2027-dossier.pdf'}])
SET('le-pen','dentaire',-2.5,-2.6,-1.4,"Coût d'une tranche de 10 points de prise en charge : 0,50 Md€ (baisse 70 → 60 %, 2023) et 0,51 Md€ (baisse 60 → 50 % au 1/1/2027) ; droit en vigueur en 2030 : 50 % ; passage à 100 % = 5 tranches ≈ 2,5 Md€ (2,6 avec 0,51 par tranche) ; borne haute : chiffre du camp (−1,4), hors calcul (si le décret de 2026 n'était pas appliqué : 4 tranches ≈ 2,0)",method='ascendant',proposal='Rembourser les soins dentaires à 100 % de la base de la Sécurité sociale.',note="Transfert des complémentaires santé vers l'Assurance maladie (effet sur le solde public : la part reprise par l'Assurance maladie). Patients en ALD, C2S et panier « 100 % santé » déjà hors de ces transferts. Le taux exact de 2027 (50 à 60 % à la charge de l'assuré) est fixé par l'Uncam : le chiffrage retient 50 %, comme les sources.",inputs=[{'label': 'Baisse 60 → 50 % au 1/1/2027 (décret n° 2026-809)', 'value': 'transfert de 510 M€ (estimation citée par la question écrite, attribuée par la presse à la Mutualité française ; pas de chiffre du Gouvernement trouvé)', 'source': 'Assemblée nationale, QE n° 18235', 'url': 'https://questions.assemblee-nationale.fr/q17/17-18235QE.htm'}, {'label': 'Baisse 70 → 60 % au 1/10/2023', 'value': '500 M€ en année pleine (ministère)', 'source': 'Previssima', 'url': 'https://www.previssima.fr/actualite/quid-du-transfert-de-charges-de-500-m-vers-les-complementaires-sante.html'}, {'label': 'Ligne du contre-budget (2027)', 'value': '1,4 Md€', 'source': 'Groupe RN, contre-budget 2027 (annexe)', 'url': 'https://nicolasdragon.com/wp-content/uploads/2026/10/grn-contre-budget-2027-dossier.pdf'}])
m=M('melenchon','universites'); m['claude']['inputs'].append({"label":"Coût d'une année d'étude à l'université","value":"12 500 €","source":"Institut Montaigne (2024), d'après le MESR","url":"https://www.institutmontaigne.org/ressources/documents/synthese-legislatives-2024-micro-chiffrages-institut-montaigne-rn.pdf"})
SET('le-pen','pfu',-1.5,-2.25,-0.75,'Rendement attendu de la hausse de 1,4 point dans sa version adoptée (assurance-vie, PEL, revenus fonciers exclus) : ≈ 1,5 Md€ (seul chiffrage indépendant, égal à celui du camp) ; fourchette ±50 % faute de second chiffrage',method='médiane',note='Le chiffre de 2,8 Md€ (Légifiscal, 10/11/2025) portait sur la version avant exclusions : retiré. Le rendement réel de 2026 sera connu avec les comptes de la Sécurité sociale. Même famille de mesure que la fin de la flat tax de Mélenchon (+3,4, Montaigne), en sens inverse.',inputs=[{'label': 'Rendement attendu (version adoptée)', 'value': '≈ 1,5 Md€', 'source': 'Légifiscal (6/12/2025)', 'url': 'https://www.legifiscal.fr/actualites-fiscales/4355-plfss-2026-hausse-csg-immobilier-assurance-vie.html'}, {'label': 'Même chiffre (« rendement attendu de 1,5 Md€ » ; 2,7 Md€ pour la version de première lecture)', 'value': '1,5 Md€', 'source': 'Fédésap, communiqué du 8/12/2025', 'url': 'https://www.lemediasocial.fr/hulkStatic/EL/ELI/2025/12/f03a2e8e3-8598-4f46-9b6a-2ab2ca98dbfe/sharp_/ANX/cp-fedesap-contribution.pdf'}, {'label': 'Texte adopté', 'value': "CSG 9,2 → 10,6 % sur l'épargne financière ; 9,2 % maintenu pour assurance-vie, PEL/CEL, PEP, revenus fonciers, plus-values immobilières", 'source': 'Assemblée nationale, amendement n° 1104', 'url': 'https://www.assemblee-nationale.fr/dyn/17/amendements/2141/AN/1104.pdf'}, {'label': 'Ligne du contre-budget (2027)', 'value': '1,5 Md€', 'source': 'Groupe RN, contre-budget 2027 (annexe)', 'url': 'https://nicolasdragon.com/wp-content/uploads/2026/10/grn-contre-budget-2027-dossier.pdf'}])
M('le-pen','pfu')['estimates'].append({"source":"Légifiscal (6/12/2025)","year":2025,"value":"Rendement attendu de la hausse de 1,4 point dans sa version adoptée : ≈ 1,5 Md€","low_md":-1.5,"high_md":-1.5,"url":"https://www.legifiscal.fr/actualites-fiscales/4355-plfss-2026-hausse-csg-immobilier-assurance-vie.html"})
SET('attal','profs',-1.9,-2.8,-1.5,"Chiffre de l'entourage : 2,5 à 3 Md€ ; 70 % en 2030 (règle commune) ≈ −1,9 ; borne haute : part explicite seule, +200 € net = +6,5 % de 3 090 € → 2,1 Md€ au barème commun (3,3 par +10 %), 70 % = −1,5 ; borne basse inchangée (−2,8)",claimed="2,5 à 3 Md€ (G. Attal, entretien au Monde, cité par Capital le 30/08/2026)",note="Répartition de la hausse jusqu'à 500 € non publiée. Même règle que les autres hausses des enseignants : borne haute = part explicite au barème commun, 70 % en 2030.",inputs=[{'label': '+10 % pour tous les enseignants', 'value': '≈ 3,3 Md€/an', 'source': 'Institut Montaigne (valeur commune)', 'url': 'https://www.institutmontaigne.org/presidentielle-2022/legislatives-2022/ensemble/revaloriser-les-salaires-des-enseignants-de-10'}, {'label': 'Salaire net moyen 2024', 'value': '3 090 €/mois', 'source': 'DEPP, NI 2026-36', 'url': 'https://www.education.gouv.fr/sites/default/files/document/depp-ni-2026-36pdf-519727.pdf'}]+[{"label":"Coût annoncé","value":"« La mesure que je défends, elle coûte entre 2,5 et 3 milliards d'euros » (entretien au Monde)","source":"Capital, 30/08/2026 (copie Yahoo Finance)","url":"https://fr.finance.yahoo.com/actualites/salaires-enseignants-rapha%C3%ABl-glucksmann-assure-184327007.html"}])
m=M('attal','profs'); m['claimed_md']=-2.75; m['estimates']=[{"source":"G. Attal, entretien au Monde (cité par Capital, 30/08/2026)","year":2026,"value":"Coût annoncé : 2,5 à 3 Md€","low_md":-3,"high_md":-2.5,"url":"https://fr.finance.yahoo.com/actualites/salaires-enseignants-rapha%C3%ABl-glucksmann-assure-184327007.html"}]
SET('philippe','jeunes_parents',-3,-4.5,-2,"Seul chiffrage disponible : 3 Md€/an (camp) ; fourchette ±50 % ; plafond théorique ≈ 6 Md€ (≈ 2 millions d'enfants de moins de 3 ans × 3 000 €)",proposal="Pendant les 3 premières années de l'enfant : pas d'impôt sur le revenu pour les foyers qui en paient moins de 3 000 €, réduction de 3 000 € par an pour les autres.",obstacle="Par la loi de finances ; coût non vérifié indépendamment (impôt payé par les foyers ayant un enfant de moins de 3 ans non publié).",note="Aucun chiffrage indépendant publié.",inputs=[{'label': 'Coût annoncé et mécanisme', 'value': "3 Md€/an ; exonération sous 3 000 € d'impôt, réduction de 3 000 € au-delà", 'source': 'Édouard Philippe (8/10/2026)', 'url': 'https://www.edouardphilippe.fr/actualites/trois-principales-annonces-dedouard-philippe-a-lheure-de-verite'}])
m=M('retailleau','conge_naissance'); m['claude']['note']=((m['claude'].get('note') or '')+' '+'Contrôle ascendant : 0,45 à 0,9 Md€ selon le taux de recours (non publié) ; le chiffre du camp (0,7) est dans cette fourchette.').strip()
m=M('melenchon','hopitaux'); m['claude']['note']=((m['claude'].get('note') or '')+' '+"Dont ≈ 0,6 Md€ pour 10 000 soignants au coût commun d'un poste public (61,6 k€).").strip()
m=M('le-pen','suramortissement'); m['claude']['note']=((m['claude'].get('note') or '')+' '+'Repères : 4 M€/an pour le suramortissement numérique et robotique des PME de 2019 (DGE, 2026) ; 2,5 Md€ sur 5 ans pour le suramortissement général de 2015-2017. Le chiffre du RN suppose un dispositif bien plus large ; taux et champ non publiés.').strip()
m=M('le-pen','proches-aidants'); m['claude']['note']=((m['claude'].get('note') or '')+' '+"Paramètres de l'amendement RN n° 958 (PLFSS 2026) : 100/80/50 % du salaire et 300 €/mois pour l'aidant qui vit avec le proche ; l'allocation actuelle concerne 1 645 personnes par mois (2024) : l'essentiel des 2 Md€ tient à l'indemnité de 300 €, dont le public n'est pas défini.").strip()
M('le-pen','proches-aidants')['claude']['inputs'].append({"label":"Paramètres (amendement du groupe RN au PLFSS 2026)","value":"congé indemnisé à 100 % jusqu'au SMIC, 80 % jusqu'au salaire médian, 50 % au-delà ; 300 €/mois pour l'aidant qui vit avec le proche","source":"Assemblée nationale, amendement n° 958","url":"https://www.assemblee-nationale.fr/dyn/17/amendements/1907/AN/958.pdf"})
M('le-pen','suramortissement')['claude']['inputs'].append({"label":"Suramortissement numérique et robotique des PME (2019)","value":"≈ 4 M€ de dépense fiscale par an","source":"DGE, Thema n° 40 (avril 2026)","url":"https://www.entreprises.gouv.fr/files/files/Publications/2026/themas/thema-40-suramortissement-document-travail.pdf"})


# --- review 15 : valeurs communes remises à 2025-2026 et annonces du 20 au 28/10/2026 ; registre S078 (valeurs communes), S079 (annonces)
# valeurs communes : AME → aide d'urgence +0,9 (méthode Montaigne 2024 sur la dépense réelle 2025) ; enseignants 3,9 Md€ par +10 %
# (Montaigne 2022 remis aux salaires 2024) ; « 65 ans » : aucun effet en 2030 au rythme actuel (Cour des comptes 2025), seule compte la fin
# de la suspension (+1,8, comme Zemmour) ; aides réservées : part des étrangers 2023 (Insee)
AMEF="Méthode Montaigne 2024 sur les dépenses réelles 2025 : AME de droit commun 1 351 M€ − 50 % × part hospitalière 60,8 % (2024) × 1 351 = 1 351 × 0,696 ≈ +0,94 → +0,9 Md€ (avec la part hospitalière de Montaigne, 70 % : +0,88) ; borne basse : valeur 2024 (0,7) ; borne haute : toute l'AME de droit commun 2025 (1,35), soins urgents maintenus"
AMEIN=[{'label': 'AME de droit commun 2025, dépense réelle', 'value': "1 351 M€ (dont dépassement payé par la Sécurité sociale) ; coût total de l'AME 1 470 M€", 'source': 'Sénat, rapport n° 736 (2025-2026)', 'url': 'https://www.senat.fr/rap/l25-736-228/l25-736-2281.pdf'}, {'label': 'Part des prestations hospitalières (2024)', 'value': '60,8 %', 'source': 'Sénat, rapport général n° 139 (2025-2026), annexe Santé', 'url': 'https://www.senat.fr/rap/l25-139-327/l25-139-3271.pdf'}, {'label': 'Méthode (report de 50 % des soins hospitaliers vers les soins urgents)', 'value': '1,1 Md€ − 0,4 ≈ 0,7 Md€ (base 2024)', 'source': 'Institut Montaigne (2024)', 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/suppression-de-laide-medicale-detat-ame-et-remplacement-par-laide-durgence-vitale/'}, {'label': 'Crédits AME 2026', 'value': '1,216 Md€ (comme en 2025)', 'source': 'Sénat, rapport général n° 139 (2025-2026)', 'url': 'https://www.senat.fr/rap/l25-139-327/l25-139-3271.pdf'}]
for cid in ('le-pen','retailleau','lisnard','zemmour'):
    SET(cid,'ame',0.9,0.7,1.35,AMEF,method='ascendant',inputs=AMEIN)
M('lisnard','ame')['claude']['note']="Report vers les urgences déduit. Le chiffre du camp (0,7) est inférieur au chiffrage."
M('zemmour','ame')['claude']['note']="Chiffre du camp : 1,3 Md€ (budget2027.fr), hors médiane."
PROF39=[{'label': '+10 % pour tous les enseignants (salaires bruts 2019, 898 400 enseignants)', 'value': '3,33 Md€', 'source': 'Institut Montaigne (2022)', 'url': 'https://www.institutmontaigne.org/presidentielle-2022/legislatives-2022/ensemble/revaloriser-les-salaires-des-enseignants-de-10'}, {'label': 'Salaire net moyen des enseignants (Insee, EQTP)', 'value': '2 664 € (2019) ; 3 190 € (2024)', 'source': 'Insee Première n° 1861 ; DEPP NI 26.36 (Insee Première n° 2100)', 'url': 'https://www.insee.fr/fr/statistiques/fichier/version-html/5393253/ip1861.pdf'}, {'label': 'Enseignants à la rentrée 2024', 'value': '712 806 (public) + 139 946 (privé) ; 725 000 + 141 000 en 2019-2020', 'source': 'Sénat, rapport PLF 2026, Enseignement scolaire', 'url': 'https://www.senat.fr/rap/l25-139-313/l25-139-3137.html'}]
PROFF='+10 % = 3,9 Md€ (Montaigne 2022 : 3,3 Md€ sur les salaires de 2019, × 3 190/2 664 pour le salaire moyen 2024, × 852 752/866 000 pour les effectifs) ; +20 % = 7,8 Md€ ; 70 % en vigueur en 2030 (règle commune) = −5,5'
for cid in ('philippe','lisnard'): SET(cid,'profs',-5.5,-7.8,-2.7,PROFF,inputs=PROF39)
SET('glucksmann','ecole',-4.2,-6.0,-2.7,"+10 % pour tous = 3,9 Md€ (valeur commune remise à 2024) ; avec la hausse graduée jusqu'à +25 %, ≈ 6 Md€ selon le candidat, soit ≈ +15 % en moyenne au barème commun (6 / 3,9 × 10) ; hausse planifiée sur 5 ans : 70 % en 2030 = −4,2 ; bornes : −6 (hausse complète dès 2030) et −2,7 (+10 % seul, 70 %)")
K('attal','profs',-1.9,-2.8,-1.8,"Chiffre du candidat : 2,5 à 3 Md€ ; 70 % en 2030 (règle commune) ≈ −1,9 ; borne haute : part explicite seule, +200 € net = +6,5 % de 3 090 € → 2,5 Md€ au barème commun (3,9 par +10 %), 70 % = −1,8 ; borne basse inchangée")
RET65='Fin de la suspension (retour au calendrier de 2023) ≈ +1,8 Md€ en 2030 ; 65 ans après les 64 ans (génération 1968, en 2032) : aucun effet en 2030 (Cour des comptes 2025 : +4,7 Md€ pour les retraites en 2035, effet à partir de 2032) ; borne haute +5,8 si le recul était accéléré (variante de la Cour : 65 ans dès la génération 1968, +8,4 Md€ en 2035)'
SET('philippe','retraites',1.8,1.8,5.8,RET65+' ; 45 annuités : ≈ 0 en 2030 (au plus un trimestre de plus pour les générations qui partent en 2030) ; capitalisation alimentée par les excédents de l\'Agirc-Arrco : 0 si le fonds reste une administration publique (classement non publié), sinon au plus ≈ −1,4',note="Les chiffres iFRAP 2023 (13,6 et 17,6 Md€ en 2030) supposaient un calendrier lancé en 2023 ; après la suspension votée en 2025, une reprise en 2027-2028 ne peut atteindre 65 ans avant 2030 qu'en accélérant le rythme, ce que le programme ne dit pas (« en moins de dix ans »). ≈ 30 Md€ vers 2035-2036 selon le camp.",proposal="Rétablir 64 ans et 43 annuités, puis 65 ans et 45 annuités en moins de dix ans ; capitalisation collective obligatoire alimentée par les excédents de l'Agirc-Arrco.")
SET('lisnard','retraites',1.8,1.8,5.8,'Fin de la suspension ≈ +1,8 Md€ en 2030 ; 65 ans après les 64 ans : effet à partir de 2032 (Cour des comptes 2025) ; borne haute +5,8 si le recul était accéléré (même règle que Philippe)',note='Calendrier du candidat non publié : même lecture que Philippe et Zemmour. Coût de transition vers la capitalisation exclu.')
SET('zemmour','aides',7.3,2.6,7.8,'Montaigne 2022 actualisé : RSA 1 465 × 12,2/11,78 (RSA 2025) = 1 517 ; aides au logement 1 894 et allocations familiales 2 216 × 8,2/7,6 (part des étrangers 2023) = 2 044 et 2 391 ; ASPA 1 184 × 1 043,59/903,20 = 1 368 → 7,3 Md€ ; borne haute avec la part provisoire 2025 (9,1 %) : 7,8 ; borne basse : variante restreinte (Montaigne 2024) 2,6',note="Reconfirmée le 17/09/2026 ; comptée « si la révision passe ». Montants totaux des aides au logement et des allocations familiales non actualisés (allocataires en baisse : 5,6 M et 4,7 M selon la Cnaf ; montants unitaires revalorisés) ; part de 2023 retenue car l'Insee signale une rupture de série en 2024. Le plan dit « aux citoyens français » (ressortissants de l'UE compris), plus large que la version chiffrée.")
M('zemmour','aides')['claude']['inputs']+=[{'label':'Part des étrangers dans la population','value':'7,6 % (2020), 8,2 % (2023), 9,1 % (2025, provisoire ; rupture de série en 2024)','source':'Insee','url':'https://insee.fr/fr/statistiques/3633212'}]
SET('lisnard','aides5',2.3,1.7,3.2,"Si la mesure passe : même condition (5 ans de séjour régulier) que la mesure chiffrée par l'Institut Montaigne en 2022 (2 127 M€ : aides au logement, allocations familiales, accueil du jeune enfant ; 40 % des allocataires étrangers) ; part des étrangers 7,6 % (2020) → 8,2 % (2023) : × 1,079 = 2,3 ; bornes : 30 % des allocataires (1,7) et 50 % avec la part provisoire 2025, 9,1 % (3,2)",note='Montants des prestations non actualisés (allocataires 2025 : 4,7 M pour les allocations familiales, 5,6 M pour les aides au logement, en baisse ; montants unitaires revalorisés) ; part des titres de moins de 5 ans de 2020 (40 %) non actualisée, alors que les premiers titres ont atteint 384 230 en 2025 (+11,2 %). Verdict « Exige une révision » inchangé.')
M('lisnard','aides5')['claude']['inputs']+=[{'label':'Part des étrangers dans la population','value':'7,6 % (2020), 8,2 % (2023), 9,1 % (2025, provisoire ; rupture de série en 2024)','source':'Insee','url':'https://insee.fr/fr/statistiques/3633212'}]
# annonces : budgets et documents publiés par les candidats (règles S070 et S075)
ADD('retailleau',{'id': 'chomage', 'theme': 'travail', 'title': 'Assurance chômage durcie', 'proposal': 'Appliquer les règles de juin 2024 (8 mois de travail sur 20, durée maximale de 15 mois) ; après une rupture conventionnelle, indemnisation limitée à six mois et plafonnée ; frontaliers indemnisés sur un salaire français ; dégressivité accélérée au-dessus de 3 000 € net.', 'claimed': '4 à 5 Md€ par an pour les règles de 2024 ; 12,5 à 15,7 Md€ avec les autres mesures (livret « Le travail gagnant »)', 'claimed_md': 4.5, 'estimates': [{'source': 'Gouvernement (mai 2024), repris dans la proposition de loi n° 1791', 'year': 2024, 'value': "Règles de juin 2024 : 3,6 Md€ d'économies par an", 'low_md': 3.6, 'high_md': 3.6, 'url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf'}], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': "Convention d'assurance chômage et décret ; risque de report des ruptures conventionnelles vers les licenciements.", 'claude': {'id': 'chomage', 'central': 3.6, 'low': 1.8, 'high': 8.2, 'method': 'médiane', 'formula': "Règles de juin 2024 : 3,6 Md€/an (chiffrage du gouvernement de mai 2024, le même que celui de la proposition de loi n° 1791 cité chez Attal) ; le chiffre du camp (4 à 5) n'entre pas dans la médiane. Ruptures conventionnelles limitées à 6 mois : dépenses de 9,1 Md€ en 2029 (Unédic) ; avec une durée moyenne d'≈ 11 mois après la réforme de 2023 (15 mois × 0,75), environ la moitié est versée après le 6e mois → ≈ +4,6 Md€ avant tout report vers les licenciements (non documenté) : en borne haute seulement (+3,6 + 4,6 = +8,2). Plafonds (ruptures, hauts revenus) non publiés ; frontaliers : chiffre du camp seul (0,5-0,7), non compté. Borne basse : −50 % (montée en charge incomplète en 2030)", 'inputs': [{'label': 'Règles de juin 2024 (8 mois sur 20, 15 mois)', 'value': "3,6 Md€ d'économies par an (gouvernement, mai 2024)", 'source': 'Proposition de loi n° 1791, exposé des motifs', 'url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf'}, {'label': 'Dépenses après rupture conventionnelle', 'value': '9,4 Md€ en 2024, 9,1 Md€ en 2029 en régime de croisière ; durée indemnisée moyenne 15 mois (sorties 2023) ; réforme 2023 : −25 % de durée', 'source': 'Unédic, panorama statistique sur les ruptures conventionnelles (février 2026)', 'url': 'https://www.unedic.org/storage/uploads/2026/02/26/panorama-statistique-sur-les-ruptures-conventionnelles_uid_69a021627a73e.pdf'}, {'label': 'Paramètres publiés', 'value': '15 mois, 6 mois après rupture conventionnelle, dégressivité au-dessus de 3 000 € net, rechargement 9 ou 12 mois', 'source': 'Les Républicains, « Le travail gagnant »', 'url': 'https://republicains.fr/wp-content/uploads/2026/01/51705_LesRepublicains_Brochures_A5-40P_DEF.pdf'}, {'label': 'Reconfirmation', 'value': '« en alignant les modalités des allocations chômage sur « les standards européens » »', 'source': 'Public Sénat (12/10/2026)', 'url': 'https://www.publicsenat.fr/actualites/economie/presidentielle-2027-bruno-retailleau-sengage-sur-un-plan-deconomies-de-pres-de-200-milliards-deuros-sil-est-elu'}], 'note': "Verdict proposé : sous conditions (convention d'assurance chômage et décret ; risque de report des ruptures conventionnelles vers les licenciements). Montée en charge : la réforme de 2024 devait produire l'essentiel de ses effets en deux à trois ans."}})
ADD('retailleau',{'id': 'ia', 'theme': 'depense', 'title': 'Plan IA de 23 Md€', 'proposal': "Plan IA sur le quinquennat (données, formation, talents, champions, déploiement, État, défense, cybersécurité) : 23 Md€ bruts, dont 11,6 Md€ d'investissement nouveau selon le camp ; assistant « Marianne » ; mesures fiscales pour les talents.", 'claimed': '23 Md€ bruts sur le quinquennat, dont 11,6 Md€ nouveaux (≈ 2,3 Md€ par an)', 'claimed_md': -2.3, 'estimates': [{'source': "Les Républicains, « L'IA au service des Français » (juillet 2026)", 'year': 2026, 'value': 'Investissement nouveau ≈ 11,6 Md€ sur le quinquennat', 'low_md': None, 'high_md': None, 'url': 'https://republicains.fr/wp-content/uploads/2026/07/LR_IA.pdf'}], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi de finances ; économies attendues de l'IA non chiffrées indépendamment.", 'claude': {'id': 'ia', 'central': -2.9, 'low': -4.4, 'high': -1.5, 'method': 'camp', 'formula': "Investissement nouveau 11,6 Md€ (tableau du camp) − 0,8 de fonds propres BPI « récupérables » (opération financière, sans effet sur le solde) = 10,8 Md€ cumulés → 3,5/15 en 2030 (règle commune) ≈ −2,5 ; + mesures fiscales « talents » (PFU à 30 % sur les gains d'acquisition, BSPCE, fin de la contribution patronale sur les actions gratuites, exonération d'IR « retour au pays ») : 2 Md€ sur le quinquennat selon le camp, qui les dit autofinancées par l'arrivée de talents (effet de comportement non compté) → 0,4/an ; total ≈ −2,9 ; bornes ±50 % (seul chiffrage : celui du camp)", 'inputs': [{'label': 'Tableau « Approche budgétaire »', 'value': "effort brut ≈ 23 Md€, investissement nouveau ≈ 11,6 Md€ (≈ 2,3 Md€/an) ; « Simplifier l'État par l'IA » 5 Md€ nouveaux ; fonds propres BPI 0,8 ; mesures « talents » 2 Md€", 'source': "Les Républicains, « L'IA au service des Français »", 'url': 'https://republicains.fr/wp-content/uploads/2026/07/LR_IA.pdf'}, {'label': 'Présentation par le candidat', 'value': "plan « à 25 milliards d'euros, soit 5 milliards par an » (présentation orale)", 'source': 'Maddyness (7/07/2026)', 'url': 'https://www.maddyness.com/2026/07/07/a-station-f-bruno-retailleau-presente-son-plan-a-25-milliards-deuros-pour-lia/'}], 'note': "Économies attendues de l'IA (≈ 15 Md€/an « à terme » : 7,5 de non-remplacements, déjà dans la fiche « État » ; ≈ 4 sur les achats ; 3 à 4 sur la fraude) non comptées en plus : pas de chiffrage indépendant. Suramortissement de 100 % sur trois ans (IA, robotique, calcul) : non chiffré par le camp, en note (le suramortissement du RN est compté au chiffre de son camp, 2,1). L'annonce orale du 7/07 (25 Md€, 5 Md€/an) diffère du document écrit : le document, plus précis, est retenu."}})
ADD('retailleau',{'id': 'profs', 'theme': 'social', 'title': 'Enseignants +135 à +300 € net', 'proposal': "Début de carrière aligné sur la moyenne européenne (+135 € net par mois) et la moitié de l'écart comblée au cœur de la carrière (≈ +300 € net par mois).", 'claimed': 'Plus de 3 Md€ par an en fin de quinquennat', 'claimed_md': -3, 'estimates': [{'source': 'Les Républicains, « Éducation » (31/08/2026)', 'year': 2026, 'value': 'Coût annoncé : plus de 3 Md€ par an en fin de quinquennat', 'low_md': -3, 'high_md': -3, 'url': 'https://republicains.fr/wp-content/uploads/2026/09/LR_Ecole_vF.pdf'}], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi de finances ; financement par la baisse du nombre d'élèves.", 'claude': {'id': 'profs', 'central': -2.1, 'low': -3.2, 'high': -1.1, 'method': 'camp', 'formula': 'Seul chiffrage : ≈ 3 Md€ par an en fin de quinquennat (camp) ; hausse planifiée sur le quinquennat : 70 % en vigueur en 2030 (règle commune, comme Philippe, Lisnard, Glucksmann et Attal) ≈ −2,1 ; bornes ±50 %. Financement par la baisse démographique non compté (même règle que Philippe et Attal).', 'inputs': [{'label': 'Coût annoncé', 'value': "« plus de 3 milliards d'euros par an en fin de quinquennat »", 'source': 'Les Républicains, « Éducation »', 'url': 'https://republicains.fr/wp-content/uploads/2026/09/LR_Ecole_vF.pdf'}, {'label': 'Présentation', 'value': "« revaloriser significativement les salaires des enseignants, avec l'objectif de rapprocher leur rémunération de la moyenne européenne »", 'source': 'Public Sénat (31/08/2026)', 'url': 'https://www.publicsenat.fr/actualites/politique/presidentielle-2027-bruno-retailleau-veut-refonder-lecole-autour-de-quatre-axes-principaux'}], 'note': "Ordre de grandeur cohérent avec Attal (+200 € pour tous, jusqu'à +500 € : 2,5 à 3 Md€ selon son camp, −1,9)."}})
ADD('retailleau',{'id': 'transmission', 'theme': 'fiscalite', 'title': "Transmission d'entreprise sans droits tant qu'elle n'est pas vendue", 'proposal': 'Droits de succession et de donation sur les entreprises à activité réelle calculés à la transmission mais exigibles seulement en cas de cession.', 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': 'Par la loi de finances ; financement non précisé dans la mesure.', 'claude': {'id': 'transmission', 'central': -1.8, 'low': -5.3, 'high': -1.6, 'method': 'ascendant', 'formula': "Même calcul que Le Pen : le pacte Dutreil exonère déjà 75 % de la valeur et coûte 4,85 à 5,7 Md€ (IPP / Cour des comptes) ; ne plus percevoir les 25 % restants ≈ 1/3 de ce coût, soit 1,6 à 1,9, ≈ −1,8 ; borne basse : Institut Montaigne 2024 (5,3) ; report et non exonération : l'impôt reste dû en cas de vente (peu de recettes en 2030)", 'inputs': [{'label': 'Coût actuel du pacte Dutreil', 'value': '4,85 à 5,7 Md€', 'source': 'IPP / Cour des comptes', 'url': 'https://www.ipp.eu/wp-content/uploads/2025/11/Dutreil_CourDesComptes-6_compressed.pdf'}, {'label': 'Même mesure (RN)', 'value': '5,3 Md€ (2024)', 'source': 'Institut Montaigne', 'url': 'https://www.institutmontaigne.org/ressources/documents/synthese-legislatives-2024-micro-chiffrages-institut-montaigne-rn.pdf'}, {'label': 'Proposition écrite', 'value': "« tant qu'il n'y a pas de cession, il n'y a pas d'imposition »", 'source': 'Les Républicains, « Produire plus »', 'url': 'https://republicains.fr/wp-content/uploads/2026/02/LR_Produire_Plus_LIVRET.pdf'}], 'note': 'Périmètre plus large que le pacte Dutreil (toute entreprise à activité réelle, holdings au prorata) : la valeur centrale est un minimum.'}})
ADD('lisnard',{'id': 'gel_pensions', 'theme': 'retraites', 'title': 'Gel des pensions au-dessus de 2 200 €', 'proposal': "Geler l'indexation des pensions supérieures à 2 200 € par mois (gel « temporaire » selon Capital), les petites pensions restant indexées.", 'claimed': "2 à 3 Md€ la première année avec d'autres prestations (Europe 1, 27/10/2026)", 'claimed_md': None, 'estimates': [{'source': 'IPP (via franceinfo, 28/09/2026)', 'year': 2026, 'value': "Désindexation d'un an au-delà de 2 000 € brut : 2,8 Md€ ; au-delà de 3 000 € : 1,2 Md€", 'low_md': 1.2, 'high_md': 2.8, 'url': 'https://www.franceinfo.fr/economie/impots/desindexer-les-retraites-peut-rapporter-6-6-milliards-d-euros-mais-cette-mesure-ne-sera-pas-sans-effet-analyse-une-etude_8212862.html'}], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': 'Loi de financement de la Sécurité sociale ; durée du gel non publiée.', 'claude': {'id': 'gel_pensions', 'central': 2.5, 'low': 1.2, 'high': 5.0, 'method': 'médiane', 'formula': "IPP (28/09/2026) : désindexation pour un an des pensions au-delà de 2 000 € brut ≈ 2,8 Md€ ; au-delà de 3 000 € ≈ 1,2 ; seuil de 2 200 € par interpolation ≈ +2,5 (un an de gel, effet durable sur le niveau des pensions en 2030, même lecture que l'année blanche d'Attal) ; borne haute +5,0 (gel renouvelé une 2e année) ; borne basse +1,2 (seuil net ou gel limité à la part au-delà du seuil)", 'inputs': [{'label': 'Désindexation au-delà de 2 000 € / 3 000 €', 'value': '2,8 / 1,2 Md€ ; désindexation complète 6,6 Md€ (5,2 après effets indirects)', 'source': 'IPP, via franceinfo (28/09/2026)', 'url': 'https://www.franceinfo.fr/economie/impots/desindexer-les-retraites-peut-rapporter-6-6-milliards-d-euros-mais-cette-mesure-ne-sera-pas-sans-effet-analyse-une-etude_8212862.html'}, {'label': 'Seuil du site', 'value': "« la désindexation des retraites au-delà d'un seuil, de l'ordre de 2 000 euros mensuels »", 'source': 'unenouvelleenergie.fr, « Quelles économies propose David Lisnard ? » (mise à jour le 16/10/2026)', 'url': 'https://www.unenouvelleenergie.fr/questions/quelles-economies-david-lisnard-propose-t-il-et-ou-exactement/'}, {'label': 'Gel temporaire', 'value': "« un gel temporaire de l'indexation uniquement sur les pensions supérieures à 2 200 euros par mois »", 'source': 'Capital, copie Yahoo Finance (28/10/2026) ; article original de Capital non retrouvé', 'url': 'https://fr.finance.yahoo.com/actualites/retraite-d%C3%A9passe-2-200-euros-074829095.html'}], 'note': "Durée du gel non publiée (un an retenu). Le camp affecte ces économies à la transition vers la capitalisation, dont le coût n'est pas compté. Le projet de loi de financement de la Sécurité sociale pour 2027 prévoit déjà une désindexation au-delà de 1 260 € : s'il est voté, la situation de départ change pour tous."}})
ADD('philippe',{'id': 'ingenieurs', 'theme': 'depense', 'title': '100 000 ingénieurs par an', 'proposal': "Porter le nombre d'ingénieurs formés de 40 000 à 100 000 par an en cinq ans.", 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': "Capacités d'accueil et enseignants à recruter ; moyens non publiés.", 'claude': {'id': 'ingenieurs', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'formula': "Non chiffrable : moyens non publiés (places nouvelles ou réorientation d'étudiants, écoles publiques ou privées)", 'inputs': [{'label': 'Objectif', 'value': "« Massifier la production d'ingénieurs, de 40 000 à 100 000 par an en cinq ans. »", 'source': 'edouardphilippe.fr, « Pour une France plus conquérante »', 'url': 'https://www.edouardphilippe.fr/priorites/pour-une-france-plus-conquerante'}, {'label': "Coût d'une année d'étude à l'université", 'value': '12 500 €', 'source': "Institut Montaigne (2024), d'après le MESR", 'url': 'https://www.institutmontaigne.org/ressources/documents/synthese-legislatives-2024-micro-chiffrages-institut-montaigne-rn.pdf'}], 'note': "Indicatif : si toutes les places étaient nouvelles et publiques, 60 000 diplômés de plus par an × 3 ans × 12 500 € (même coût que les places à l'université de Mélenchon) ≈ 2,25 Md€ à terme, ≈ −1,6 en 2030 (70 %) ; −1,0 si un tiers des places sont dans des écoles privées.", 'nc': True}})
SET('attal','travail',3.6,1.8,4.0,'Réforme de 2024 : 3,6 Md€/an (chiffrage du gouvernement de mai 2024, même entrée que chez Retailleau) ; chiffre du camp (« plus de 4 ») en borne haute, hors médiane ; borne basse −50 % (montée en charge incomplète en 2030) ; heures sup : 0',method='médiane',proposal="Supprimer le contingent annuel d'heures supplémentaires (220 h par salarié à défaut d'accord) et appliquer la réforme de l'assurance chômage de 2024 (8 mois de travail sur 20, durée maximale de 15 mois).",nc=False,inputs=[{'label': 'Réforme de 2024', 'value': "3,6 Md€ d'économies par an (gouvernement, mai 2024)", 'source': 'Proposition de loi n° 1791 (cosignée par G. Attal)', 'url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf'}, {'label': 'Programme', 'value': "« une réforme de l'assurance chômage qui incite au travail et qui créerait 100 000 emplois supplémentaires »", 'source': 'attalpresident.fr, « Travail et salaires »', 'url': 'https://attalpresident.fr/programme/travail-salaires'}],note="Le programme renvoie à la réforme de 2024 portée par le candidat (« 100 000 emplois », « plus de 4 milliards ») sans en republier les paramètres : même réforme, même chiffrage que Retailleau.",verdict='sous_conditions',obstacle="Convention d'assurance chômage et décret.")
m=M('attal','travail'); m['estimates']=m.get('estimates',[])+[{"source":"Gouvernement (mai 2024), repris dans la proposition de loi n° 1791","year":2024,"value":"Règles de juin 2024 : 3,6 Md€ d'économies par an","low_md":3.6,"high_md":3.6,"url":"https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf"}]; m['claude'].pop('nc',None)
m=M('attal','ia'); m['proposal']="200 Md€ d'investissements dans l'IA et le quantique d'ici 2040, moitié publics (100 Md€), moitié privés ; soutien par la commande publique ; assistant IA pour chaque élève et chaque patient ; 20 millions de salariés formés."; k=m['claude']; k['formula']="Non chiffrable : part nouvelle des 100 Md€ publics non publiée (fonds européens et crédits d'investissement existants cités)"; k['note']="Indicatif : de −1,7 à −7,1 Md€ en 2030 (100 Md€ publics d'ici 2040 : montée en charge linéaire sur 14 ans ≈ −3,3, flux moyen −7,1) ; même règle que le plan IA de Retailleau, compté pour sa seule part nouvelle publiée."; k['inputs']=[{'label': 'Montant, parité, horizon', 'value': "200 Md€ d'ici 2040, « à parité entre fonds publics et privés »", 'source': 'AFP (28/10/2026)', 'url': 'https://www.boursorama.com/bourse/actualites/attal-veut-une-economie-liberale-mais-planifiee-pour-financer-un-capitalisme-de-l-innovation-2009251c4e7c38816acb9df60c7eb587'}, {'label': 'Part publique (juin)', 'value': '« partagé à parité stricte entre le financement public et privé » ; financement par « des économies structurelles »', 'source': 'attalpresident.fr (entretien aux Échos)', 'url': 'https://attalpresident.fr/actualites/gabriel-attal-appelle-a-une-rupture-economique-dans-les-echos'}, {'label': 'Même annonce', 'value': '« répartis à parts égales entre financements publics et privés »', 'source': 'Maddyness (28/10/2026)', 'url': 'https://www.maddyness.com/2026/10/28/presidentielle-2027-gabriel-attal-veut-investir-200-milliards-deuros-dans-lia-et-le-quantique/'}]
SET('lisnard','csg_actifs',-29.2,-31.6,-26.2,"2,6 points × 12,0 Md€ par point (CSG sur les revenus d'activité 2025 : 110,4 Md€ pour 9,2 points, DSS, même base que la fiche CSG de Zemmour) = 31,2 Md€ ; avec la déductibilité de toute la CSG et de la CRDS (fiche « CSG et CRDS déductibles », −2,4, comptée à part), la part déductible passe de 6,8 à 7,1 points : impôt sur le revenu −0,4 (ratio de 10,7 %, comme Zemmour) ; total des deux mesures −31,6, dont −2,4 déjà comptés → −29,2 ; borne basse −31,6 (baisse prise sur la part déductible, sans déductibilité étendue) ; borne haute −26,2 (impôt récupéré au ratio Montaigne 2022 de la mesure CSG de Zemmour, 16 %)",method='ascendant',nc=False,proposal="Abaisser la CSG sur les revenus d'activité de 9,2 % à 6,6 %, le taux des retraités modestes, sans hausse du coût du travail.",claimed="Non chiffré ; financée par des économies sur les agences et organismes publics",verdict='sous_conditions',obstacle="Compensation de la Sécurité sociale ; financement par des économies sans chiffrage indépendant.",note="Taux confirmé par le candidat le 27/10/2026 (Europe 1), après la tribune du 16/04 et l'entretien du 29/08. Baisse d'impôt sans calendrier : comptée entière en 2030 (règle commune), sans déduire le financement annoncé, comme la baisse de cotisations de Retailleau. Base 2025 non projetée en 2030.",inputs=[{"label":"Taux cible","value":"« aligner la CSG sur les revenus d'activité sur celle des inactifs, en la faisant passer de 9,2 % à 6,6 % »","source":"Europe 1 (27/10/2026)","url":'https://www.europe1.fr/politique/en-direct-emeutes-parcoursup-primaire-a-droite-ce-quil-faut-retenir-de-linterview-de-david-lisnard-dans-objectif-elysee-2027-1186743'},{"label":"CSG sur les revenus d'activité 2025","value":"110,4 Md€ (9,2 points)","source":"DSS, PLFSS 2025, annexe 3 (même base que la fiche CSG de Zemmour)","url":"https://www.securite-sociale.fr/la-secu-en-detail/loi-de-financement/annexes"},{"label":"CSG non déductible des revenus d'activité","value":"18,64 Md€ pour 2,4 points (2021) ; déductibilité ≈ 2,0 Md€ d'impôt","source":"iFRAP (2023)","url":"https://www.ifrap.org/budget-et-fiscalite/pourquoi-il-faut-rendre-la-csg-totalement-deductible-de-lir-sur-les-revenus-dactivite"}])
M('lisnard','csg_actifs')['claude'].pop('nc',None)
m=M('lisnard','cotisations'); m['claude']['exclude']=True; m['claude']['note']="Doublon : la baisse de la CSG des actifs (fiche à part, −29,2) est le premier instrument publié de cette baisse ; le reste (jusqu'à 120 Md€ promis) n'est pas paramétré. " + (m['claude'].get('note') or '')
sl=C['lisnard']['sim']; sl['salaire_net']={"gain_mensuel":round(SQ.get('salaire_moyen',2733)*0.026*0.9825/0.78,1),"ref":SQ.get('salaire_moyen',2733),"prorata":True,"sans_plafond":True,"independants":True,"public":"actifs","note":"Baisse de la CSG sur les revenus d'activité de 9,2 % à 6,6 % : 2,6 points sur 98,25 % du salaire brut (brut ≈ net / 0,78), au prorata du revenu"}
sl['tous']=(sl.get('tous') or [])+["Baisse des cotisations : jusqu'à +400 €/mois promis à terme pour un salaire moyen ; au-delà de la baisse de CSG, aucun paramètre publié : non calculé ici."]
# simulateur : durée d'indemnisation des règles de 2024 (15 mois avant 57 ans ; calculée avant 55 ans, âge à partir duquel la durée actuelle est déjà plus longue)
C['retailleau']['sim']['chomage_duree']={"mois":15,"avant":55,"seuil":57,"rc":6}
C['attal']['sim']['chomage_duree']={"mois":15,"avant":55,"seuil":57}
for cid,a0,b0 in (('retailleau',"après une rupture conventionnelle (durée non publiée)","après une rupture conventionnelle (6 mois au plus)"),('attal',"Réforme pour inciter au travail, non détaillée","Réforme de l'assurance chômage de 2024 : 8 mois de travail sur 20 pour ouvrir des droits, 15 mois d'indemnisation au plus")):
    sc=C[cid]['sim']; assert a0 in sc['chomeurs'], cid; sc['chomeurs']=sc['chomeurs'].replace(a0,b0)
# simulateur : taxes sur les carburants (tarifs des douanes 2017 et 2026, €/l hors TVA) ; prix à la pompe de la semaine du 23/10/2026 (ministère)
SQ['prix_sp95']=2.18; SQ['prix_gazole']=2.35; SQ['prix_carburant_url']=NPG
C['le-pen']['sim']['accise_carburant']={"essence":0.0322,"gazole":0.0633,"note":"Taxe sur les carburants ramenée à son tarif de 2017 : −3,22 c€ par litre d'essence et −6,33 c€ par litre de gazole, hors TVA (tarifs des douanes)"}
C['zemmour']['sim']['accise_carburant']={"essence":round(0.6902/3,4),"gazole":round(0.6075/3,4),"note":"Taxe sur les carburants baissée d'un tiers : −23,0 c€ par litre d'essence et −20,3 c€ par litre de gazole, hors TVA (tarifs 2026 des douanes)"}
for cid in ('le-pen','zemmour'):
    sc=C[cid]['sim']; n0=len(sc['tous']); sc['tous']=[t for t in sc['tous'] if 'non calculée ici (tarifs à vérifier)' not in t]; assert len(sc['tous'])==n0-1, cid
# simulateur : part fiscale entière dès le 2e enfant (Le Pen) ; congé de naissance (Retailleau) en note
C['le-pen']['sim']['ir_reforme']={"part2":True,"note":"Part fiscale entière (au lieu d'une demi-part) dès le 2e enfant"}
C['retailleau']['sim']['tous']=(C['retailleau']['sim'].get('tous') or [])+["Congé de naissance jusqu'aux 6 mois de l'enfant, payé 70 % du salaire (2 mois aujourd'hui) : un choix de garde, pas un gain, non calculé ici."]
MISS={'glucksmann': 'stages payés au moins 1 000 €/mois (coût public sous 1 Md€, surtout à la charge des employeurs), séjour collectif garanti à chaque enfant (paramètres non publiés)', 'philippe': 'effectifs réduits en maternelle et en primaire, soutien scolaire universel et gratuit, prêt à taux zéro à chaque naissance, plafonds de donation relevés pendant trois ans, temps partiel parental payé deux mois, aides sociales des étrangers alignées sur la moyenne européenne, capacité de calcul IA doublée, climatisation des lieux accueillant des personnes fragiles, 8 EPR supplémentaires', 'retailleau': 'baisse des droits de succession « au maximum du possible », donations de 150 000 € par parent aux moins de 30 ans pendant trois ans, cumul emploi-retraite exonéré, Fonds France Production (0,6 Md€/an), suramortissement IA et robotique, arrêt de subventions à des associations (3 Md€ cumulés, sans chiffrage indépendant)', 'attal': "annulation des suppressions de postes d'enseignants du budget 2027 (sous 1 Md€), crédit d'impôt « productivité » (montant non publié)", 'melenchon': 'bac professionnel en quatre ans (coût non publié), suppression de Parcoursup', 'le-pen': "dispense d'impôt sur le revenu pour les entrepreneurs (public et durée non publiés), fonds souverain (opération financière), abrogation de la loi Hulot"}
for cid,txt in MISS.items():
    t0=C[cid]['claude_total']; t0['missing']=(t0.get('missing','')+', '+txt).strip(', ')
t=C['philippe']['claude_total']; assert ', passage à 45 annuités, capitalisation' in t['missing']; t['missing']=t['missing'].replace(', passage à 45 annuités, capitalisation',", capitalisation collective obligatoire (classement du fonds non publié)")
t=C['retailleau']['claude_total']; assert 'assurance chômage, ' in t['missing']; t['missing']=t['missing'].replace('assurance chômage, ','',1)
for cid,mid in (('lisnard','csg_actifs'),('retailleau','chomage'),('retailleau','ia'),('retailleau','profs'),('retailleau','transmission'),('lisnard','gel_pensions'),('attal','travail')):
    k=M(cid,mid)['claude']; assert not k.get('nc') and not k.get('exclude'), (cid,mid)

# --- review 16 : veille du 27 au 29/10/2026 (discours et entretiens) ; registre S085, S086
ADD('glucksmann',{'id': 'leasing_social', 'theme': 'energie', 'title': 'Leasing social : un million de voitures électriques', 'proposal': 'Mettre un million de voitures électriques en location sociale à environ 100 € par mois pour les ménages modestes.', 'claimed': '6 Md€ pour un million de véhicules (Cléon, 2/10/2026)', 'claimed_md': -6, 'estimates': [{'source': 'AFP (via La Gazette France, 2/10/2026)', 'year': 2026, 'value': "Un million de véhicules, « ce qui coûterait 6 milliards d'euros »", 'low_md': -6, 'high_md': -6, 'url': 'https://www.lagazettefrance.fr/article/en-seine-maritime-glucksmann-defend-les-voitures-electriques-et-la-transition-ecologique'}], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Par la loi de finances ; financement et échéance non publiés.', 'claude': {'id': 'leasing_social', 'central': -1.4, 'low': -6.0, 'high': -0.7, 'method': 'camp', 'formula': 'Coût annoncé 6 Md€ pour un million de véhicules, échéance non publiée : fin du quinquennat supposée (même règle que les réservistes de Philippe), montant cumulé → flux 2030 = 3,5/15 × 6 ≈ −1,4 ; borne basse −6 (si les 6 Md€ sont annuels) ; borne haute −0,7 (programme étalé sur 10 ans)', 'inputs': [{'label': 'Coût annoncé', 'value': '6 Md€ pour un million de véhicules', 'source': 'AFP (2/10/2026)', 'url': 'https://www.lagazettefrance.fr/article/en-seine-maritime-glucksmann-defend-les-voitures-electriques-et-la-transition-ecologique'}], 'note': 'Seul chiffrage : celui du candidat (aucun chiffrage indépendant). Financement non publié. Version du 19/09 (100 000 auxiliaires de vie, « moins de 1 Md€/an ») présentée comme un exemple.'}})
ADD('lisnard',{'id': 'prisons', 'theme': 'securite', 'title': '20 000 places de prison', 'proposal': 'Construire 20 000 places de prison supplémentaires.', 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Construction et personnel à financer ; calendrier non publié.', 'claude': {'id': 'prisons', 'central': -0.6, 'low': -1.8, 'high': -0.3, 'method': 'ascendant', 'formula': "Même règle que Le Pen (30 000 places) et Retailleau (10 000 places), construction exclue : 20 000 places × 32 k€ de coût annuel d'un détenu ≈ −0,64 ≈ −0,6 ; borne basse avec la construction : 370 k€ la place (Sénat, cité par Montaigne) × 20 000 sur 5 ans ≈ 1,5 + moitié des places ouvertes ≈ 0,3 → −1,8 ; borne haute : moitié des places ouvertes en 2030 (−0,3)", 'inputs': [{'label': "Coût d'un détenu", 'value': '≈ 32 000 €/an', 'source': 'Terra Nova (CNAPE)', 'url': 'https://www.cnape.fr/documents/pour-en-finir-avec-les-peines-plancher'}, {'label': "Coût de construction d'une place", 'value': '370 000 € (Sénat, 2023)', 'source': 'Institut Montaigne (2024)', 'url': 'https://www.institutmontaigne.org/ressources/documents/synthese-legislatives-2024-micro-chiffrages-institut-montaigne-rn.pdf'}, {'label': 'Proposition', 'value': '« Justice : 20 000 places de prison supplémentaires » (entretien RTL du 20/10/2026)', 'source': 'Nouvelle Énergie', 'url': 'https://www.unenouvelleenergie.fr/david-lisnard-sur-rtl-lordre-conditionne-la-liberte-la-prosperite-et-la-paix/'}], 'note': 'Calendrier non publié. Point commun ouvert : compter ou non la construction (note de la fiche Le Pen), même décision pour les trois.'}})
ADD('melenchon',{'id': 'recherche', 'theme': 'depense', 'title': 'Recherche et université : plan de la France insoumise', 'proposal': 'R&D publique à 1,5 % du PIB en 2032 (R&D totale ≥ 3 %) ; 40 000 recrutements statutaires sur 5 ans ; 8 000 contrats doctoraux de plus par an, contrat porté à 4 ans ; 30 000 logements étudiants par an ; gratuité des études supérieures et fin de la CVEC ; repas à 1 € au CROUS pour tous.', 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Trajectoire 2027-2032 et coût non publiés.', 'claude': {'id': 'recherche', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'formula': 'Non chiffrable : trajectoire 2027-2032 et définition (dépense exécutée ou financée) non publiées ; aucun coût publié par le camp', 'inputs': [{'label': 'Effort de recherche des administrations (2023)', 'value': '0,74 % du PIB exécutés (DIRDA 20,9 Md€) ; 0,94 % financés (DNRDA 26,5 Md€)', 'source': "SIES, Note d'information 25.12", 'url': 'https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2025-11/ni-sies-2025-12-38272.pdf'}, {'label': 'Cible publiée', 'value': '1,5 % du PIB pour le secteur public en 2032', 'source': 'LFI, plan ESR (26/10/2026)', 'url': 'https://melenchon2027.fr/programme/plans-thematiques/esr/'}], 'note': "Indicatif, hors total : écart de 0,56 point (financement) à 0,76 point (exécution) de PIB, soit 17 à 23 Md€ en 2032 à 30 Md€ le point ; à mi-chemin d'une hausse linéaire 2027-2032 (4/6 en 2030) ≈ −11 à −16 Md€ en 2030, recrutements et contrats doctoraux compris. 40 000 postes seuls : 40 000 × 61,6 k€ × 70 % ≈ −1,7 Md€ en 2030 (en partie couverts par la fiche des 250 000 places). Contrats doctoraux, logements, gratuité, repas : coûts unitaires non vérifiés ici. À reprendre avec le programme du 6/11 (S001/S037).", 'nc': True}})
ADD('philippe',{'id': 'service_national', 'theme': 'depense', 'title': 'Service national obligatoire', 'proposal': 'Rétablir un service national obligatoire pour les jeunes, avec un volet environnemental.', 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Durée, forme et calendrier non publiés.', 'claude': {'id': 'service_national', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'formula': 'Non chiffrable : durée et forme non publiées', 'inputs': [{'label': 'Annonce', 'value': "« rétablir un service national obligatoire » (entretien au Point, 27/10/2026, rapporté par L'Express)", 'source': "L'Express via Orange Actu", 'url': 'https://actu.orange.fr/politique/presidentielle-2027-edouard-philippe-veut-diviser-l-immigration-legale-par-deux-face-a-l-echec-de-l-integration-l-express-via-6medias-CNT000002tpDKM.html'}, {'label': 'Site du candidat', 'value': '« futur service national », « jeunes appelés »', 'source': 'edouardphilippe.fr', 'url': 'https://www.edouardphilippe.fr/'}], 'note': 'Indicatif : de −0,5 (un mois) à −4,8 Md€ (dix mois) par an, mêmes calculs que pour Attal et Glucksmann ; montée en charge non publiée.', 'nc': True}})
m=M('philippe','immigration'); m['proposal']="Diviser par deux l'immigration légale sur le quinquennat (moins de 200 000 titres par an) : titres réservés au travail et aux études, regroupement familial restreint (moratoire annoncé le 8/10), accord de 1968 avec l'Algérie dénoncé, protocole CEDH, liste UE de pays sûrs."
m['claude']['inputs']=(m['claude'].get('inputs') or [])+[{"label":"Précisions","value":"« diviser l'immigration légale par deux », titres réservés « aux seuls motifs professionnels et aux étudiants », « restreindre le regroupement familial » (entretien au Point, 27/10/2026)","source":"L'Express via Orange Actu","url":'https://actu.orange.fr/politique/presidentielle-2027-edouard-philippe-veut-diviser-l-immigration-legale-par-deux-face-a-l-echec-de-l-integration-l-express-via-6medias-CNT000002tpDKM.html'}]
for c0 in D['candidates']:
    if c0['id']=='zemmour': assert c0['poll']=='3-4,5 %'; c0['poll']='4-4,5 %'
t=C['glucksmann']['claude_total']; a0="leasing social pour 100 000 auxiliaires de vie (« moins de 1 Md€ par an » selon le camp), "; assert a0 in t['missing']; t['missing']=t['missing'].replace(a0,'')
t=C['lisnard']['claude_total']; assert t['missing'].endswith(', 20 000 places de prison'); t['missing']=t['missing'][:-len(', 20 000 places de prison')]
for cid,txt in (('melenchon',"livret A relevé à 30 000 € et rémunéré au moins à l'inflation, « Livret B » défiscalisé (coûts non publiés)"),('philippe',"livret capital France (fiscalité non publiée)"),('attal',"leasing social étendu aux voitures électriques d'occasion (paramètres non publiés)")):
    t0=C[cid]['claude_total']; t0['missing']=(t0.get('missing','')+', '+txt).strip(', ')
for cid,mid in (('glucksmann','leasing_social'),('lisnard','prisons')): assert not M(cid,mid)['claude'].get('nc')
D['asof']='29 octobre 2026'

# --- review 17 : points de méthode, sources vérifiées (29/10/2026) ; registre S076, S077, S081, S072, S073, S087
# carburants : même base pour les deux mesures (volumes 2025, tarifs 2026, calage sur les recettes 2025 du Conseil des prélèvements obligatoires)
SET('zemmour','accise',-9.0,-12,-8.2,"Même base que la TICPE de Le Pen : volumes 2025 (gazole 32 Mm³, dont 7,6 Mm³ remboursés aux poids lourds et 0,8 Mm³ aux autocars ; essences 15,6 Mm³) × tarifs 2026 (gazole 60,75 €/hl ; SP95-E5 69,02 et E10 67,02, moyenne 68,02). Un tiers : gazole non remboursé 23,6 Mm³ × 20,25 €/hl = 4,78 ; poids lourds : le tarif national (40,50) passe sous leur tarif net (45,19), perte 4,69 €/hl × 7,57 Mm³ = 0,36 ; autocars : tarif net (39,19) inchangé, 0 ; essences 15,6 Mm³ × 22,67 €/hl = 3,54 ; total 8,67 aux tarifs normaux. Calage sur les recettes 2025 publiées (CPO : 17,3 + 9,9 = 27,2 Md€, contre 28,7 aux tarifs normaux pour les mêmes volumes : tarifs réduits E85, E10, B100, Corse, taxis) : × 0,948 = 8,2 ; + TVA assise sur cette part d'accise, à mi-chemin entre 0 (entreprises) et 20 % : 0,8 → ≈ −9,0. Borne haute : accise seule (−8,2) ; borne basse : chiffre du camp (−12)",method='ascendant',inputs=[{'label': "Accise 2025 sur le gazole et l'essence", 'value': "17,3 + 9,9 = 27,2 Md€ (27 Mt de gazole, 11,8 Mt d'essence)", 'source': 'Conseil des prélèvements obligatoires (Cour des comptes), juin 2026, p. 77', 'url': 'https://www.ccomptes.fr/sites/default/files/2026-06/20260603-Quel-avenir-pour-la-fiscalite-de-l-energie.pdf'}, {'label': "Partage de l'accise en 2025", 'value': '43,2 Md€ bruts toutes énergies, dont 14,4 Md€ aux collectivités', 'source': 'Conseil des prélèvements obligatoires, juin 2026, p. 52', 'url': 'https://www.ccomptes.fr/sites/default/files/2026-06/20260603-Quel-avenir-pour-la-fiscalite-de-l-energie.pdf'}, {'label': 'Accise sur les énergies nette, part État', 'value': '25,2 Md€ en 2025 ; 23,5 Md€ au PLF 2027, dont « accise sur les carburants » 16,3 Md€', 'source': 'Projet de loi de finances pour 2027 (exposé général et État A)', 'url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b3210_projet-loi.pdf'}, {'label': 'Livraisons de carburants (année mobile à septembre 2026)', 'value': 'supercarburants (SP95-E10, SP95-E5, SP98, E85) 15 638 milliers de m³ ; gazoles routiers 30 190', 'source': 'DGEC, Cours, prix et marges des produits pétroliers, 23/10/2026', 'url': 'https://www.ecologie.gouv.fr/sites/default/files/documents/NPG-2026.10.23.pdf'}, {'label': 'Tarifs 2026, remboursements, volumes 2025', 'value': 'repris de la fiche TICPE de Le Pen (Douanes, Voies et moyens tome II, CNR, CPDP)', 'source': 'Fiche ticpe (Le Pen)', 'url': 'https://www.douane.gouv.fr/sites/default/files/ba_files/da/2026-02/BOD%20DetT%20mars%202026.pdf'}, {'label': 'Coût annoncé', 'value': '12 Md€ de manque à gagner', 'source': 'combienjegagne.fr (camp)', 'url': 'https://combienjegagne.fr/'}]+[i for i in M('zemmour','accise')['claude']['inputs'] if 'douane' in (i.get('url') or '') or 'Livraisons' in i.get('label','') or 'Remboursement' in i.get('label','')])
SET('le-pen','ticpe',-2.1,-3.9,-1.9,"Même base que l'accise de Zemmour : écart de tarif 2026 − 2017 × volumes 2025 (inchangé : gazole 23,6 Mm³ × 6,33 = 1,49 ; essences 15,6 Mm³ × 3,22 = 0,50) ; calage sur les recettes 2025 publiées (CPO 27,2 / 28,7 aux tarifs normaux = 0,948) : 1,99 × 0,948 = 1,89 ; + fioul domestique 4 Mm³ × 4,50 = 0,18 (hors calage, absent des chiffres du CPO) ; accise ≈ 2,07 ; + TVA à mi-chemin entre 0 et 5,5 % : 0,06 → ≈ −2,1. Borne haute : volumes 2030 si les tendances 2025 continuent (−1,9) ; borne basse : chiffre du camp (−3,9), hors calcul",method='ascendant',inputs=[{'label': "Accise 2025 sur le gazole et l'essence", 'value': '17,3 + 9,9 = 27,2 Md€', 'source': 'Conseil des prélèvements obligatoires (Cour des comptes), juin 2026', 'url': 'https://www.ccomptes.fr/sites/default/files/2026-06/20260603-Quel-avenir-pour-la-fiscalite-de-l-energie.pdf'}, {'label': 'Ligne du contre-budget (2027)', 'value': '3,9 Md€', 'source': "Groupe RN à l'Assemblée nationale, contre-budget 2027 (dossier publié sur deputes-rn.fr)", 'url': 'https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf'}]+[i for i in M('le-pen','ticpe')['claude']['inputs'] if 'douane' in (i.get('url') or '') or 'Livraisons' in i.get('label','') or 'Remboursement' in i.get('label','')])
k=M('zemmour','accise')['claude']; k['note']=(k.get('note') or '').replace("Aucun chiffrage indépendant ; base 2025 non projetée en 2030","Aucun chiffrage indépendant ; base 2025 non projetée en 2030 ; le chiffre de 24,8 Md€ (attribué à la Cour des comptes sans référence) est retiré")
# aides réservées : même actualisation pour les trois études (part des étrangers et naissances, dernières données officielles)
SET('le-pen','immigration',8.3,1.9,14.3,'Si la mesure passe : Montaigne 2024 actualisé avec la même règle que Zemmour et Lisnard (seule la part des étrangers est mise à jour, montants inchangés) : prestations familiales 3,8 × 13,7 % (naissances de deux parents étrangers, 2025) / 11,7 % (2022) = 4,4 ; RSA et prestations de solidarité 2,6 × 8,2 % / 7,8 % = 2,7 ; asile 1,2 → 8,3 Md€ ; AME comptée à part ; bornes inchangées',inputs=[{'label': 'Prestations familiales réservées (2024)', 'value': '3,8 Md€ (2,6 à 3,9) ; base 2022 : 32,6 Md€, 11,7 % des naissances', 'source': 'Institut Montaigne', 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/accorder-les-prestations-familiales-aux-seuls-foyers-dont-au-moins-un-des-parents-est-francais/'}, {'label': 'RSA et prestations de solidarité après 5 ans de travail (2024)', 'value': '2,6 Md€ (0,6 à 3,0) ; part des étrangers 7,8 % (2022)', 'source': 'Institut Montaigne', 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/reserver-le-benefice-du-rsa-et-des-prestations-de-solidarites-aux-etrangers-ayant-au-moins-5-ans-dequivalent-temps-plein-travaille-en-france/'}, {'label': 'Naissances de deux parents étrangers', 'value': '83 820 / 725 997 (2022) ; 86 535 / 677 803 (2023) ; 87 936 / 643 905 (2025)', 'source': 'Insee (06/07/2026)', 'url': 'https://www.insee.fr/fr/statistiques/2381382'}, {'label': 'Part des étrangers dans la population', 'value': '8,2 % (2023)', 'source': 'Insee', 'url': 'https://insee.fr/fr/statistiques/3633212'}])
SET('retailleau','immigration',2.7,0.6,6.7,"Si la mesure passe : prestations réservées après cinq ans de séjour et de travail = étude de la même condition (Institut Montaigne 2024, 5 ans d'équivalent temps plein travaillé, 2,6 Md€), part des étrangers actualisée comme Le Pen (7,8 % → 8,2 %) : 2,7, comptée en entier en 2030 comme les aides réservées de Le Pen, Zemmour et Lisnard. Autres lignes du plan (famille, étudiants, asile, titres, hébergement, MNA : 5,7 Md€ en 2032) : économies sans chiffrage indépendant reconnu sur le site (bases OID), listées « non comptées » comme les lignes du RN sans chiffrage. Borne basse : Montaigne bas (0,6) ; borne haute : + ces lignes à 70 % (4,0)",method='médiane',inputs=[{'label': 'Condition publiée', 'value': 'cinq ans de séjour régulier et de travail', 'source': 'Bruno Retailleau 2027', 'url': 'https://www.avecretailleau.fr/projet/mesure/conditionner-les-prestations-sociales-a-cinq-ans-de-sejour'}, {'label': 'Ligne du plan', 'value': '3,6 Md€ en 2032 (prestations) ; 10 Md€ au total en 2032', 'source': 'Fiches presse du 12/10/2026, fiche 9', 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}, {'label': 'RSA et prestations de solidarité après 5 ans de travail', 'value': '2,6 Md€ (0,6 à 3,0) ; part des étrangers 7,8 % (2022)', 'source': 'Institut Montaigne (2024)', 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/reserver-le-benefice-du-rsa-et-des-prestations-de-solidarites-aux-etrangers-ayant-au-moins-5-ans-dequivalent-temps-plein-travaille-en-france/'}, {'label': 'Part des étrangers dans la population', 'value': '8,2 % (2023)', 'source': 'Insee', 'url': 'https://insee.fr/fr/statistiques/3633212'}],note="Le plan est un niveau annuel en 2032, pas un cumul. À trancher : statut des estimations de l'OID comme chiffrage indépendant (non utilisé pour les autres candidats). Asile hors des frontières : Montaigne 2024 chiffre « Réformer la politique de l'asile » du RN à 1,2 Md€ ; si les deux mesures sont jugées du même type, la même valeur s'appliquerait (non vérifié).")
# SMIC : même lecture de l'étude iFRAP chez Mélenchon et Glucksmann
IFRAP_SMIC={"source":"iFRAP (SMIC à 1 600 € net)","year":2024,"value":"+32,5 Md€ d'allègements de cotisations (coût brut, avant recettes induites) ; +36,5 Md€ de coût du travail pour les entreprises ; ≈ 235 000 à 240 000 emplois détruits à un an","low_md":None,"high_md":None,"url":"https://www.ifrap.org/emploi-et-politiques-sociales/laugmentation-du-smic-1-600-euros-detruirait-240-000-emplois"}
for cid in ('melenchon','glucksmann'):
    m=M(cid,'smic'); m['estimates']=[e for e in m['estimates'] if not e['source'].startswith('iFRAP')]+[IFRAP_SMIC]; m['consensus']='concordant'; m['claude']['method']='ascendant'
SET('melenchon','point_indice',-24.0,-24.0,-17,'+1 % de la valeur du point = 2,4 Md€ par an (Gouvernement, juillet 2026) ; +10 % (publié, immédiat) ≈ −24,0 Md€ ; borne haute : chiffre du camp (17) ; repères plus anciens : Montaigne 2024 (20), OFCE 2024 (23), Cour des comptes 2022 (20,7)',method='ascendant',inputs=[{'label': 'Coût de +1 % du point', 'value': '2,4 Md€ par an', 'source': "Cabinet du ministre de l'Action et des Comptes publics, cité par Acteurs publics (8/07/2026)", 'url': 'https://acteurspublics.fr/articles/rendez-vous-salarial-dans-la-fonction-publique-le-ministre-david-amiel-ecarte-la-hausse-du-point-dindice-et-mise-sur-des-mesures-ciblees/'}, {'label': 'Coût de +1 % (2022)', 'value': '2,07 Md€', 'source': 'Cour des comptes (Acteurs publics)', 'url': 'https://acteurspublics.fr/articles/1-2-ou-3-de-hausse-du-point-dindice-quel-impact-sur-les-finances-publiques'}],note='Coût brut pour les employeurs publics, comme les hausses des enseignants des autres candidats. Le camp chiffre +10 % à 17 Md€, soit ≈ +7 % au coût de 2026.')
SET('melenchon','af-apl',-2.9,-3.2,-2.6,'APL +10 % : 1,54 Md€ (Institut Montaigne 2024) + allocations familiales +10 % : 13,80 Md€ (Cnaf, 2025) × 10 % = 1,38 → −2,9 ; bornes ±0,3 comme avant',inputs=[i for i in M('melenchon','af-apl')['claude']['inputs'] if '839' not in (i.get('source','')+i.get('url',''))]+[{'label':'Allocations familiales versées en 2025 (tous régimes)','value':'13,80 Md€','source':'Cnaf, états financiers combinés 2025 de la branche Famille','url':'https://www.caf.fr/sites/default/files/medias/cnaf/Professionnels/Nous_connaitre/textes_de_reference/etats_financiers/2025/%C3%89tats%20financiers%20combin%C3%A9s%202025%20de%20la%20branche%20Famille%20-%207avril2026.pdf'}])
SET('lisnard','succession',-10.4,-16.0,-10.4,'Droits de succession 2024 exécutés : 16,0 Md€ (Voies et moyens) ; ligne directe ≈ 65 % (Cour des comptes 2024) → 16,0 × 65 % ≈ −10,4 ; borne basse −16,0 (suppression totale, base de Zemmour)',inputs=[{'label':'Droits de succession exécutés en 2024 (ligne 1706)','value':'16,0 Md€ ; donations 4,9 Md€','source':'Évaluation des voies et moyens, tome I, PLF 2026','url':'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1087930/file/PLF%202026%20-%20V%26M%20TI%20-%20Evaluations%20des%20recettes.pdf'}]+[i for i in M('lisnard','succession')['claude']['inputs'] if '1706' not in i.get('label','')])
SET('zemmour','succession',-16.0,-20.9,-16.0,'Droits de succession 2024 : 16,0 Md€ ; 20,9 si les donations (4,9) sont aussi supprimées',inputs=[{'label':'Droits de succession exécutés en 2024 (ligne 1706)','value':'16,0 Md€ ; donations 4,9 Md€','source':'Évaluation des voies et moyens, tome I, PLF 2026','url':'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1087930/file/PLF%202026%20-%20V%26M%20TI%20-%20Evaluations%20des%20recettes.pdf'}]+[i for i in M('zemmour','succession')['claude']['inputs'] if '1706' not in i.get('label','')])
assert M('zemmour','succession').get('a_confirmer')
# Retailleau : le plan du 12/10/2026 donne des niveaux annuels en 2032, pas des cumuls
SET('retailleau','retraites',1.8,0,8.4,'Lecture corrigée : 12 Md€ = niveau de 2032, pas un cumul. Sans calendrier publié ni chiffrage indépendant du dispositif 63/65 avec décote, même lecture que Philippe, Lisnard et Zemmour : en 2030 seule compte la fin de la suspension de la réforme de 2023 (+1,8) ; borne haute : chiffre du camp à 70 % en 2030 (12 × 0,7 = 8,4) ; borne basse 0 (départ possible dès 63 ans, avant 64)',note="À trancher : le départ à 63 ans avec décote peut avoir un effet dès 2028 (décote sur les nouveaux retraités), dans un sens ou dans l'autre selon les générations ; seul un chiffrage indépendant permettrait de dépasser la valeur commune.",inputs=M('retailleau','retraites')['claude'].get('inputs',[])+[{'label':'Mesures d\'âge (63/65 ans, carrières longues)','value':'12,0 Md€ en 2032 (niveau annuel)','source':'Fiches presse du camp (12/10/2026), fiche 6','url':'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}])
SET('retailleau','menages',-18.0,-18.0,-12.6,"Budget publié ligne à ligne (fiche 14 du plan, niveaux 2032) : cotisations salariales en moins dès le premier euro −15 + relais de MaPrimeRénov' et TVA sur les certificats d'économies d'énergie −3 = −18 ; comptée en entier en 2030 comme les cotisations patronales du même plan (baisse d'impôt sans calendrier par mesure, règle commune) ; borne haute : 70 % en 2030 (−12,6). La ligne « familles et transmission » (3) est couverte par les fiches revenu familial et transmission",method='camp',nc=False,proposal="Baisser les cotisations salariales dès le premier euro (15 Md€), financer un relais de MaPrimeRénov' et supprimer la TVA liée aux certificats d'économies d'énergie (3 Md€).",inputs=[{'label': 'Ménages : 21 Md€ en 2032', 'value': "15 cotisations salariales ; 3 familles et transmission ; 3 relais MaPrimeRénov' et TVA sur les CEE", 'source': 'Fiches presse du 12/10/2026, fiche 14', 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}],note="Seul chiffrage : celui du camp. Si l'on retenait la trajectoire du plan (70 % en 2030), la même lecture vaudrait pour les cotisations patronales : −12,6 et −10,5.")
M('retailleau','menages')['claude'].pop('nc',None)
ADD('retailleau',{'id': 'seuil_zero_cotisation', 'theme': 'travail', 'title': 'Seuil « zéro cotisation » au-delà de 1 623 heures', 'proposal': 'Exonérer de toutes les cotisations sociales les heures travaillées au-delà de 1 623 heures par an.', 'claimed': '4,3 Md€ rendus aux entreprises sur les heures déjà réalisées ; « autofinancé » selon le camp', 'claimed_md': -4.3, 'estimates': [], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': 'Par la loi de financement de la Sécurité sociale ; autofinancement par des heures nouvelles non démontré.', 'claude': {'id': 'seuil_zero_cotisation', 'central': -4.3, 'low': -6.5, 'high': -2.2, 'method': 'camp', 'formula': 'Coût statique annoncé par le camp sur les heures supplémentaires existantes (4,3 Md€ rendus aux entreprises) ; autofinancement par les heures nouvelles non compté (effet de comportement non documenté) ; ±50 %', 'inputs': [{'label': 'Coût statique', 'value': '4,3 Md€ « aux entreprises sur les heures supplémentaires déjà réalisées »', 'source': 'Livret « Le travail gagnant »', 'url': 'https://www.avecretailleau.fr/api/media/file/Livret_Travail.pdf'}, {'label': 'Seuil zéro cotisation', 'value': '10 Md€ en 2032, « autofinancé » selon le camp', 'source': 'Fiches presse du 12/10/2026', 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}], 'note': "Pas d'effet de comportement compté (règle commune), comme les heures sup désocialisées de Philippe."}})
# fraude (S076) : recette comptée avec un chiffrage indépendant, le CAE (Focus n° 147, 8/10/2026), selon le champ de chaque mesure, plafonnée au chiffre du camp
CAE_IN={"label":"Leviers de lutte contre la fraude","value":"impôts des particuliers hors TVA 2,8 ; TVA 0,5 ; cotisations 0,36 ; prestations hors assurance maladie 0,25 ; assurance maladie 0,23 : 4,1 Md€/an","source":"CAE, Focus n° 147 (8/10/2026)","url":"https://cae-eco.fr/static/pdf/Focus_147_Synthese_Fipu_261008.pdf"}
CDC_IN={"label":"Rendement du contrôle fiscal","value":"≈ 1,1 M€ recouvré par agent en 2024 (moyenne ; 11,4 Md€ recouvrés)","source":"Cour des comptes (16/12/2025)","url":"https://www.ccomptes.fr/sites/default/files/2025-12/20251216-Lutte-contre-la-fraude-fiscale.pdf"}
SET('le-pen','fraude',1.0,0.5,1.0,"Leviers du CAE dans le champ de la mesure : TVA 0,5 + prestations hors assurance maladie 0,25 + assurance maladie 0,23 ≈ +1,0 Md€ ; fraude aux marchés publics hors du champ du CAE, non comptée (chiffre du camp : 23,8 Md€ en 2031)",method='médiane',inputs=[CAE_IN,CDC_IN]+[i for i in M('le-pen','fraude')['claude'].get('inputs',[]) if 'CAE' not in i.get('source','')])
SET('retailleau','fraude',4.1,2.0,4.1,"Plan du camp : 9 Md€ par an en 2032 (fraude fiscale et aux aides 5, fraude sociale 4), soit 6,3 à 70 % en 2030 ; champ fiscal et social : tous les leviers du CAE, 4,1 Md€ (plafond) ; borne basse : moitié",method='médiane',inputs=[CAE_IN,CDC_IN,{"label":"Fraudes (fiches 5 et 10 du plan)","value":"9 Md€ en 2032","source":"Fiches presse du camp (12/10/2026)","url":"https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf"}])
k=M('melenchon','fraude')['claude']; k['formula']="Leviers fiscaux du CAE (impôts des particuliers 2,8 + TVA 0,5 = 3,3 Md€) plafonnés au chiffre du camp : +2,0 Md€"; k['inputs']=[CAE_IN,CDC_IN]+[i for i in k.get('inputs',[]) if 'CAE' not in i.get('source','')]
t=C['zemmour']['claude_total']; assert 'fraude 2 à 3, ' in t['missing']; t['missing']=t['missing'].replace('fraude 2 à 3, ',"fraude 2 à 3 (champ non publié : leviers du CAE impossibles à rapporter à la mesure), ")
ADD('lisnard',{'id': 'abattement_pensions', 'theme': 'fiscalite', 'title': "Fin de l'abattement de 10 % sur les pensions", 'proposal': "Supprimer l'abattement fiscal de 10 % sur les pensions de retraite.", 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': 'Par la loi de finances.', 'claude': {'id': 'abattement_pensions', 'central': 4.7, 'low': 3.6, 'high': 5.3, 'method': 'ascendant', 'formula': "Paramètre publié (suppression totale) × coût officiel de l'abattement : 4 665 M€ prévus en 2026 (dépense fiscale 120401, y compris une petite part de pensions alimentaires) ≈ +4,7 Md€ ; borne basse : si l'article 3 du PLF 2027 est voté (−1,1 Md€ à partir de 2029) : 3,6 ; borne haute : prévision 2025 (5,3)", 'inputs': [{'label': 'Proposition du candidat', 'value': "suppression de l'abattement de 10 % des retraités", 'source': 'Capital (28/10/2026), article original', 'url': 'https://www.capital.fr/votre-retraite/votre-retraite-depasse-2-200-euros-david-lisnard-propose-de-la-geler-1531322'}, {'label': "Coût de l'abattement (120401)", 'value': '4 803 M€ (2024), 5 322 (2025), 4 665 (2026)', 'source': 'Évaluation des voies et moyens, tome II, PLF 2026', 'url': 'https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087933/file/Voies_et_moyens_Tome_2_2026.pdf'}, {'label': 'Plafond à 3 000 € (PLF 2027, art. 3, non voté)', 'value': '+1,4 Md€ (2027), +1,8 (2028), +1,1 à partir de 2029', 'source': 'PLF 2027, évaluations préalables', 'url': 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128179/file/PLF%202027%20-%20Evaluations%20pr%C3%A9alables.pdf'}], 'note': "Proposition citée entre guillemets par Capital (28/10/2026) ; émission d'origine (Europe 1 / CNEWS, 27/10) à retrouver. Le projet de loi de finances pour 2027 plafonne déjà cet abattement (non voté) : s'il est voté, la situation de départ change pour tous."}})
sl=C['lisnard']['sim']; sl.update(gel_pct=1.8, gel_min=2200, gel_status=['retraite'], gel_note="Pensions au-dessus de 2 200 € par mois non revalorisées pendant un an (inflation prévue 1,8 % ; durée non publiée, seuil supposé en net)")
sl['retraites_actuels']="Pensions au-dessus de 2 200 € gelées (durée non publiée) ; abattement fiscal de 10 % sur les pensions supprimé : impôt en hausse pour les retraités imposables (non calculé ici). Minimum vieillesse annoncé à 1 000 €/mois (il est déjà de 1 043,59 € en 2026)."
# Retailleau : cotisations salariales en moins (15 Md€), réparties au prorata des salaires comme la baisse de CSG de Glucksmann
C['retailleau']['sim']['salaire_net']={"gain_mensuel":round(15e9/SQ['salaries']/12,1),"ref":SQ.get('salaire_moyen',2733),"prorata":True,"sans_plafond":True,"public":"salariés","note":"Cotisations salariales en moins « dès le premier euro » (15 Md€) : réparties au prorata des salaires (barème non publié, notre hypothèse)"}
# sources : copie officielle du contre-budget RN, articles originaux de Capital, quotas carbone de l'Anah
URL2={"https://nicolasdragon.com/wp-content/uploads/2026/10/grn-contre-budget-2027-dossier.pdf":"https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf",
 "https://fr.finance.yahoo.com/actualites/salaires-enseignants-rapha%C3%ABl-glucksmann-assure-184327007.html":"https://www.capital.fr/votre-carriere/salaires-des-enseignants-raphael-glucksmann-assure-vouloir-les-augmenter-d-au-moins-10-pour-tous-1529686",
 "https://fr.finance.yahoo.com/actualites/retraite-d%C3%A9passe-2-200-euros-074829095.html":"https://www.capital.fr/votre-retraite/votre-retraite-depasse-2-200-euros-david-lisnard-propose-de-la-geler-1531322",
 "https://fr.finance.yahoo.com/actualites/sarah-knafo-veut-toujours-supprimer-095021680.html":"https://www.capital.fr/economie-politique/sarah-knafo-veut-toujours-supprimer-des-postes-de-fonctionnaires-mais-pas-dans-l-hopital-la-police-ou-la-gendarmerie-1531010",
 "https://www.shango.media/capital-bruno-retailleau-devoile-son-plan-de-197-milliards-deuros-deconomies-dici-2032-11939708":"https://www.capital.fr/economie-politique/bruno-retailleau-devoile-son-plan-de-197-milliards-deuros-deconomies-dici-2032-1530922"}
TXT2={"Capital (12/10/2026), copie shango.media (copie d'agrégateur ; original non retrouvé)":"Capital (12/10/2026)","Capital (12/10/2026), copie shango.media":"Capital (12/10/2026)","Capital (12/10/2026, copie shango.media)":"Capital (12/10/2026)",
 "Capital, 30/08/2026 (copie Yahoo Finance)":"Capital (30/08/2026)","Capital, copie Yahoo Finance (28/10/2026) ; article original de Capital non retrouvé":"Capital (28/10/2026)",
 "Groupe RN, contre-budget 2027 (annexe)":"Groupe RN, contre-budget 2027 (deputes-rn.fr)"}
def _fix(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,str): o[k]=URL2.get(v,TXT2.get(v,v)).replace("(copie sur shango.media, ","(")
            else: _fix(v)
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,str): o[i]=URL2.get(v,TXT2.get(v,v))
            else: _fix(v)
_fix(D['candidates'])
for cid,mid in (('zemmour','anah'),('retailleau','fin_maprimerenov')):
    for i in M(cid,mid)['claude'].get('inputs',[]):
        if 'Effy' in i.get('source',''): i.update(label="Quotas carbone affectés à l'Anah",value="plafond 2027 : 600 M€ (rendement prévisionnel 1,88 Md€, le reste au budget général)",source="Projet de loi de finances pour 2027, article 42, ligne 17",url="https://www.assemblee-nationale.fr/dyn/17/textes/l17b3210_projet-loi.pdf")
# Retailleau : textes alignés sur le plan (niveaux annuels 2032 ; heures au-delà de 1 623 h dans une fiche à part)
def _rp(cid,mid,key,a0,b0):
    o=M(cid,mid)['claude']; assert a0 in (o.get(key) or ''), (mid,key); o[key]=o[key].replace(a0,b0)
_rp('retailleau','cotisations','formula',"; elle comprend l'exonération patronale des heures sup, retirée de la mesure « production »","; le seuil « zéro cotisation » au-delà de 1 623 heures fait l'objet d'une fiche à part (−4,3)")
_rp('retailleau','cotisations','note'," Recoupe en partie l'exonération patronale des heures sup (≤ 2 Md€, déjà comptée).","")
_rp('retailleau','production','formula',"; l'exonération patronale des heures sup est comptée dans la baisse de 15 Md€ de cotisations patronales)","; heures au-delà de 1 623 heures exonérées : fiche à part)")
_rp('retailleau','travail','note',"Objectif du camp : 30 Md€ sur cinq ans pour le chômage et les prestations, soit ≈ 7 Md€ en 2030 selon la règle commune","Objectif du camp : 30 Md€ par an en 2032 pour le chômage et les prestations (chômage 14, compte social unique 10, IS 4, RIA 2), soit 21 Md€ en 2030 à 70 % ; seule la part chiffrable indépendamment est comptée (assurance chômage : fiche à part)")
t=C['retailleau']['claude_total']
for a0,b0 in (("formation professionnelle 6 Md€ (cumulés)","formation professionnelle 6 Md€ (niveaux annuels en 2032)"),("(3 Md€ cumulés, sans chiffrage indépendant)","(3 Md€ en 2032, sans chiffrage indépendant)")):
    assert a0 in t['missing']; t['missing']=t['missing'].replace(a0,b0)
t['missing']+=", autres lignes immigration du plan (famille, étudiants, asile, titres, hébergement, mineurs isolés : 5,7 Md€ en 2032, estimations de l'Observatoire de l'immigration sans chiffrage indépendant)"
C['retailleau']['total']['claimed']="197 Md€ d'économies par an en 2032 (66,5 % atteints en 2030 selon le camp), 51 Md€ de baisses d'impôts, ≈ 146 Md€ nets"
for c0 in D['candidates']:
    for m0 in c0['measures']:
        k0=m0.get('claude') or {}
        if 'Effy' in (k0.get('note') or ''): k0['note']=k0['note'].replace("La source « quotas carbone 600 M€ » est sectorielle (Effy) : à remplacer par le document budgétaire de l'Anah.","Quotas carbone : plafond de 600 M€ affectés à l'Anah (projet de loi de finances pour 2027, article 42).")
assert 'nicolasdragon' not in json.dumps(D['candidates']) and 'shango' not in json.dumps(D['candidates']) and 'Effy' not in json.dumps(D['candidates'])

# --- review 18 : simulateur, précisions restantes du second audit (29/10/2026) ; registre S068
tc=C['le-pen']['sim']['tva_courses']; tc['note']+=" ; les produits d'hygiène, taxés à 20 %, baisseraient davantage (non distingués ici)"
for cid,txt in (('glucksmann',"Leasing social : une voiture électrique à environ 100 €/mois pour un million de ménages modestes (conditions non publiées), non calculé ici."),
                ('attal',"Leasing social étendu aux voitures électriques d'occasion : paramètres non publiés, non calculé ici."),
                ('lisnard',"TVA unique, « par exemple » à 25 % (taux non tranché) : hausse possible des prix des produits aujourd'hui à 5,5 % ou 10 %, non calculée ici.")):
    sc=C[cid]['sim']; sc['tous']=(sc.get('tous') or [])+[txt]

# --- review 19 : sondages = moyenne des instituts, ordre des candidats selon cette moyenne (29/10/2026) ; registre S044, S004
from decimal import Decimal, ROUND_HALF_UP
from statistics import mean
SG=json.load(open('data/sondages.json'))
MOY={cid:mean(sum(i['scores'][cid])/2 for i in SG['instituts'] if cid in i['scores']) for cid in ORD}
for c0 in D['candidates']:
    c0['poll']=str(Decimal(str(MOY[c0['id']])).quantize(Decimal('0.1'),rounding=ROUND_HALF_UP)).replace('.',',')+' %'
ORD=sorted(ORD,key=lambda i:-MOY[i])
D['candidates'].sort(key=lambda c:ORD.index(c['id']))
D['sondages']={'regle':SG['_regle'],'date':SG['date'],'exclus':SG['exclus'],
               'couverture_partielle':any(len(i['scores']) != len(MOY) for i in SG['instituts']),
               'instituts':[{k:i[k] for k in ('institut','pour','terrain','url')} for i in SG['instituts']]}

# --- review 20 : lignes immigration reprises de l'Observatoire de l'immigration et de la démographie, recalculées avec les données officielles (29/10/2026) ; registre S087
# règle : un chiffrage repris par un candidat comme le sien compte comme chiffre de son camp ; une économie n'est comptée qu'avec un chiffrage indépendant ou un calcul sur données officielles, sans hypothèse de comportement propre à une note
SET('retailleau','immigration',3.9,1.6,7.6,"Si la mesure passe : (1) prestations réservées après cinq ans de séjour et de travail = étude de la même condition (Institut Montaigne 2024, 5 ans d'équivalent temps plein travaillé, 2,6 Md€), part des étrangers actualisée comme Le Pen (7,8 % → 8,2 %) : 2,7 ; (2) asile examiné hors des frontières = même mesure que Le Pen et Lisnard (demande déposée hors du territoire), même valeur : 1,2 (Institut Montaigne 2024) ; total 3,9, compté en entier en 2030 comme chez Le Pen. Autres lignes de la fiche 9 (immigration familiale, preuve de ressources des étudiants, titres, hébergement, mineurs non accompagnés, soins des demandeurs d'asile, contentieux) : estimations de l'Observatoire de l'immigration et de la démographie refaites à partir des données officielles qu'il cite ; elles dépendent d'hypothèses propres à sa note (baisse des flux, coût net par personne) ou d'un paramètre non publié : non comptées. Droits différenciés des étudiants et AME : fiches à part. Borne basse 1,6 (0,6 + 1,0, bas des études Montaigne) ; borne haute 7,6 = montant du camp hors AME en niveau 2030 (prestations 3,6 en entier + autres lignes 5,7 × 70 %), même règle que la borne haute de Le Pen (montant du RN hors AME)",proposal='Référendum, fin du droit du sol, regroupement familial réduit, aides sociales après cinq ans de séjour régulier et de travail, asile examiné hors des frontières.',obstacle="Chemin : révision de la Constitution par l'article 89 (vote identique de l'Assemblée et du Sénat, puis référendum) ; l'article 11 ne le permet pas en l'état. Asile hors des frontières : aussi le droit de l'Union et le principe de non-refoulement (Convention de Genève).",note="Le plan est un niveau annuel en 2032. Statut de l'OID tranché (S087) : ses estimations ne sont pas reprises telles quelles. Asile : la note de l'OID (0,93 Md€ la 5e année) suppose une baisse de moitié des demandes ; le site retient la valeur déjà appliquée à la même mesure chez Le Pen (et Lisnard). La note de l'OID chiffre aussi à 2,9 Md€ par an les dépenses supplémentaires (contrôles, éloignements) nécessaires à ses économies (6,9 Md€ nets) ; la fiche 9 n'a pas de ligne de dépense correspondante (sans effet sur les montants comptés ici). Valeur de l'asile non actualisée, comme chez Le Pen (crédits de l'action 02 : 1 379,6 M€ en CP au PLF 2026).",inputs=[{'label': 'Condition publiée', 'value': 'cinq ans de séjour régulier et de travail', 'source': 'Bruno Retailleau 2027', 'url': 'https://www.avecretailleau.fr/projet/mesure/conditionner-les-prestations-sociales-a-cinq-ans-de-sejour'}, {'label': 'Fiche 9 du plan (niveaux 2032)', 'value': 'prestations 3,6 ; famille 1,5 ; étudiants 1,5 ; asile 0,9 ; AME 0,7 ; titres 0,5 ; hébergement 0,5 ; MNA, soins, contentieux 0,8 ; total 10', 'source': 'Fiches presse du 12/10/2026', 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}, {'label': 'RSA et prestations de solidarité après 5 ans de travail', 'value': '2,6 Md€ (0,6 à 3,0) ; part des étrangers 7,8 % (2022)', 'source': 'Institut Montaigne (2024)', 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/reserver-le-benefice-du-rsa-et-des-prestations-de-solidarites-aux-etrangers-ayant-au-moins-5-ans-dequivalent-temps-plein-travaille-en-france/'}, {'label': 'Part des étrangers dans la population', 'value': '8,2 % (2023)', 'source': 'Insee', 'url': 'https://insee.fr/fr/statistiques/3633212'}, {'label': 'Même mesure chez Le Pen (2022)', 'value': "« les demandes d'asile seront faites depuis les ambassades de France à l'étranger » ; économie 1,6 Md€ (1 à 2,5) : crédits de l'asile (≈ 1,2 Md€) + coût des déboutés restés (≈ 1 Md€, Cour des comptes) − 0,6 Md€ pour l'accueil dans des pays tiers", 'source': 'Institut Montaigne (présidentielle 2022)', 'url': 'https://www.institutmontaigne.org/presidentielle-2022/marine-le-pen/reformer-la-politique-de-lasile-et-mettre-fin-a-laccueil-des-mineurs-non-accompagnes'}, {'label': 'Valeur retenue chez Le Pen', 'value': "« Réformer la politique de l'asile : 1,2 Md€ »", 'source': 'Institut Montaigne, Législatives 2024, synthèse RN', 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/synthese'}, {'label': "Crédits de l'action 02 « Garantie de l'exercice du droit d'asile » (hébergement des demandeurs d'asile et des réfugiés, allocation, Ofpra)", 'value': '1 379,6 M€ en CP (PLF 2026)', 'source': 'Projet annuel de performances 2026, mission Immigration, asile et intégration', 'url': 'https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087981/file/PAP2026_BG_Immigration_asile_integration_IA.pdf'}])
ADD('retailleau',{'id': 'etudiants_etrangers', 'theme': 'immigration', 'title': "Droits d'inscription différenciés pour tous les étudiants hors UE", 'proposal': "Soumettre tous les étudiants extracommunautaires aux droits d'inscription différenciés (2 902 € en licence, 3 950 € en master) et à une preuve de ressources.", 'claimed': "1,5 Md€ en 2032 (base citée : Observatoire de l'immigration, 2,25 Md€)", 'claimed_md': 1.5, 'estimates': [{'source': "Plan du candidat (base : Observatoire de l'immigration)", 'year': 2026, 'value': '1,5 Md€ en 2032', 'low_md': 1.5, 'high_md': 1.5, 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par décret ; le décret du 19 mai 2026 en applique déjà l'essentiel (80 % des étudiants concernés au moins à partir de 2028).", 'claude': {'id': 'etudiants_etrangers', 'central': 0.07, 'low': 0.0, 'high': 0.09, 'method': 'ascendant', 'formula': 'Droit en vigueur en 2030 : exonérations individuelles plafonnées à 20 % des étudiants concernés (décret du 19 mai 2026). La mesure les supprime : 20 % × 111 400 étudiants dans le périmètre (2024-2025) ≈ 22 300 × écart moyen 3 184 € (licence 2 902 − 178 = 2 724 € ; master 3 950 − 255 = 3 695 € ; pondéré par 57 800 / 51 400 / 2 300 inscrits) ≈ 71 M€ ≈ +0,07 Md€, en entier en 2030 ; borne haute 0,09 (plafond rapporté aux 139 200 étudiants potentiellement concernés) ; borne basse 0 (exonérations seulement partielles ou départs). Preuve de ressources : non comptée (aucun effet sans hypothèse de départs)', 'inputs': [{'label': 'Étudiants dans le périmètre des droits différenciés (2024-2025)', 'value': "111 400 (licence 57 800, master 51 400, autres 2 300) ; 11 100 au tarif plein ; exonérations d'établissement : 78 700 partielles, 2 700 totales ; 139 200 potentiellement concernés", 'source': 'SIES, Note flash n° 01, janvier 2026', 'url': 'https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2026-01/nf-sies-2026-01-39184.pdf'}, {'label': 'Plafond des exonérations individuelles', 'value': '30 % (2026-2027), 25 % (2027-2028), 20 % à partir de la rentrée 2028 ; exonérations de plein droit hors plafond', 'source': 'Réponse du ministère à la question écrite n° 16657 (JO 13/10/2026)', 'url': 'https://questions.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE16657.pdf'}, {'label': 'Montants 2026-2027', 'value': '2 902 € (licence) et 3 950 € (master), contre 178 € et 255 €', 'source': 'Service-public.fr, 26/05/2026', 'url': 'https://www.service-public.gouv.fr/particuliers/actualites/A18927'}, {'label': 'Ligne du plan', 'value': '1,5 Md€ en 2032', 'source': 'Fiches presse du 12/10/2026, fiche 9', 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}], 'note': "La note de l'OID part de 2023, avant ce décret. Le chiffre du camp (1,5) repose sur des hypothèses propres à cette note (moins d'étudiants, coût évité par étudiant) ; non repris."}})
ADD('lisnard',{'id': 'asile', 'theme': 'immigration', 'title': "Demandes d'asile dans les consulats", 'proposal': "Traiter les demandes d'asile dans les consulats français à l'étranger.", 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [{'source': 'Institut Montaigne (même mesure, programme RN)', 'year': 2024, 'value': "Réformer la politique de l'asile : 1,2 Md€", 'low_md': 1.2, 'high_md': 1.2, 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/synthese'}], 'consensus': 'isolé', 'verdict': 'bloque', 'obstacle': "Chemin : révision de la Constitution (le droit d'asile y est reconnu) par l'article 89, renégociation du droit de l'Union ; principe de non-refoulement (Convention de Genève).", 'claude': {'id': 'asile', 'central': 1.2, 'low': 1.0, 'high': 2.5, 'method': 'médiane', 'formula': "Si la mesure passe : même mesure que Le Pen (demandes déposées depuis les ambassades et consulats) et Retailleau (asile examiné hors des frontières), même valeur : 1,2 Md€ (Institut Montaigne 2024, « Réformer la politique de l'asile ») ; bornes de l'étude 2022 sur la même mesure (1 à 2,5 Md€ : crédits de l'asile + coût des déboutés restés − 0,6 Md€ d'accueil dans des pays tiers)", 'inputs': [{'label': 'Même mesure chez Le Pen (2022)', 'value': "« les demandes d'asile seront faites depuis les ambassades de France à l'étranger » ; économie 1,6 Md€ (1 à 2,5) : crédits de l'asile (≈ 1,2 Md€) + coût des déboutés restés (≈ 1 Md€, Cour des comptes) − 0,6 Md€ pour l'accueil dans des pays tiers", 'source': 'Institut Montaigne (présidentielle 2022)', 'url': 'https://www.institutmontaigne.org/presidentielle-2022/marine-le-pen/reformer-la-politique-de-lasile-et-mettre-fin-a-laccueil-des-mineurs-non-accompagnes'}, {'label': 'Valeur retenue chez Le Pen', 'value': "« Réformer la politique de l'asile : 1,2 Md€ »", 'source': 'Institut Montaigne, Législatives 2024, synthèse RN', 'url': 'https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/synthese'}, {'label': "Crédits de l'action 02 « Garantie de l'exercice du droit d'asile » (hébergement des demandeurs d'asile et des réfugiés, allocation, Ofpra)", 'value': '1 379,6 M€ en CP (PLF 2026)', 'source': 'Projet annuel de performances 2026, mission Immigration, asile et intégration', 'url': 'https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087981/file/PAP2026_BG_Immigration_asile_integration_IA.pdf'}], 'note': 'Même traitement que Le Pen et Retailleau : compté « si la révision passe » ; sans effet sur le total « si les révisions sont bloquées ».'}})
t=C['retailleau']['claude_total']; assert "autres lignes immigration du plan (famille, étudiants, asile, titres, hébergement, mineurs isolés : 5,7 Md€ en 2032, estimations de l'Observatoire de l'immigration sans chiffrage indépendant)" in t['missing']
t['missing']=t['missing'].replace("autres lignes immigration du plan (famille, étudiants, asile, titres, hébergement, mineurs isolés : 5,7 Md€ en 2032, estimations de l'Observatoire de l'immigration sans chiffrage indépendant)","autres lignes immigration du plan, reprises de l'Observatoire de l'immigration et de la démographie et que les données officielles ne permettent pas de refaire sans ses hypothèses (niveaux 2032) : immigration familiale 1,5, étudiants au-delà des droits différenciés (preuve de ressources) 1,4, titres au coût complet 0,5, hébergement d'urgence fermé aux personnes sous OQTF 0,5, mineurs non accompagnés, soins des demandeurs d'asile et contentieux 0,8")
t=C['le-pen']['claude_total']; t['missing']+=", lignes immigration du contre-budget sans chiffrage indépendant ni paramètre suffisant (chiffres du camp pour 2027) : suppression du visa pour soins 1, hausse des frais de scolarité des étudiants étrangers 1,1 (montant des droits non publié), effets indirects sur la sécurité 0,5, départ des étrangers sans emploi 0,1, timbre sur les visas touristiques 0,1 ; taxe de 1 000 € par an à l'embauche d'un salarié extra-européen 1 et taxe de 14 % sur les transferts d'argent vers les pays tiers 1,9 (à l'étude)"
t=C['zemmour']['claude_total']; assert 'étudiants étrangers 4' in t['missing']
t['missing']=t['missing'].replace('étudiants étrangers 4','fin de la gratuité des études pour les étudiants étrangers 4 (montant des droits non publié)')+", lignes immigration de moins de 1 Md€ : visas plus chers 0,7, hébergement d'urgence fermé aux étrangers en situation irrégulière 0,7, aide juridictionnelle réservée aux Français 0,1"

# --- review 22 : objectifs de dépense publiés en niveau (% du PIB) comptés pour l'écart avec le droit en vigueur en 2030 (29/10/2026) ; registre S085
# règle : niveau daté → écart en 2030 avec la trajectoire du droit en vigueur (loi de programmation, sinon part du PIB constante) ; fin de mandat ou sans date → 70 % ; PIB 2030 du PLF 2027 en euros 2026 ; définition ambiguë → milieu de la fourchette
SET('melenchon','recherche',-12.3,-14.5,-10.1,'Objectif : dépense de R&D du secteur public à 1,5 % du PIB en 2032. Droit en vigueur en 2030 : niveau 2023 (SIES : 0,736 % du PIB exécutés, 20,85 Md€ ; 0,935 % financés, 26,5 Md€) + marches de la loi de programmation de la recherche de 2023 à 2030 (+3,80 Md€, soit 0,112 point du PIB 2030), le reste suivant le PIB → 0,848 % (exécution) ou 1,047 % (financement). Écart : 0,652 ou 0,453 point ; objectif fixé à 2032 → 70 % en 2030 (règle commune) : 0,457 ou 0,317 point × 3 187 Md€ (PIB 2030 en euros 2026) = −14,5 (exécution) ou −10,1 (financement) ; valeur centrale : milieu, −12,3 (en euros courants de 2030 : −13,2, de −15,5 à −10,8).',method='ascendant',inputs=[{'label': 'Objectif publié', 'value': '« au moins 3 % du PIB, dont 1,5 % pour le secteur public en 2032 »', 'source': 'LFI, plan ESR (26/10/2026)', 'url': 'https://melenchon2027.fr/programme/plans-thematiques/esr/'}, {'label': 'R&D des administrations en 2023', 'value': 'Exécutée (DIRDA) : 20,9 Md€, 0,74 % du PIB ; financée (DNRDA) : 26,5 Md€, 0,94 % du PIB ; DIRDA 2024 estimée à 21,6 Md€', 'source': "SIES, Note d'information 25.12 (novembre 2025)", 'url': 'https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2025-11/ni-sies-2025-12-38272.pdf'}, {'label': 'Trajectoire de la loi de programmation de la recherche', 'value': '+1 306 M€ en 2023 et +5 105 M€ en 2030 (programmes 172, 193, 150, écart à la LFI 2020) ; objectif non programmé : R&D des administrations « à au moins 1 % du produit intérieur brut annuel »', 'source': 'Loi n° 2020-1674, art. 1er et 2 (Légifrance)', 'url': 'https://www.legifrance.gouv.fr/loda/id/JORFTEXT000042738027'}, {'label': 'PIB 2023', 'value': '2 833,8 Md€', 'source': 'Insee, tableau 1.101', 'url': 'https://www.insee.fr/fr/statistiques/fichier/8988797/T_1101_1103_fr.xlsx'}, {'label': 'PIB 2030', 'value': '3 399 Md€ courants, 3 187 Md€ en euros 2026', 'source': 'Scénario du Gouvernement (PLF 2027), avis HCFP 2026-5', 'url': 'https://www.hcfp.fr/sites/default/files/2026-10/Avis%20HCFP%202026-5%20-%20PLF-PLFSS%202027.pdf'}, {'label': 'Coût par étudiant et recherche universitaire', 'value': "« intégration des dépenses liées à la recherche universitaire » dans le coût moyen d'un étudiant", 'source': "SIES, Note d'information 21.05", 'url': 'https://www.enseignementsup-recherche.gouv.fr/sites/default/files/imported_files/documents/NI202185-_DIE-ESup.num_1407847.pdf'}],note="Fourchette = définition non publiée de « secteur public » : dépense exécutée par les administrations (borne basse) ou financée par elles (borne haute). Trajectoire du droit en vigueur prise sur les crédits programmés de la LPR, non sur son objectif non financé de 1 % (le même principe que la LPM, dont l'objectif de 2,5 % est financé par sa trajectoire). Si la part hors LPR de la R&D publique restait constante en euros au lieu de suivre le PIB : −17,3 (exécution). Le crédit d'impôt recherche (dépense fiscale) n'entre pas dans ces agrégats. Non compté à part : gratuité de la licence au doctorat et fin de la CVEC, repas à 1 € au CROUS, 30 000 logements étudiants par an (coûts unitaires non vérifiés) → liste « non compté ». À reprendre avec le programme du 6/11 (S001/S037). Recoupement possible, non chiffré, avec la hausse du point d'indice (salaires des chercheurs publics) et les places à l'université.",obstacle="Par la loi de finances ; trajectoire 2027-2032 non publiée.")
M('melenchon','recherche')['claude'].pop('nc',None)
ADD('melenchon',{'id': 'culture', 'theme': 'depense', 'title': 'Culture à 1 % du PIB', 'proposal': "Porter le budget public consacré à l'art, à la culture et à la création à 1 % du PIB ; arrêter les coupes budgétaires dans la culture.", 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [{'source': 'Institut Montaigne', 'year': 2022, 'value': '≈ 3 Md€ pour passer de 0,9 % à 1 % du PIB', 'low_md': -3, 'high_md': -3, 'url': 'https://www.institutmontaigne.org/presidentielle-2022/jean-luc-melenchon/porter-le-budget-consacre-a-lart-a-la-culture-et-a-la-creation-a-1-du-pib-par-an/'}], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Par la loi de finances ; échéance non publiée.', 'claude': {'id': 'culture', 'central': -2.1, 'low': -4.2, 'high': -2.1, 'method': 'ascendant', 'formula': "Dépense publique de culture (Insee, fonctions 08.2 « services culturels » + 08.3 « radiodiffusion, télévision, édition », toutes administrations) : 18,96 + 7,56 = 26,5 Md€ en 2024, soit 0,904 % du PIB (2 935,2 Md€) — même périmètre que l'Institut Montaigne (État, collectivités, taxes affectées, audiovisuel public : 23,5 Md€, 0,9 % du PIB en 2022). Pas de loi de programmation : droit en vigueur = part du PIB constante. Écart à 1 % : 0,096 point ; échéance non publiée → fin du mandat, 70 % en 2030 : 0,067 point × 3 187 Md€ = −2,1. Borne basse : dépenses gelées en valeur après 2026 (PLF 2027 : ministères hors défense maintenus en valeur) → 0,811 % du PIB en 2030, −4,2.", 'inputs': [{'label': 'Objectif redit en 2026', 'value': '« 1 % du PIB » de la France à la culture', 'source': 'AFP, 10/07/2026 (Sceneweb ; CNews)', 'url': 'https://sceneweb.fr/avignon-melenchon-promet-la-fin-des-coupes-budgetaires-dans-la-culture/'}, {'label': 'Dépense publique de culture 2024', 'value': '08.2 services culturels 18,963 Md€ ; 08.3 radiodiffusion, télévision, édition 7,560 Md€ (toutes administrations)', 'source': 'Insee, dépenses des administrations publiques par fonction, tableau 3.301 (base 2020)', 'url': 'https://www.insee.fr/fr/statistiques/fichier/8574707/T_3301.xlsx'}, {'label': 'PIB 2024', 'value': '2 935,2 Md€', 'source': 'Insee, tableau 1.101', 'url': 'https://www.insee.fr/fr/statistiques/fichier/8988797/T_1101_1103_fr.xlsx'}, {'label': 'Chiffrage indépendant (2022)', 'value': "Hausse de l'ordre de 3 Md€ à l'horizon 2027 pour passer de 0,9 % à 1 % du PIB ; 1,7 Md€ selon le camp", 'source': 'Institut Montaigne, présidentielle 2022', 'url': 'https://www.institutmontaigne.org/presidentielle-2022/jean-luc-melenchon/porter-le-budget-consacre-a-lart-a-la-culture-et-a-la-creation-a-1-du-pib-par-an/'}, {'label': 'PIB 2030', 'value': '3 187 Md€ en euros 2026', 'source': 'Scénario du Gouvernement (PLF 2027), avis HCFP 2026-5', 'url': 'https://www.hcfp.fr/sites/default/files/2026-10/Avis%20HCFP%202026-5%20-%20PLF-PLFSS%202027.pdf'}], 'note': "Recoupement : l'écart complet (0,096 point × 3 187 = 3,1 Md€) correspond au chiffrage de l'Institut Montaigne de 2022 (≈ 3 Md€). Périmètre non publié en 2026 : avec les seuls « services culturels » (0,646 % du PIB en 2024), −7,9 ; avec tous les loisirs et le sport (1,47 %), l'objectif serait déjà atteint (lecture écartée : la mesure vise « l'art, la culture et la création »). À revoir avec le programme du 6/11."}})
ADD('melenchon',{'id': 'aide_developpement', 'theme': 'europe', 'title': 'Aide au développement à 0,7 % du RNB', 'proposal': "Porter l'aide publique au développement à 0,7 % du revenu national brut.", 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Par la loi de finances ; échéance non publiée.', 'claude': {'id': 'aide_developpement', 'central': -4.5, 'low': -6.3, 'high': -4.5, 'method': 'ascendant', 'formula': "Indicatif, hors total : APD 2023 = 14,2 Md€, 0,50 % du RNB ; droit en vigueur : aucune trajectoire programmée après 2022 (la loi de 2021 visait 0,7 % « en 2025 », sans crédits au-delà de 2022) → part constante ; écart 0,20 point ; sans date → 70 % en 2030 : 0,14 point × ≈ 3 187 Md€ (RNB ≈ PIB) ≈ −4,5 ; borne basse si l'APD est tombée à 0,42 % (donnée préliminaire OCDE 2025, non ouverte) : −6,3.", 'inputs': [{'label': 'APD 2023', 'value': '14,2 Md€, 0,50 % du RNB', 'source': "Assemblée nationale, avis n° 459, tome III (16/10/2024), d'après l'OCDE", 'url': 'https://www.assemblee-nationale.fr/dyn/17/rapports/cion_afetr/l17b0459-tiii_rapport-avis.pdf'}, {'label': 'Loi de programmation du développement solidaire', 'value': "« Elle s'efforcera d'atteindre 0,7 % du revenu national brut en 2025 » ; crédits programmés jusqu'en 2022 seulement (4 800 M€)", 'source': 'Loi n° 2021-1031, art. 2 (Légifrance)', 'url': 'https://www.legifrance.gouv.fr/loda/id/JORFTEXT000043898536'}], 'note': "Non reconfirmé en 2026 : hors total, comme Glucksmann (même objectif, Acte I 2025). À revoir avec le programme du 6/11. L'APD au sens de l'OCDE comprend des dépenses hors crédits budgétaires (part de la contribution à l'UE, annulations de dettes, accueil de réfugiés et d'étudiants) : ordre de grandeur seulement."}, 'a_confirmer': True})
ADD('glucksmann',{'id': 'aide_developpement', 'theme': 'europe', 'title': 'Aide au développement à 0,7 % du RNB', 'proposal': "Programmation budgétaire annuelle pour atteindre progressivement 0,7 % du RNB consacré à l'aide publique au développement.", 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Par la loi de finances ; échéance non publiée.', 'claude': {'id': 'aide_developpement', 'central': -4.5, 'low': -6.3, 'high': -4.5, 'method': 'ascendant', 'formula': "Indicatif, hors total, même calcul que Mélenchon : écart de 0,20 point (APD 2023 : 0,50 % du RNB) ; « progressivement », sans date → 70 % en 2030 ≈ −4,5 ; −6,3 si l'APD est à 0,42 %.", 'inputs': [{'label': 'APD 2023', 'value': '14,2 Md€, 0,50 % du RNB', 'source': 'Assemblée nationale, avis n° 459, tome III (16/10/2024)', 'url': 'https://www.assemblee-nationale.fr/dyn/17/rapports/cion_afetr/l17b0459-tiii_rapport-avis.pdf'}, {'label': 'Loi en vigueur', 'value': "0,7 % visé « en 2025 », crédits programmés jusqu'en 2022", 'source': 'Loi n° 2021-1031 (Légifrance)', 'url': 'https://www.legifrance.gouv.fr/loda/id/JORFTEXT000043898536'}], 'note': 'Document de 2025 non repris en 2026 : hors total, comme pour Mélenchon.'}, 'a_confirmer': True})
t=C['lisnard']['claude_total']; t['missing']+=", défense (hausse du budget des armées, sans montant ni date)"

# --- review 21 : sources d'origine vérifiées, textes alignés sur les sources (29/10/2026) ; registre S089, S067, S069, S027
# S089 : fin de l'abattement de 10 % sur les pensions (Lisnard) à la médiane des chiffrages (IPP 2026, coût officiel 2026, Cour des comptes) ;
# plafond à 3 000 € du PLF 2027 (art. 3) supprimé par l'Assemblée en première lecture le 15/10/2026. Simulateur inchangé : l'impôt sur le revenu
# des retraités n'y est calculé pour aucun candidat (« non calculé ici ») ; l'ajouter supposerait de le faire pour tous
IPP129="https://www.ipp.eu/wp-content/uploads/2026/09/Note_contribution_retraites_129.pdf"
OFCE_AB="https://ofce.sciences-po.fr/blog2024/fr/2025/20250109_PM/abattement.fr.pdf"
SET('lisnard','abattement_pensions',4.7,3.6,5.4,"Médiane des chiffrages : IPP 2026 (microsimulation, 2027) 5,4 ; coût officiel de la dépense fiscale 120401 en 2026 : 4,7 ; Cour des comptes (citée par l'OFCE, 2025) : 4,5 → +4,7 Md€ ; borne haute : IPP (5,4, aides au logement comprises) ; borne basse : si le plafond à 3 000 € (article 3 du PLF 2027, supprimé par l'Assemblée en première lecture le 15/10/2026) était rétabli (−1,1 Md€ à partir de 2029) : 3,6",
    method='médiane',inputs=[
    {"label":"Proposition du candidat","value":"« Supprimer cette niche fiscale permet de redonner de l'équité au système »","source":"Capital (28/10/2026), compte rendu d'Objectif Élysée 2027 (Europe 1 / CNEWS, 27/10)","url":"https://www.capital.fr/votre-retraite/votre-retraite-depasse-2-200-euros-david-lisnard-propose-de-la-geler-1531322"},
    {"label":"Position sur le site du candidat","value":"abattement « qu'il juge difficile à justifier pour des personnes qui ne travaillent plus » (mise à jour du 16/10/2026)","source":"unenouvelleenergie.fr","url":"https://www.unenouvelleenergie.fr/questions/david-lisnard-est-il-favorable-a-la-retraite-par-capitalisation/"},
    {"label":"Suppression de l'abattement (2027)","value":"+5,4 Md€ (5,0 d'impôt sur le revenu + 0,4 d'aides au logement)","source":"IPP, Note n° 129 (septembre 2026)","url":IPP129},
    {"label":"Coût de l'abattement (120401)","value":"4 803 M€ (2024), 5 322 (2025), 4 665 (2026)","source":"Évaluation des voies et moyens, tome II, PLF 2026","url":"https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087933/file/Voies_et_moyens_Tome_2_2026.pdf"},
    {"label":"Suppression selon la Cour des comptes","value":"+4,5 Md€ d'impôt (cité par l'OFCE)","source":"OFCE, P. Madec (9/01/2025)","url":OFCE_AB},
    {"label":"Plafond à 3 000 € (PLF 2027, art. 3)","value":"+1,4 Md€ (2027), +1,8 (2028), +1,1 à partir de 2029","source":"PLF 2027, évaluations préalables","url":"https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128179/file/PLF%202027%20-%20Evaluations%20pr%C3%A9alables.pdf"},
    {"label":"Article 3 du PLF 2027","value":"supprimé par l'Assemblée en première lecture le 15/10/2026 (116 voix contre 30)","source":"Assemblée nationale, scrutin n° 8738","url":"https://www.assemblee-nationale.fr/dyn/17/scrutins/8738"}],
    note="Proposition citée entre guillemets par Capital (28/10/2026) ; absente des comptes rendus écrits d'Europe 1 et de CNEWS de l'émission du 27/10 ; position déjà exprimée sur Europe 1 le 23/04/2025 et reprise sur le site du candidat (16/10/2026). Le plafond à 3 000 € du PLF 2027 a été supprimé par l'Assemblée en première lecture : s'il était rétabli, la situation de départ changerait pour tous.")
m=M('lisnard','abattement_pensions'); m['consensus']='concordant'
m['estimates']=[{"source":"IPP, Note n° 129","year":2026,"value":"Suppression de l'abattement : +5,4 Md€ par an (impôt sur le revenu 5,0 ; aides au logement 0,4)","low_md":5.4,"high_md":5.4,"url":IPP129},
                {"source":"Cour des comptes (citée par l'OFCE)","year":2025,"value":"Suppression de l'abattement : +4,5 Md€ d'impôt","low_md":4.5,"high_md":4.5,"url":OFCE_AB}]
assert "non calculé ici" in C['lisnard']['sim']['retraites_actuels']
# S067 : heures sup de Philippe (cotisation patronale supprimée au-delà de 37 h là où un accord allonge la durée du travail) : ni coût publié ni chiffrage
# indépendant, assiette non publiée → non chiffrable (même règle que les mesures sans paramètre clé) ; les 2 Md€ comptés chiffraient une exonération
# de CSG et de CRDS que le candidat ne propose pas. Le seuil de Retailleau reste compté (coût statique publié par le camp, ±50 %)
A4_26="https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/PLFSS/2026/PLFSS2026-Annexe4-20251014-183718-59-11_avec%20couverture.pdf"
m=M('philippe','heures_sup'); a0="plus aucune cotisation au-delà de 37 h"; assert a0 in m['proposal']
SET('philippe','heures_sup',0,0,0,"Non chiffrable : paramètre non publié (heures au-delà de 37 h dans les entreprises qui signeraient un accord) ; repères officiels : exonération salariale existante 2,25 Md€ et déduction patronale forfaitaire 0,87 Md€ (2025, PLFSS 2026, annexe 4)",
    method='ascendant',proposal=m['proposal'].replace(a0,"plus aucune cotisation patronale au-delà de 37 h"),inputs=[
    {"label":"Mesure du candidat","value":"« zéro cotisation patronale au-delà de la 37ème heure »","source":"edouardphilippe.fr","url":"https://www.edouardphilippe.fr/priorites/pour-une-france-plus-prospere"},
    {"label":"Exonération salariale des heures sup","value":"2 228 M€ (2024), 2 254 (2025), 2 306 (2026)","source":"PLFSS 2026, annexe 4","url":A4_26},
    {"label":"Déduction patronale forfaitaire (moins de 250 salariés)","value":"865 M€ (2024), 868 (2025), 872 (2026)","source":"PLFSS 2026, annexe 4","url":A4_26},
    {"label":"Exonération d'impôt des heures sup (120146)","value":"2 144 M€ (2024), 2 212 (2025), 2 250 (2026)","source":"Voies et moyens, tome II, PLF 2026","url":"https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087933/file/Voies_et_moyens_Tome_2_2026.pdf"}],
    note="Aucun coût publié par le camp ni chiffrage indépendant ; les 2 Md€ cités jusqu'ici chiffraient une exonération de CSG et de CRDS, que le candidat ne propose pas. Le gain pour le salarié vient des heures en plus, l'exonération salariale existant déjà.")
m['consensus']='isolé'
for e in m['estimates']:
    if e['source']=='Rapporteur PLFSS': e.update(value="Exonération de CSG et de CRDS sur les heures sup, que le candidat ne propose pas : ≈ 2 Md€",low_md=None,high_md=None)
    elif e['source'].startswith('PLF 2018'): e.update(value="Désocialisation salariale de 2019, déjà en vigueur : 3,5 Md€",low_md=None,high_md=None)
assert all(e['low_md'] is None for e in m['estimates'])
_rp('retailleau','seuil_zero_cotisation','note',", comme les heures sup désocialisées de Philippe."," ; la mesure voisine de Philippe (37 h) n'a ni coût publié ni chiffrage indépendant : non chiffrable.")
ot=C['philippe']['sim']['overtime']; assert ot['label']=="Heures sup sans impôt au-delà de 35 h et sans cotisation au-delà de 37 h"
ot['label']="Heures sup sans impôt au-delà de 35 h et sans cotisation patronale au-delà de 37 h"
# S069 (a) : une année d'âge de retraite = 5,8 Md€ en 2035 pour le système de retraites (Cour des comptes, février 2025, sans effets sur l'activité), ≈ 4 en 2030
CC_RET="https://www.ccomptes.fr/sites/default/files/2025-03/20250220-Situation-financiere-et-perspectives-du-systeme-de%20retraites.pdf"
LCP_RET="https://lcp.fr/actualites/retraites-pierre-moscovici-avertit-les-deputes-sur-un-deficit-du-systeme-qui-pourrait"
m=M('attal','retraites'); k=m['claude']; assert k['central']==k['low']==k['high']==0
for e in m['estimates']:
    if e['url']==LCP_RET: e.update(source="Cour des comptes, situation financière du système de retraites (février 2025)",value="Repère : âge 64 → 63 ans = −5,8 Md€ en 2035 pour le système de retraites (≈ −4 en 2030)",url=CC_RET)
k['inputs']=[{"label":"Âge 64 → 63 ans","value":"−5,8 Md€ en 2035 (système de retraites) ; −13,0 avec les autres recettes publiques","source":"Cour des comptes (février 2025), tableau 6","url":CC_RET}]+[i for i in k['inputs'] if i['url']!=LCP_RET]
k['formula']="Hypothèse : départs avancés d'un an en moyenne ≈ coût d'un an d'âge en moins (Cour des comptes 2025 : 5,8 Md€ en 2035 pour le système de retraites, sans les effets sur l'activité ; ≈ 4 Md€ en 2030 d'après son graphique) ; bornes : retour à 62 ans (−11,8, valeur commune) et décote neutre (0)"
k['note']="Fourchette indicative : de −11,8 (retour de fait à 62 ans) à 0 (décotes neutres) ; paramètres non publiés. Repère pour une année d'âge : 5,8 Md€ en 2035 pour le système de retraites, sans les effets sur l'activité (Cour des comptes, février 2025), ≈ 4 Md€ en 2030"
assert LCP_RET not in json.dumps(D['candidates'])
# S069 (b) : gain promis par Lisnard cité avec ses dates et sa source officielle (site du candidat, 16/10/2026) ; « Vie quotidienne » : voir life.py
m=M('lisnard','cotisations'); assert '+200 € puis +400 €' in m['proposal']
m['proposal']="Rendre 60 % des économies aux actifs par une baisse des cotisations (48 Md€ la première année, 120 Md€ à terme) : 250 à 400 € net par mois selon les interventions."
sl=C['lisnard']['sim']; a0="Baisse des cotisations : jusqu'à +400 €/mois promis à terme pour un salaire moyen ; au-delà de la baisse de CSG, aucun paramètre publié : non calculé ici."; assert a0 in sl['tous']
sl['tous']=[("Baisse des cotisations : 250 à 400 € net par mois promis selon les interventions ; au-delà de la baisse de CSG, aucun paramètre publié : non calculé ici." if t==a0 else t) for t in sl['tous']]
# S069 (e) : fiche exclue du total (doublon) comme la fiche « Économies » : 0, « voir les postes » ; la promesse reste décrite, sans borne à −48
SET('lisnard','cotisations',0,0,0,"Promesse du camp : 60 % de 80 Md€ = 48 Md€ dès la première année, puis 120 Md€ (60 % de 200). Seule la baisse de la CSG des actifs est paramétrée : chiffrée dans sa propre fiche (31,2 Md€ de CSG en moins, −29,2 sur le solde) ; le reste (≈ 17 Md€ la première année, ≈ 89 Md€ à terme) n'a pas de paramètre publié",
    note="Non compté dans le total pour éviter un double compte (comme la fiche « Économies ») : chaque instrument publié est chiffré dans sa propre fiche. Le gain promis (250 à 400 € net par mois) suppose les 200 Md€ d'économies réalisés.")
k=M('lisnard','cotisations')['claude']; assert k.get('exclude')
k['inputs']=k['inputs']+[{"label":"Gain promis","value":"250 € pour 2 500 € (29/08/2026) ; près de 400 € (janvier 2026)","source":"unenouvelleenergie.fr (16/10/2026)","url":"https://www.unenouvelleenergie.fr/questions/le-programme-de-david-lisnard-est-il-chiffre/"}]
# S069 (c) : service civique : 605 € = coût public mensuel (indemnité nette de l'État + tutorat), 620 € = montant versé au jeune ; barème officiel 2026
# au lieu de Maire-info ; même calcul pour Glucksmann et Attal (les cotisations versées par l'État à la Sécurité sociale sont neutres pour le solde public)
ASC26="https://www.service-civique.gouv.fr/api/media/assets/document/asc-indemnites-et-cotisations-01012026.pdf"
SC_IN=[{"label":"Indemnité nette de l'État, tutorat, prestation de l'organisme","value":"504,98 € ; 100,00 € ; 114,85 €","source":"Agence du service civique, barème 2026","url":ASC26},
       {"label":"Versé au jeune ; coût d'indemnisation pour l'État","value":"619,83 € ; 865 € (cotisations comprises)","source":"PAP 2027, programme 163","url":"https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128279/file/PAP%202027%20-%20Sport%20jeunesse%20et%20vie%20associative.pdf"}]
for cid,mid in (('glucksmann','service_civique'),('attal','engagement_civique')):
    k=M(cid,mid)['claude']; n0=len(k['inputs']); k['inputs']=SC_IN+[i for i in k['inputs'] if 'maire-info.com' not in i['url']]; assert len(k['inputs'])==n0+1
M('glucksmann','service_civique')['claude']['formula']="790 000 jeunes × 10 mois × 605 € (indemnité nette de l'État 504,98 € + tutorat 100 €) ≈ −4,8 Md€ ; les cotisations sociales versées par l'État à la Sécurité sociale, comprises dans les 865 € du PAP 2027, sont neutres pour le solde public"
k=M('attal','engagement_civique')['claude']; a0="790 000 jeunes × 1 mois × 605 € ≈ −0,5 Md€ (même calcul que le service de Glucksmann)"; assert k['formula'].startswith(a0) and "indemnité seule (505 €)" in k['formula']
k['formula']=k['formula'].replace(a0,"790 000 jeunes × 1 mois × 605 € (indemnité nette de l'État 504,98 € + tutorat 100 €) ≈ −0,5 Md€ (même calcul que le service de Glucksmann ; cotisations versées par l'État à la Sécurité sociale neutres pour le solde public)").replace("indemnité seule (505 €)","indemnité seule (504,98 €)")
for e in M('glucksmann','service_civique')['estimates']:
    if 'maire-info.com' in e['url']: e.update(source="Calcul (barème 2026 de l'Agence du service civique + Insee)",url=ASC26)
assert 'maire-info.com/jeunesse' not in json.dumps(D['candidates'])
sg=C['glucksmann']['sim']; assert sg['service_jeunes']=="Service obligatoire de 10 mois : indemnité supposée égale à celle du service civique actuel"
sg['service_jeunes']="Service obligatoire de 10 mois : indemnité supposée égale à celle du service civique actuel, soit ≈ 620 € par mois versés au jeune (504,98 € par l'État, 114,85 € par l'organisme d'accueil, barème 2026)"
# S069 (d) : départs de la fonction publique : départs à la retraite (144 000 en 2025, DGAFP) et sorties toutes causes (≈ 500 000 par an) distingués chez tous
m=M('lisnard','fonction'); assert m['proposal']=="Ne pas remplacer une grande part des ~500 000 départs/an ; supprimer agences, ARS et DREAL."
m['proposal']="Ne pas remplacer une partie des ≈ 500 000 départs annuels de la fonction publique (toutes causes ; dont ≈ 144 000 départs à la retraite de fonctionnaires), en commençant par les fonctions administratives ; supprimer agences, ARS et DREAL."
k=m['claude']; i0=[n for n,i in enumerate(k['inputs']) if i['label']=="Départs à la retraite fonction publique 2024"]; assert len(i0)==1
k['inputs'][i0[0]:i0[0]+1]=[{"label":"Départs à la retraite fonction publique 2025","value":"144 000","source":"DGAFP","url":"https://www.fonction-publique.gouv.fr/toutes-les-publications/les-departs-la-retraite-dans-la-fonction-publique-en-2025"},
                            {"label":"Sorties de la fonction publique civile 2024","value":"481 600 (dont 54 % de contractuels)","source":"DGAFP","url":"https://www.fonction-publique.gouv.fr/toutes-les-publications/les-personnels-entrant-et-sortant-de-la-fonction-publique-en-2024-0"}]
assert k['note']=="Indicatif : 1 départ sur 3 non remplacé ≈ +4,9 Md€, agences ≈ +1 ; proportion non publiée"
k['note']="Indicatif : 1 départ à la retraite sur 3 non remplacé (144 000 par an, DGAFP 2025) ≈ +5,2 Md€, agences ≈ +1 ; proportion non publiée"
assert 'grande partie des ~500 000' in C['lisnard']['sim']['fonctionnaires']
C['lisnard']['sim']['fonctionnaires']="Une partie des ≈ 500 000 départs annuels (toutes causes) non remplacés ; ARS et DREAL supprimées."
m=M('zemmour','fonctionnaires'); assert m['obstacle']=="≈720 000 départs à la retraite en 5 ans au total, dont une grande part dans les secteurs épargnés : objectif hors d'atteinte par la seule voie annoncée."
m['obstacle']="≈ 720 000 départs à la retraite en 5 ans (144 000 par an, DGAFP 2025) ; ≈ 2,4 millions de sorties toutes causes, dont une grande part dans les secteurs épargnés : objectif hors d'atteinte par les seuls départs à la retraite."
# S027 : copie d'agence remplacée par le rapport du Sénat (n° 807, 2025) ; les autres originaux (Cour des comptes, HCC, RTE) sont dans life.py
MED24="https://medias24.com/agence-presse/une-commission-parlementaire-deplore-labsence-de-vision-de-letat-sur-le-cout-des-agences/"
e=next(e for e in M('retailleau','etat')['estimates'] if e['url']==MED24)
e.update(source="Sénat, commission d'enquête sur les agences (rapport n° 807, 2025)",value="Fonctions support des opérateurs réduites de 20 % : économie « de l'ordre de 540 millions d'euros »",url="https://www.senat.fr/rap/r24-807-1/r24-807-1-syn.pdf")
assert 'medias24' not in json.dumps(D['candidates'])

# --- review 23 : « casseur-payeur » et propositions oubliées, vérifiées à la source (29/10/2026) ; registre S097 à S119 (volet « Vie quotidienne » : life.py)
# règles (décisions du porteur du 29/10) : seul compte ce que proposent le candidat, son site, un document officiel de son parti ou de son groupe,
# ou une personne ayant un rôle officiel dans sa campagne (S074 inchangé) ; une mesure chiffrée connue par une seule reprise de presse qui ne cite pas
# le candidat reste « à confirmer » ; un transfert entre administrations sans dépense définie par la mesure est neutre (0), borne basse = montant
# entièrement dépensé ; la TVA perçue sur la part des certificats d'économies d'énergie dans les factures est une recette publique (même lecture
# pour Retailleau et Zemmour) ; droit du sol : dans le texte de la fiche immigration, sans chiffrage (comme Le Pen et Retailleau)
ADD('zemmour',{'id': 'prisons', 'theme': 'securite', 'title': '100 000 places de prison', 'proposal': 'Construire rapidement 100 000 places de prison supplémentaires.', 'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': 'Construction et personnel à financer ; calendrier non publié.',
  'a_confirmer': True, 'confirm_why': "Annoncée le 25/10/2026, mais connue par une seule reprise de presse qui ne cite pas le candidat : elle n'entre pas dans le total tant qu'une seconde source ne la confirme pas.",
  'claude': {'id': 'prisons', 'central': -3.2, 'low': -9.0, 'high': -1.6, 'method': 'ascendant', 'formula': "Indicatif, hors total, même règle que Le Pen (30 000 places), Retailleau (10 000 places) et Lisnard (20 000 places), construction exclue : 100 000 places × 32 k€ de coût annuel d'un détenu ≈ −3,2 ; borne basse avec la construction : 370 k€ la place (Sénat, cité par Montaigne) × 100 000 sur 5 ans ≈ 7,4 + moitié des places ouvertes ≈ 1,6 → −9,0 ; borne haute : moitié des places ouvertes en 2030 (−1,6)",
  'inputs': [{'label': "Coût d'un détenu", 'value': '≈ 32 000 €/an', 'source': 'Terra Nova (CNAPE)', 'url': 'https://www.cnape.fr/documents/pour-en-finir-avec-les-peines-plancher'}, {'label': "Coût de construction d'une place", 'value': '370 000 € (Sénat, 2023)', 'source': 'Institut Montaigne (2024)', 'url': 'https://www.institutmontaigne.org/ressources/documents/synthese-legislatives-2024-micro-chiffrages-institut-montaigne-rn.pdf'}, {'label': 'Proposition', 'value': "« la construction rapide de 100 000 places de prison supplémentaires » (émission « Les Incorrectibles » du 25/10/2026, rapportée par Entrevue ; vidéo non consultée)", 'source': 'Entrevue (26/10/2026)', 'url': 'https://entrevue.fr/politique/on-va-vers-une-guerre-civile-eric-zemmour-alerte-sur-le-chaos-en-france/'}],
  'note': "Une seule source : à compter (−3,2) dès qu'une seconde source (vidéo de l'émission, site du candidat ou autre média) confirme le chiffre. Calendrier non publié. Point commun ouvert : compter ou non la construction (note de la fiche Le Pen), même décision pour les quatre."}})
ADD('retailleau',{'id': 'tva_communes', 'theme': 'depense', 'title': '9 000 € de TVA aux communes par logement neuf', 'proposal': "Verser automatiquement à la commune une fraction de TVA de 9 000 € pour chaque logement neuf, pour financer écoles, voirie et réseaux.", 'claimed': 'Aucun impôt ni aucune charge nouvelle selon le camp (TVA de la construction relancée)', 'claimed_md': None, 'estimates': [], 'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': 'Par la loi de finances.',
  'claude': {'id': 'tva_communes', 'central': 0, 'low': -3.3, 'high': 0, 'method': 'ascendant', 'formula': "Transfert de l'État vers les communes : neutre pour le solde de l'ensemble des administrations publiques (0). Si les communes dépensent tout en équipements nouveaux : 263 000 logements mis en chantier en 2025 × 9 000 € ≈ −2,4 ; 369 723 logements autorisés sur douze mois × 9 000 € ≈ −3,3 (borne basse). Les recettes de TVA « induites » invoquées par le camp sont un effet de comportement, non compté.",
  'inputs': [{'label': 'Montant par logement', 'value': '9 000 €', 'source': 'avecretailleau.fr (page mise à jour le 11/09/2026)', 'url': 'https://www.avecretailleau.fr/projet/mesure/verser-9-000-euros-aux-communes-par-logement-neuf-construit'}, {'label': 'Logements autorisés (septembre 2025 à août 2026)', 'value': '369 723', 'source': 'SDES, construction de logements, résultats à fin août 2026', 'url': 'https://www.statistiques.developpement-durable.gouv.fr/construction-de-logements-resultats-fin-aout-2026-france-entiere'}, {'label': 'Logements mis en chantier en 2025', 'value': '263 000 (repère « logement » du site)', 'source': 'SDES, base Sitadel', 'url': 'https://www.statistiques.developpement-durable.gouv.fr/construction-de-logements-resultats-fin-aout-2026-france-entiere'}],
  'note': "Règle commune : un transfert entre administrations sans dépense définie par la mesure est compté 0 ; la borne basse est le montant si le bénéficiaire le dépense en entier. Aucun chiffrage indépendant trouvé."}})
# certificats d'économies d'énergie (CEE) : même lecture pour Retailleau (TVA sur les CEE, ligne « ménages ») et Zemmour (suppression des CEE)
k=M('retailleau','menages')['claude']; k['note']+=" Certificats d'économies d'énergie : la suppression de la TVA perçue sur leur part des factures est une perte de recette publique, comptée ici au chiffre du camp (dans les 3 Md€, avec le relais de MaPrimeRénov', sans détail) ; même lecture que la suppression des certificats proposée par Zemmour, non comptée chez lui faute de chiffre du camp et de coût officiel vérifié."
k=M('zemmour','accise')['claude']; a0="La suppression des certificats d'économies d'énergie, proposée en même temps, est sans effet sur le solde public (obligation des fournisseurs, pas une recette publique)."; assert a0 in k['note']
k['note']=k['note'].replace(a0,"La suppression des certificats d'économies d'énergie, proposée en même temps (pétition de Reconquête), fait disparaître la TVA perçue sur leur part des factures (même lecture que la ligne « ménages » de Retailleau, comptée au chiffre de son camp) : non chiffrable faute de coût officiel vérifié des certificats et de la part payée par les ménages, listée « non comptée » ; indicatif : de 0 à environ −1,6 Md€ (TVA à 20 % sur 8 Md€ si toute la charge revenait aux ménages ; coût de plus de 8 Md€ en 2026 selon le Gouvernement, chiffre relevé dans la presse et non vérifié à la source).")
# Mélenchon : la note budgétaire du candidat (14/10) prévaut sur le plan du groupe LFI pour l'éducation (1/09) ; à revoir avec le programme du 6/11 (S001)
k=M('melenchon','point_indice')['claude']; k['note']+=" Enseignants : la note budgétaire du candidat (14/10/2026, +10 % pour tous les fonctionnaires) prévaut sur le plan d'urgence du groupe LFI pour l'éducation (1/09/2026, +20 % pour les enseignants dès la première année) ; à revoir avec le programme du 6/11."
# droit du sol et textes complétés, sans effet sur le chiffrage
m=M('philippe','immigration'); m['proposal']=m['proposal'].rstrip('.')+" ; droit du sol suspendu à Mayotte."
m['claude']['inputs'].append({'label': 'Mayotte', 'value': "droit du sol suspendu « totalement » à Mayotte (entretien à France Mayotte Matin, rapporté par Euronews le 21/08/2026)", 'source': 'Euronews', 'url': 'https://fr.euronews.com/2026/08/21/a-mayotte-edouard-philippe-place-limmigration-au-coeur-de-sa-campagne-pour-2027'})
m=M('lisnard','aides5'); m['proposal']=m['proposal'].rstrip('.')+" ; fin de l'automaticité du droit du sol, quotas de main-d'œuvre qualifiée, délit de séjour irrégulier rétabli, expulsion systématique des étrangers condamnés pour délits graves et des fichés S étrangers."
m['claude']['inputs']=(m['claude'].get('inputs') or [])+[{'label': 'Programme « Immigration »', 'value': "« Mettre fin à l'automaticité du droit du sol » ; « Fixer des quotas de main-d'œuvre qualifiée » ; « Rétablir le délit de séjour irrégulier » ; « Expulser systématiquement les étrangers condamnés pour délits graves et les fichés S étrangers » (page mise à jour le 31/07/2026)", 'source': 'Nouvelle Énergie', 'url': 'https://www.unenouvelleenergie.fr/notre-programme/immigration/'}]
m=M('retailleau','immigration'); m['proposal']=m['proposal'].rstrip('.')+", quotas de visas et de titres de séjour fixés par la loi, expulsion obligatoire de tout étranger condamné."
m['claude']['inputs']=(m['claude'].get('inputs') or [])+[{'label': 'Projet en ligne', 'value': "« Faire fixer par la loi des quotas de visas et de titres de séjour » ; « Rendre obligatoire l'expulsion de tout étranger condamné pénalement ou menaçant l'ordre public » (pages mises à jour le 24/09/2026)", 'source': 'avecretailleau.fr', 'url': 'https://www.avecretailleau.fr/projet/mesure/faire-fixer-par-la-loi-des-quotas-migratoires'}]
# liste « non compté » : mesures sans paramètre publié (ou à reconfirmer), même règle pour tous
for cid,txt in (('le-pen',"gel des taxes sur le tabac et fin de leur indexation sur l'inflation (lettre aux buralistes du 6/09/2026 ; rendement à calculer)"),
                ('melenchon',"plan d'urgence du groupe LFI pour l'éducation (1/09/2026) : fournitures et manuels gratuits pour tous, transports et périscolaire gratuits en priorité pour les plus modestes (« une dizaine de milliards » selon le groupe, cantine comprise, chiffrage en cours), AESH fonctionnaires de catégorie B (coût non publié)"),
                ('glucksmann',"annulation des suppressions de postes de l'Éducation nationale du budget 2027 (sous 1 Md€)"),
                ('attal',"livret d'épargne « garde d'enfant » pour financer des places en crèche et 200 000 professionnels de la petite enfance formés d'ici 2030 (paramètres non publiés), barème kilométrique revalorisé, prime carburant exonérée portée à 1 000 €, moitié du boîtier E85 financée, aides aux gros rouleurs élargies et bonus électrique étendu aux véhicules d'occasion (paramètres non publiés), donations facilitées aux petits-enfants, petits-neveux et petites-nièces et transmission des exploitations agricoles (abattements non publiés)"),
                ('retailleau',"statut du bailleur privé (amortissement du bâti à 4 % par an, option pour le prélèvement forfaitaire à 30 % ; coût statique non publié, le « gain net » de 1,9 Md€ annoncé repose sur des recettes induites), barème kilométrique réévalué (ampleur non publiée)"),
                ('lisnard',"revenus fonciers au régime du prélèvement forfaitaire unique (taux et niches supprimées en contrepartie non publiés), plan de remise à niveau de la police sur dix ans et budget de la justice porté à la moyenne européenne (montants non publiés), nouveaux centres de rétention (places non publiées), à confirmer en 2026 : charges supprimées pour les employeurs à domicile au niveau du SMIC et charges patronales négatives pour l'embauche d'allocataires du RSA depuis plus de deux ans (page de programme sans date de rédaction)"),
                ('zemmour',"suppression des certificats d'économies d'énergie (TVA perdue sur leur part des factures ; coût officiel non vérifié)")):
    t0=C[cid]['claude_total']; t0['missing']=(t0.get('missing','')+', '+txt).strip(', ')

# --- review 24 : doublons entre thèmes, texte de la fiche « impôts de production » de Retailleau (29/10/2026) ; registre S117, S095
M('retailleau','production')['proposal']="Supprimer la C3S, le forfait social et la part industrielle de la CFE (la CVAE est déjà supprimée par la loi)."

# --- review 25 : chiffrages vérifiés à la source, aide au développement, certificats d'économies d'énergie, prisons, tabac, chiffres repris comme les siens (29/10/2026) ; registre S093, S094, S112, S114, S115
# décisions du porteur (29/10) : suppression publiée = économie comptée sur les seuls crédits que la France peut supprimer seule, sans date → 70 % (S085),
# part passant par le budget de l'UE = 0 comme « Moins payer à l'UE » ; montant d'économie sans niveau publié → liste « non compté » (RN, Retailleau) ;
# certificats d'économies d'énergie : même fiche et même valeur pour Retailleau et Zemmour (TVA perdue, coût officiel 2026 et part des ménages de la
# Cour des comptes 2024) ; prisons : même calcul et même verdict pour tous (capacités à bâtir) ; « reprendre comme le sien » = publier ce chiffre comme
# son propre chiffre (citer une étude parmi d'autres bases n'en fait pas un chiffre du camp) ; asile hors des frontières : 1,2 inchangé pour les trois
ADD('zemmour',{'id': 'aide_developpement', 'theme': 'europe', 'title': "Suppression de l'aide au développement", 'proposal': "Supprimer l'aide publique au développement et l'Agence française de développement.", 'claimed': "14 Md€ (plan de 140 Md€ ; aide au sens de l'OCDE)", 'claimed_md': 14, 'estimates': [{'source': 'Plan budget2027.fr', 'year': 2026, 'value': "budget2027.fr, ligne 14 : « Suppression de l'aide publique au développement et de l'Agence française de développement. 14 Md€ »", 'low_md': None, 'high_md': None, 'url': 'https://www.budget2027.fr/'}], 'consensus': 'isolé', 'verdict': 'tres_difficile', 'obstacle': "Rendement : les 14 Md€ annoncés sont l'aide au sens de l'OCDE, dont la part du budget de l'UE (unanimité des 27) et des dépenses hors crédits ; les crédits nationaux se réduisent par la loi de finances, mais les engagements multilatéraux et conventions déjà signés restent à payer.", 'claude': {'id': 'aide_developpement', 'central': 0.7, 'low': 0.5, 'high': 1.4, 'method': 'ascendant', 'formula': "Niveau publié : zéro (suppression), sans date → 70 % de l'écart en 2030 (règle « Objectifs en niveau », appliquée à la baisse). Écart compté sur les seuls crédits de la mission « Aide publique au développement » : trajectoire du droit en vigueur = prévision indicative 2029 du PAP 2027, gelée en valeur en 2030 (110 : 1 044,0 M€ ; 209 : 1 040,3 ; 384 : 738,0). Non supprimable en 2030 : paiements dus sur engagements déjà pris (CP 2029 de l'échéancier du PAP, repris pour 2030 : 110 : 1 044,0 ; 209 : 395,5 ; 384 : 222,9), contributions au Fonds européen de développement (81,9), dotation en capital de l'AFD (programme 365, opération financière). Supprimable : 209 : 562,8 + 384 : 515,1 = 1 077,9 M€ courants, soit 1 010,7 M€ en euros 2026 (÷ 1,0665) ; × 70 % ≈ +0,7 Md€. Borne haute +1,4 : suppression dès le budget 2028 (100 %), paiements dus en 2030 extrapolés de l'échéancier au-delà de 2029 (110 : 918 ; 209 : 302 ; 384 : 125), dotation de l'AFD comprise. Borne basse +0,5 : suppression au budget 2029 (engagements de 2028 payés en 2030 selon les clés de paiement du PAP : +256 M€ dus).", 'inputs': [{'label': 'Ligne du plan repris par le candidat', 'value': "« Suppression de l'aide publique au développement et de l'Agence française de développement. 14 Md€ » (ligne 14)", 'source': 'budget2027.fr (plan de S. Knafo, lié depuis parti-reconquete.fr)', 'url': 'https://www.budget2027.fr/'}, {'label': 'Base des 14 Md€ du camp', 'value': "« aide publique au développement nette de la France à 13,9 milliards d'euros » (OCDE, 2023 ; preuve n° 70)", 'source': 'sarahknafo.fr/preuves', 'url': 'https://sarahknafo.fr/preuves'}, {'label': 'Crédits de la mission (CP)', 'value': '3 569,4 M€ (LFI 2026) ; 3 170,8 (PLF 2027) ; 3 060,0 (2028) ; 2 897,3 (2029, prévision indicative)', 'source': 'PAP 2027, mission « Aide publique au développement », récapitulation par programme et titre', 'url': 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128210/file/PAP%202027%20-%20Aide%20publique%20au%20d%C3%A9veloppement.pdf'}, {'label': 'Programmes en 2029 (CP, prévision indicative)', 'value': "110 : 1 044,0 M€ ; 209 : 1 040,3 ; 384 (Fonds de solidarité pour le développement) : 738,0 ; 365 (fonds propres de l'AFD, opérations financières) : 75,0", 'source': 'PAP 2027, mission APD', 'url': 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128210/file/PAP%202027%20-%20Aide%20publique%20au%20d%C3%A9veloppement.pdf'}, {'label': 'Paiements dus sur engagements déjà pris (CP 2029 sur AE antérieures à 2028 ; au-delà de 2029)', 'value': '110 : 1 044,0 ; 7 629,5 — 209 : 395,5 ; 1 276,6 — 384 : 222,9 ; 286,7 (M€)', 'source': 'PAP 2027, échéanciers des crédits de paiement des programmes 110, 209 et 384', 'url': 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128210/file/PAP%202027%20-%20Aide%20publique%20au%20d%C3%A9veloppement.pdf'}, {'label': 'Fonds européen de développement', 'value': 'action 07 « Coopération communautaire » du programme 209 : 81,9 M€ en 2027 (AE = CP)', 'source': 'PAP 2027, mission APD', 'url': 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128210/file/PAP%202027%20-%20Aide%20publique%20au%20d%C3%A9veloppement.pdf'}, {'label': "Part du budget de l'UE (hors mission)", 'value': 'tableau « Budget européen » : aide humanitaire, Facilité Ukraine, NDICI ; « taux de retour français 16,20 % » ; total 2027 : 2 600 M€ en engagements, 3 223 M€ en paiements', 'source': 'PAP 2027, mission APD', 'url': 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128210/file/PAP%202027%20-%20Aide%20publique%20au%20d%C3%A9veloppement.pdf'}, {'label': 'PIB 2030', 'value': '3 399 Md€ courants, 3 187 Md€ en euros 2026 (rapport 1,0665)', 'source': 'Scénario du Gouvernement (PLF 2027), avis HCFP 2026-5', 'url': 'https://www.hcfp.fr/sites/default/files/2026-10/Avis%20HCFP%202026-5%20-%20PLF-PLFSS%202027.pdf'}, {'label': 'Reprise du plan par le candidat', 'value': "« Nous, avec Sarah Knafo, nous voulons faire 140 milliards d'euros de baisses » sur les dépenses de l'État (entretien du 17/09/2026)", 'source': 'BFMTV', 'url': 'https://www.bfmtv.com/politique/elections/presidentielle/presidentielle-immigration-voile-marine-le-pen-ce-qu-il-faut-retenir-de-l-interview-d-eric-zemmour-sur-bfmtv_AV-202609170966.html'}], 'note': "Part de l'aide européenne financée par la contribution française au budget de l'UE (3 223 M€ de paiements prévus en 2027 selon le PAP) : baisse unilatérale = 0, même règle que « Moins payer à l'UE » (Le Pen, Zemmour). Autres composantes de l'APD au sens de l'OCDE non comptées : accueil des demandeurs d'asile et frais d'écolage (autres missions), prêts de l'AFD (financés sur les marchés), annulations de dettes. Autre lecture de la règle des 70 % (70 % de l'écart total, 2 569 M€ en euros 2026, plafonné aux crédits supprimables) : +1,0, dans la fourchette. Reconfirmée comme les autres lignes du plan de 140 Md€ déjà comptées, par la reprise du plan le 17/09/2026 (site du candidat inaccessible le 29/10)."}})
# listes « non compté » : suppression publiée comptée chez Zemmour ; montants d'économie sans niveau publié nommés chez le RN et Retailleau
t0=C['zemmour']['claude_total']; a0="suppression de l'aide au développement, "; assert t0['missing'].count(a0)==1; t0['missing']=t0['missing'].replace(a0,'')
t0=C['le-pen']['claude_total']; a0='droits de douane rendus 2,2 ;'; assert t0['missing'].count(a0)==1
t0['missing']=t0['missing'].replace(a0,"droits de douane rendus 2,2, rationalisation de l'aide publique au développement et de l'action extérieure de l'État 2,1 (sans niveau publié), rebudgétisation des certificats d'économies d'énergie 8 (mécanisme non publié : sans effet sur le solde si les programmes passent au budget avec une recette équivalente, perte de TVA d'environ 0,9 Md€ si la charge disparaît des factures, même lecture que Retailleau et Zemmour) ;")
t0=C['retailleau']['claude_total']; a0='aide au développement, '; assert t0['missing'].count(a0)==1
t0['missing']=t0['missing'].replace(a0,'aide au développement (« Coopération » : 3,5 Md€ en 2032 selon le camp, sans niveau publié), ')
# Le Pen, tabac : calcul ascendant, sous le seuil de 1 Md€ → reste dans la liste « non compté », avec le montant et la source
t0=C['le-pen']['claude_total']; a0="gel des taxes sur le tabac et fin de leur indexation sur l'inflation (lettre aux buralistes du 6/09/2026 ; rendement à calculer)"; assert t0['missing'].count(a0)==1
t0['missing']=t0['missing'].replace(a0,"gel des tarifs et minima de l'accise sur le tabac et fin de leur indexation (lettre aux buralistes du 7/09/2026 ; paramètre précisé par l'amendement I-CF1011 du groupe RN au projet de budget 2027, 4/10/2026) : ≈ −0,1 Md€ en 2030 (jusqu'à −0,5 si toute l'accise suivait l'indexation), sous le seuil de 1 Md€")
# certificats d'économies d'énergie : même fiche, même formule, même valeur pour les deux
CEEF="Même lecture et même calcul pour Retailleau et Zemmour : la TVA payée par les ménages sur la part des certificats dans leurs factures disparaît avec eux. Cour des comptes (2022-2023) : TVA ≈ 7 814,8 × 20/120 = 1 302 M€ sur deux ans, soit 0,65 Md€ par an et 10,8 % du coût total TTC des ménages et HT des entreprises. Coût 2026 : plus de 8 Md€ (Gouvernement), obligation fixée jusqu'en 2030. Si les 8 Md€ sont comptés comme la Cour : 8 × 10,8 % = 0,87 ; s'ils sont hors taxes : 8 × 60,6 % (part des ménages hors TVA) × 20 % = 0,97 → milieu ≈ −0,9 Md€. Borne basse −1,0 ; borne haute −0,7 (coût revenu au niveau de 2022-2023). Les aides financées par les certificats (y compris la part de MaPrimeRénov', du leasing social et du bonus financée ainsi) disparaissent avec eux : sans effet sur le solde public si l'État ne les reprend pas (règle « part publique seulement »)."
CEEN="Chiffres professionnels (Ufip : 15 à 17 c€ par litre de carburant en 2026, cités par franceinfo) non retenus : s'ils étaient confirmés par une source officielle, la perte de TVA serait plus forte."
CEE_IN=[{'label': 'Coût du dispositif', 'value': "« passer de 6 milliards d'euros en 2025 à plus de 8 milliards en 2026 »", 'source': 'Ministre de la Transition écologique, audition du 24/10/2025, compte rendu n° 6 de la commission du développement durable (Assemblée nationale)', 'url': 'https://www.assemblee-nationale.fr/dyn/opendata/CRCANR5L17S2026PO419865N006.html'}, {'label': 'Coût 2022-2023 et part des ménages', 'value': "≈ 6 Md€ par an ; contributions 2022-2023 : ménages 7 814,8 M€ (TVA comprise), entreprises et autres 4 227,6 M€ ; « les ménages supportent directement à travers leurs factures d'énergie 65 % de l'obligation des CEE (en incluant la TVA qu'ils acquittent) »", 'source': "Cour des comptes, Les certificats d'économies d'énergie (juillet 2024), synthèse, chapitre II et annexe 14 (tableau 37)", 'url': 'https://www.ccomptes.fr/sites/default/files/2024-09/20240917-Certificats-economie-energie_0.pdf'}, {'label': 'TVA', 'value': "« Les ménages acquittent une TVA de 20 % pour les produits pétroliers, l'électricité et le gaz et de 5,5 % pour le chauffage des réseaux de chaleur » ; TVA « payée par les ménages et encaissée par l'État »", 'source': 'Cour des comptes (2024), annexe 14', 'url': 'https://www.ccomptes.fr/sites/default/files/2024-09/20240917-Certificats-economie-energie_0.pdf'}, {'label': 'Obligation 2026-2030', 'value': '1 050 TWh cumac par an (décret du 30/10/2025)', 'source': 'Conseil des prélèvements obligatoires (juin 2026), encadré 7', 'url': 'https://www.ccomptes.fr/sites/default/files/2026-06/20260603-Quel-avenir-pour-la-fiscalite-de-l-energie.pdf'}]
CEE_OB="Par la loi (code de l'énergie, art. L. 221-1 et suivants) ; l'objectif d'économies d'énergie de l'article 8 de la directive (UE) 2023/1791 reste à atteindre par d'autres mesures d'effet équivalent."
ADD('zemmour',{'id': 'cee', 'theme': 'energie', 'title': "Fin des certificats d'économies d'énergie", 'proposal': "Supprimer les certificats d'économies d'énergie.", 'claimed': 'Sans effet sur les comptes publics selon le camp (combienjegagne.fr)', 'claimed_md': 0, 'estimates': [{'source': 'combienjegagne.fr (camp, lié depuis parti-reconquete.fr)', 'year': 2026, 'value': '« La suppression des CEE : sans impact sur les comptes publics. »', 'low_md': None, 'high_md': None, 'url': 'https://combienjegagne.fr/'}], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': CEE_OB, 'claude': {'id': 'cee', 'central': -0.9, 'low': -1.0, 'high': -0.7, 'method': 'ascendant', 'formula': CEEF, 'inputs': [{'label': 'Proposition', 'value': "« La suppression des certificats d'économie d'énergie, cette autre taxe cachée sur votre facture. »", 'source': 'Reconquête, pétition « NON à la nouvelle taxe sur les carburants ! » (stop-hausse-carburant.fr, lié depuis parti-reconquete.fr)', 'url': 'https://www.stop-hausse-carburant.fr/'}]+CEE_IN, 'note': "Proposée avec la baisse de l'accise sur les carburants (fiche à part)."+' '+CEEN}})
ADD('retailleau',{'id': 'cee', 'theme': 'energie', 'title': "Fin des certificats d'économies d'énergie", 'proposal': "Supprimer les certificats d'économies d'énergie.", 'claimed': "4 Md€ rendus (« effet net »), autofinancé selon le camp ; TVA perdue comptée dans la ligne « relais de MaPrimeRénov' et TVA sur les certificats » (3 Md€)", 'claimed_md': None, 'estimates': [{'source': 'Fiches presse du 12/10/2026, fiche 14', 'year': 2026, 'value': "« l'effet net de la fin des certificats d'économies d'énergie (4 Md€) » compté parmi les baisses « qui se financent elles-mêmes » ; « Relais de MaPrimeRénov' et TVA sur les certificats 3,0 »", 'low_md': None, 'high_md': None, 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}], 'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': CEE_OB, 'claude': {'id': 'cee', 'central': -0.9, 'low': -1.0, 'high': -0.7, 'method': 'ascendant', 'formula': CEEF, 'inputs': [{'label': 'Proposition', 'value': "« Je propose de supprimer les CEE, cette taxe cachée et opaque qui pèse jusqu'à 17 centimes par litre » (B. Retailleau sur X, 16/09/2026)", 'source': 'franceinfo (18/09/2026)', 'url': 'https://www.franceinfo.fr/vrai-ou-fake/vrai-ou-faux-supprimer-les-certificats-d-economie-d-energie-ferait-il-realiser-une-economie-de-8-5-euros-par-plein-comme-l-affirme-bruno-retailleau_8195534.html'}]+CEE_IN+[{'label': 'Plan du candidat', 'value': "fin des certificats (4 Md€, autofinancé) ; relais de MaPrimeRénov' et TVA : 3 Md€", 'source': 'Fiches presse du 12/10/2026, fiche 14', 'url': 'https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf'}], 'note': "Le plan compte l'« effet net » de la fin des certificats (4 Md€ rendus aux ménages) comme autofinancé, et la TVA perdue dans la ligne « relais de MaPrimeRénov' et TVA sur les certificats » (3 Md€) : cette TVA est comptée ici et retirée de la fiche « Baisses d'impôts des ménages » (−18 → −17,1, total inchangé). Projet « Électricité » (sortir l'électricité du périmètre des certificats) : compris dans cette fiche."+' '+CEEN}})
k=M('retailleau','menages')['claude']; a0="Certificats d'économies d'énergie : la suppression de la TVA perçue sur leur part des factures est une perte de recette publique, comptée ici au chiffre du camp (dans les 3 Md€, avec le relais de MaPrimeRénov', sans détail) ; même lecture que la suppression des certificats proposée par Zemmour, non comptée chez lui faute de chiffre du camp et de coût officiel vérifié."; assert k['note'].count(a0)==1
a1="Si l'on retenait la trajectoire du plan (70 % en 2030), la même lecture vaudrait pour les cotisations patronales : −12,6 et −10,5."; assert k['note'].count(a1)==1
k['note']=k['note'].replace(a0,"Certificats d'économies d'énergie : le plan met fin aux certificats ; la TVA perdue avec eux est comptée dans la fiche « Fin des certificats d'économies d'énergie » (−0,9, même lecture et même valeur que Zemmour) ; le reste de la ligne de 3 Md€ (2,1) est le relais de MaPrimeRénov', au chiffre du camp.").replace(a1,"Si l'on retenait la trajectoire du plan (70 % en 2030), la même lecture vaudrait pour les cotisations patronales : −12,0 et −10,5.")
SET('retailleau','menages',-17.1,-17.1,-12.0,"Budget publié ligne à ligne (fiche 14 du plan, niveaux 2032) : cotisations salariales en moins dès le premier euro −15 + relais de MaPrimeRénov' −2,1 (ligne « relais de MaPrimeRénov' et TVA sur les certificats » de 3 Md€, chiffre du camp, moins la TVA perdue avec la fin des certificats, comptée dans sa propre fiche : 3 − 0,9) = −17,1 ; comptée en entier en 2030 comme les cotisations patronales du même plan (baisse d'impôt sans calendrier par mesure, règle commune) ; borne haute : 70 % en 2030 (−12,0). La ligne « familles et transmission » (3) est couverte par les fiches revenu familial et transmission",proposal="Baisser les cotisations salariales dès le premier euro (15 Md€) et financer un relais de MaPrimeRénov' après la fin des certificats d'économies d'énergie (avec la TVA perdue : 3 Md€).")
k=M('zemmour','accise')['claude']; a0="La suppression des certificats d'économies d'énergie, proposée en même temps (pétition de Reconquête), fait disparaître la TVA perçue sur leur part des factures (même lecture que la ligne « ménages » de Retailleau, comptée au chiffre de son camp) : non chiffrable faute de coût officiel vérifié des certificats et de la part payée par les ménages, listée « non comptée » ; indicatif : de 0 à environ −1,6 Md€ (TVA à 20 % sur 8 Md€ si toute la charge revenait aux ménages ; coût de plus de 8 Md€ en 2026 selon le Gouvernement, chiffre relevé dans la presse et non vérifié à la source)."; assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"Fin des certificats d'économies d'énergie, proposée en même temps (pétition de Reconquête) : fiche à part (−0,9).")
t0=C['zemmour']['claude_total']; a0=", suppression des certificats d'économies d'énergie (TVA perdue sur leur part des factures ; coût officiel non vérifié)"; assert t0['missing'].count(a0)==1; t0['missing']=t0['missing'].replace(a0,'')
# prisons : même calcul, même verdict et même constat pour toutes les fiches (Retailleau : places comprises dans la fiche « Peines planchers », qui exige une révision)
PRIS_OB='Capacités à bâtir (places et surveillants) : le programme de 15 000 places lancé en 2018 en a livré 7 684 brutes (5 711 nettes) ; 63 303 places opérationnelles pour 90 173 détenus au 10/09/2026.'
PRIS_IN=[{'label': 'Parc et programme en cours', 'value': '« 90 173 personnes détenues […] pour 63 303 places opérationnelles » (10/09/2026) ; programme de 2018 : « À ce jour, 26 établissements ont été livrés pour un total de 7 684 places brutes » (5 711 nettes)', 'source': 'PAP 2027, mission Justice (programme 107)', 'url': 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128243/file/x.pdf'}, {'label': 'Retards', 'value': "« Le calendrier initial est désormais largement hors d'atteinte »", 'source': 'Sénat, avis n° 145 (2025-2026), administration pénitentiaire', 'url': 'https://www.senat.fr/rap/a25-145-6/a25-145-6_mono.html'}]
PRIS_NOTE='Valeur centrale au seul coût de fonctionnement (construction exclue), même règle pour les quatre candidats qui proposent des places (arbitrage du 27/10/2026) ; construction en borne basse. Verdict « sous conditions » pour toutes les fiches prisons (capacités à bâtir).'
m=M('zemmour','prisons'); assert m.pop('a_confirmer') and m.pop('confirm_why')
m['verdict']='sous_conditions'; m['obstacle']=PRIS_OB+' Calendrier non publié.'; m['proposal']='Construire rapidement 100 000 places de prison supplémentaires, en constructions simples.'
k=m['claude']; a0='Indicatif, hors total, même règle'; assert k['formula'].startswith(a0); k['formula']=k['formula'].replace(a0,'Même règle')
k['inputs']=[i for i in k['inputs'] if i['label']!='Proposition']+[{'label': 'Proposition', 'value': '« construire 100 000 places de prison très vite » (transcription, 34:25) ; « on fait des constructions simples »', 'source': 'Les Incorrectibles (25/10/2026), émission en accès libre et transcription de la plateforme', 'url': 'https://lesincorrectibles.substack.com/p/eric-zemmour-la-france-face-au-chaos-1'}, {'label': 'Reprise de presse', 'value': '« la construction rapide de 100 000 places de prison supplémentaires »', 'source': 'Entrevue (26/10/2026)', 'url': 'https://entrevue.fr/politique/on-va-vers-une-guerre-civile-eric-zemmour-alerte-sur-le-chaos-en-france/'}]+PRIS_IN
k['note']='Calendrier non publié. '+PRIS_NOTE
m=M('le-pen','prisons'); m['verdict']='sous_conditions'; m['obstacle']=PRIS_OB+' 1,0 Md€ inscrit dès 2027 au contre-budget.'
k=m['claude']; a0='Même règle que les places de Retailleau (construction exclue)'; assert k['formula'].startswith(a0)
k['formula']=k['formula'].replace(a0,'Même règle que les places de Retailleau, Lisnard et Zemmour (construction exclue)'); k['inputs']+=PRIS_IN; k['note']=PRIS_NOTE
m=M('lisnard','prisons'); m['verdict']='sous_conditions'; m['obstacle']=PRIS_OB+' Calendrier non publié.'
k=m['claude']; a0='Même règle que Le Pen (30 000 places) et Retailleau (10 000 places)'; assert k['formula'].startswith(a0)
k['formula']=k['formula'].replace(a0,'Même règle que Le Pen (30 000 places), Retailleau (10 000 places) et Zemmour (100 000 places)'); k['inputs']+=PRIS_IN; k['note']='Calendrier non publié. '+PRIS_NOTE
m=M('retailleau','securite'); assert m['verdict']=='bloque'; k=m['claude']; k['inputs']+=PRIS_IN
k['note']=k['note'].rstrip('.')+". Places de prison : capacités à bâtir, comme dans les autres fiches prisons : le programme de 15 000 places lancé en 2018 en a livré 7 684 brutes (5 711 nettes) ; 63 303 places opérationnelles pour 90 173 détenus au 10/09/2026. Cette partie relève de « sous conditions » ; le verdict de la fiche suit l'obstacle le plus fort, le pacte constitutionnel."
# assurance chômage : le chiffre du gouvernement de mai 2024 (3,6), repris par Attal dans la PPL n° 1791, est un chiffre de camp ; même réforme, même valeur (Unédic)
UNE_IN={'label': 'Chiffrage indépendant de la réforme de 2024', 'value': '4 à 5,4 Md€ par an à quatre-cinq ans ; « Dès 2027, les économies pourraient atteindre entre 3,2 et 4,4 milliards » (troisième année)', 'source': 'Unédic (11/06/2024), via franceinfo avec AFP', 'url': 'https://www.franceinfo.fr/economie/emploi/chomage/la-reforme-de-l-assurance-chomage-permettrait-jusqu-a-5-4-milliards-d-euros-d-economies-par-an_6597945.html'}
UNE_E={'source': 'Unédic (11/06/2024), via franceinfo avec AFP', 'year': 2024, 'value': "Réforme de 2024 : 4 à 5,4 Md€ d'économies par an à quatre-cinq ans ; 3,2 à 4,4 Md€ dès 2027", 'low_md': 3.2, 'high_md': 4.4, 'url': 'https://www.franceinfo.fr/economie/emploi/chomage/la-reforme-de-l-assurance-chomage-permettrait-jusqu-a-5-4-milliards-d-euros-d-economies-par-an_6597945.html'}
UNE_N="Estimation de l'Unédic faite avec les règles de 2024 ; les règles en vigueur ont changé depuis (convention de 2024-2025) : ordre de grandeur. Document original de l'Unédic non ouvert (lu via l'AFP)."
m=M('attal','travail'); n0=len(m['estimates']); m['estimates']=[e for e in m['estimates'] if e['url']!='https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf']; assert n0-len(m['estimates'])==2
m['estimates']+=[{'source': 'Gouvernement de G. Attal (mai 2024), repris dans la proposition de loi n° 1791 cosignée par le candidat (chiffre du camp)', 'year': 2024, 'value': "Affiliation 8 mois sur 20, durée maximale 15 mois : 3,6 Md€ d'économies par an", 'low_md': 3.6, 'high_md': 3.6, 'url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf'},UNE_E]
k=m['claude']; n0=len(k['inputs']); k['inputs']=[i for i in k['inputs'] if i['label']!='Réforme de 2024']; assert n0-len(k['inputs'])==1
k['inputs']=[UNE_IN,{'label': 'Chiffre du camp', 'value': "3,6 Md€ d'économies par an (gouvernement de G. Attal, mai 2024), repris dans la proposition de loi n° 1791 cosignée par le candidat", 'source': 'Assemblée nationale, PPL n° 1791 (16/09/2025)', 'url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf'}]+k['inputs']
SET('attal','travail',3.8,3.2,4.4,'Chiffrage indépendant de la réforme de 2024 (Unédic, juin 2024) : 4 à 5,4 Md€ en régime de croisière, 3,2 à 4,4 Md€ la troisième année ; appliquée au plus tôt en 2028, la réforme est dans sa troisième année en 2030 → milieu 3,8 (3,2 à 4,4), même réforme et même valeur que chez Retailleau. Le chiffre du gouvernement de mai 2024 (3,6), repris par le candidat dans la PPL n° 1791, est le chiffre du camp : hors médiane. Heures sup : 0.',method='médiane',note=k['note']+' '+UNE_N)
m=M('retailleau','chomage'); n0=len(m['estimates']); m['estimates']=[e for e in m['estimates'] if e['url']!='https://www.assemblee-nationale.fr/dyn/17/textes/l17b1791_proposition-loi.pdf']+[UNE_E]; assert n0==len(m['estimates'])
k=m['claude']; n0=len(k['inputs']); k['inputs']=[UNE_IN]+[i for i in k['inputs'] if i['label']!='Règles de juin 2024 (8 mois sur 20, 15 mois)']; assert n0==len(k['inputs'])
SET('retailleau','chomage',3.8,3.2,9.0,"Règles de juin 2024 : chiffrage indépendant de l'Unédic (juin 2024) : 4 à 5,4 Md€ en régime de croisière, 3,2 à 4,4 Md€ la troisième année ; appliquées au plus tôt en 2028, elles sont dans leur troisième année en 2030 → milieu 3,8 (même réforme, même valeur que chez Attal) ; le chiffre du gouvernement de mai 2024 (3,6), repris comme le sien par un autre candidat, et celui du camp (4 à 5) n'entrent pas dans la médiane. Ruptures conventionnelles limitées à 6 mois : dépenses de 9,1 Md€ en 2029 (Unédic) ; avec une durée moyenne d'≈ 11 mois après la réforme de 2023 (15 mois × 0,75), environ la moitié est versée après le 6e mois → ≈ +4,6 Md€ avant tout report vers les licenciements (non documenté) : en borne haute seulement (4,4 + 4,6 = +9,0). Plafonds (ruptures, hauts revenus) non publiés ; frontaliers : chiffre du camp seul (0,5-0,7), non compté. Borne basse : bas de la fourchette de l'Unédic (3,2)",note=k['note']+' '+UNE_N)

# --- review 26 : registre du 29/10 au soir (S121, S124, S107, S120, S074, S126) (29/10/2026)
k=M('retailleau','securite')['claude']; assert k['low']==-0.6
SET('retailleau','securite',-0.45,-1.2,-0.1,k['formula']+" ; borne basse avec la construction, même gabarit que les autres fiches prisons : 370 k€ la place (Sénat, cité par Montaigne) × 10 000 sur 5 ans ≈ 0,74 → −1,2",
    note=k['note'].replace("Construction exclue.","Construction exclue de la valeur centrale, comptée en borne basse comme dans les autres fiches prisons."))

# --- review 27 : veille d'actualité du 15 au 29/10 (29/10/2026) ; registre S016, S118, S122, S123, S002 et suivants (volet « Vie quotidienne » : life.py)
# décisions du porteur (29/10), les mêmes pour les 8 : seule compte une source qui parle pour le candidat (une seule reprise de presse qui ne
# le cite pas : registre) ; un document de parti publié avant la désignation du candidat ne vaut programme que repris par lui ; une demande au
# Gouvernement en place d'utiliser un outil existant (état d'urgence, couvre-feux, drones, militaires en garde statique) n'est pas une proposition
# de programme ; une ligne de moins de 1 Md€ ou sans paramètre publié va dans la liste « non compté »
# S016 : Lisnard, paramètre publié par son parti (28/10) : plus de 400 000 suppressions de postes ; même calcul que les 400 000 postes de Retailleau
LIS_ET="https://www.unenouvelleenergie.fr/david-lisnard-sur-cnews-et-europe-1-je-ne-suis-pas-candidat-pour-un-poste-je-viens-pour-redresser-le-pays/"
m=M('lisnard','fonction'); k=m['claude']; assert k.pop('nc') is True and k['central']==0
SET('lisnard','fonction',8.6,5.2,12.3,POST+" ; 400 000 postes × 70 % × 30,8 k€ ≈ +8,6 Md€ (même calcul que les 400 000 postes de Retailleau). Borne basse : un départ à la retraite sur trois non remplacé (144 000 par an, DGAFP 2025) sur 3,5 ans ≈ +5,2 ; borne haute : plan entièrement réalisé en 2030, 400 000 × 30,8 k€ ≈ +12,3. Agences, ARS et DREAL : économie propre non publiée, non comptée en plus des postes",method='ascendant',
    proposal="Supprimer plus de 400 000 postes publics sur le mandat (≈ 700 000 postes réorganisés, soit ≈ 12 % des effectifs, dont 200 000 à 300 000 agents redéployés vers le terrain), en commençant par les fonctions administratives, par le non-remplacement d'une partie des ≈ 500 000 départs annuels (toutes causes ; dont ≈ 144 000 départs à la retraite de fonctionnaires) ; supprimer agences, ARS et DREAL.",
    claimed="Plus de 400 000 suppressions de postes (scénario du 27/10/2026), économie non chiffrée ; ventilation annoncée pour décembre",
    note="Paramètre publié par le parti du candidat le 28/10/2026 (scénario présenté à la télévision le 27/10) ; à revoir avec la ventilation annoncée pour décembre. Hors coût des indemnités et des redéploiements. Les ≈ 500 000 sorties annuelles de la fonction publique (DGAFP) rendent l'objectif atteignable par les seuls départs.")
k['inputs']=[IN_POST,{'label': 'Scénario du candidat', 'value': "« un objectif de réduction d'environ 12 % des effectifs publics, soit un ordre de grandeur de 700 000 postes concernés » ; « plus de 400 000 suppressions de postes et le redéploiement de 200 000 à 300 000 agents vers les missions de terrain »", 'source': "Nouvelle Énergie, compte rendu d'« Objectif Élysée 2027 » (CNews et Europe 1, 27/10/2026 ; publié le 28/10)", 'url': LIS_ET}]+[i for i in k['inputs'] if i['label']!=IN_POST['label']]
sl=C['lisnard']['sim']; assert sl['fonctionnaires']=="Une partie des ≈ 500 000 départs annuels (toutes causes) non remplacés ; ARS et DREAL supprimées."
sl['fonctionnaires']="Plus de 400 000 postes publics supprimés sur le mandat, au fil des ≈ 500 000 départs annuels (toutes causes) ; ARS et DREAL supprimées."
# Lisnard, immigration : objectif chiffré d'entrées légales (27/10), texte seulement
m=M('lisnard','aides5'); a0="Titres de séjour divisés par 8 ; "; assert m['proposal'].startswith(a0)
m['proposal']="Objectif de 80 000 entrées légales par an, visas étudiants compris (27/10/2026 ; programme : titres de séjour divisés par huit) ; "+m['proposal'][len(a0):]
m['claude']['inputs'].append({'label': 'Objectif du 27/10/2026', 'value': "« un objectif de 80 000 entrées par an, visas étudiants compris »", 'source': "Nouvelle Énergie, compte rendu d'« Objectif Élysée 2027 » (28/10/2026)", 'url': LIS_ET})
# Le Pen, retraites : réforme présentée le 17/11 (S002), reconfirmée le 15/10 ; chiffrage inchangé
EU1510='https://www.europe1.fr/politique/en-direct-interdiction-du-voile-ia-exclusion-des-eleves-responsables-de-degradations-ce-quil-faut-retenir-de-linterview-de-marine-le-pen-dans-objectif-elysee-2027-1151948'
M('le-pen','retraites')['claude']['inputs'].append({'label': 'Reconfirmation (15/10/2026)', 'value': "réforme présentée le 17 novembre : « un âge légal de départ à 60 ans avec 40 annuités » pour ceux qui ont commencé avant 20 ans ; les autres « iraient progressivement jusqu'à 62 ans avec 42 annuités »", 'source': 'Europe 1, Objectif Élysée 2027 (15/10/2026)', 'url': EU1510})
# S123 : impôts de production sur les rendements officiels (C3S 2026, CCSS ; CFE 2025, DGCL), CVAE à 0 chez tous ; un chiffrage qui reprend
# les lignes d'un camp est un chiffre du camp (S093) ; impôt sur les sociétés récupéré : point de registre commun aux quatre candidats
CCSS="https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/CCSS/2026/CCSS-octobre-2026_assemble_VDEF.pdf"
IN_C3S={"label": "Rendement de la C3S (prévision 2026)", "value": "5 364 M€ en 2026 (5 337 en 2025, 5 466 prévus en 2027)", "source": "Rapport à la Commission des comptes de la Sécurité sociale, octobre 2026, fiche 1.4, tableau 2 (p. 61)", "url": CCSS}
IN_CFE={"label": "Produit de la CFE (2025, données provisoires)", "value": "8 380,55 M€, toutes collectivités, +4,4 % sur 2024", "source": "DGCL, BIS n° 209, « La fiscalité directe locale en 2025 », tableau 1 (données DGFiP, REI) ; PDF : copie de l'AMF", "url": "https://www.collectivites-locales.gouv.fr/actualites/bis-209-la-fiscalite-directe-locale-en-2025"}
IN_CV={"label": "CVAE supprimée d'ici 2030 par la loi actuelle", "value": "LF 2025, confirmée en LF 2026 (règle commune : comptée chez personne)", "source": "Légifiscal", "url": CV['url']}
PRODF="Rendements officiels : C3S 5,36 Md€ (prévision 2026, CCSS) + CFE 8,38 Md€ (produit 2025, DGCL) = −13,7 Md€ ; CVAE : 0 (déjà supprimée par la loi en 2030, règle commune). Borne basse −14,2 : C3S prévue en 2027 (5,47) + CFE 2025 accrue de sa hausse de 2025 (+4,4 %) ; borne haute −13,4 : rendements de l'année précédente (C3S 2025 5,34 + CFE 2024 8,03). Produit brut de la CFE : les dégrèvements payés par l'État (qui disparaîtraient) et les frais de gestion perçus par l'État (perdus) ne sont pas chiffrés ici et jouent en sens contraire"
PRODN="Coût brut, comme pour toutes les fiches impôts de production (Le Pen, Zemmour, Lisnard, Retailleau) : l'impôt sur les sociétés récupéré quand la C3S et la CFE, déductibles, disparaissent n'est compté chez personne en attendant la vérification de la façon dont l'évaluation des voies et moyens, l'IPP, l'Institut Montaigne et la Cour des comptes présentent ce coût (registre)."
m=M('le-pen','production'); k=m['claude']; assert k['central']==-13 and len(m['estimates'])==2
m['estimates']=[e for e in m['estimates'] if 'francebudget' not in e['url']]; assert len(m['estimates'])==1
m['estimates'][0]['source']="Institut de l'Entreprise (reprend les lignes du contre-budget : chiffre du camp)"
SET('le-pen','production',-13.7,-14.2,-13.4,PRODF,method='ascendant',
    note="Le contre-budget compte aussi 4,27 Md€ de « retour d'IS lié à la baisse des impôts de production » : non compté. "+PRODN,
    inputs=[IN_C3S,IN_CFE,IN_CV,{"label": "Chiffre du camp", "value": "CFE 8,1 + C3S 5,3 + CVAE 3,7 = 17,1 Md€ (contre-budget 2027, repris par l'Institut de l'Entreprise)", "source": "Groupe RN, Contre-budget 2027 (p. 6)", "url": "https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf"},
            {"label": "Reconfirmation (15/10/2026)", "value": "« une baisse de 20 milliards d'euros des impôts de production »", "source": "Europe 1, Objectif Élysée 2027 (15/10/2026)", "url": EU1510}])
m=M('zemmour','production'); k=m['claude']; assert m.get('a_confirmer') and k['central']==-13
SET('zemmour','production',-13.7,-14.2,-13.4,"Même calcul que Le Pen : "+PRODF[0].lower()+PRODF[1:],method='ascendant',
    note="Hors total. Version 2022 (baisse de 30 Md€) gardée en note : avec la même règle (CVAE retirée, sans impôt sur les sociétés récupéré), elle vaudrait −26,4 (30,4 − 4). "+PRODN,
    inputs=[IN_C3S,IN_CFE,IN_CV]+[i for i in k['inputs'] if i['label']=='Impôts visés'])
m=M('lisnard','impots'); k=m['claude']; assert k['central']==-5.1
n0=len(m['estimates']); m['estimates']=[e for e in m['estimates'] if 'economiematin' not in e['url']]; assert len(m['estimates'])==n0-1
SET('lisnard','impots',-5.4,-5.5,-5.3,"C3S : 5,36 Md€ (prévision 2026, CCSS, même base que Le Pen, Zemmour et Retailleau) → −5,4 ; borne basse : prévision 2027 (5,47) ; borne haute : 2025 (5,34). CVAE : 0 (déjà supprimée par la loi)",method='ascendant',
    inputs=[IN_C3S]+[i for i in k['inputs'] if 'economiematin' not in i['url']],note=k['note'].rstrip('.')+". "+PRODN)
m=M('retailleau','production'); k=m['claude']; assert k['central']==-10
n0=len(k['inputs']); k['inputs']=[IN_C3S if i['label']=='Rendement de la C3S' else i for i in k['inputs']]; assert IN_C3S in k['inputs'] and len(k['inputs'])==n0
SET('retailleau','production',-10.1,-16,-8,"C3S 5,36 (rendement officiel 2026, CCSS, même base que Le Pen, Zemmour et Lisnard) + forfait social 2,8 + CFE industrielle 1,9 (détail du camp) = −10,1 Md€ (CVAE retirée : déjà supprimée par la loi ; heures au-delà de 1 623 heures exonérées : fiche à part)",method='ascendant',
    note=k['note'].rstrip('.')+". Détail du camp (forfait social, CFE industrielle) lu seulement sur un agrégateur : source officielle à trouver (registre). "+PRODN)
k=M('retailleau','cotisations')['claude']; a0="(C3S 5,3 + CVAE 4,3 + forfait social 2,8 + CFE 1,9 = 14,3)"; assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"(C3S 5,4 au rendement officiel de 2026 + CVAE 4,3 + forfait social 2,8 + CFE 1,9 = 14,4)")
# S122 : réforme de l'assurance chômage de 2024 (Attal, Retailleau), note originale de l'Unédic ouverte ; les mesures de ce projet déjà appliquées
# par la convention de 2024 (droit en vigueur) sont retirées : 3,2-4,4 la troisième année − 1,03 = 2,2-3,4, milieu 2,8, même valeur pour les deux
UNE_PDF="https://s3.eusc-de-east-1.amazonaws.eu/unedic-eks-prod-cms/2024/06/11/Situation-financire-Assurance-chmage-2024-2027_uid_66685e6c4612b.pdf"
UNE_EI="https://s3.eusc-de-east-1.amazonaws.eu/unedic-eks-prod-cms/2025/02/25/Etude-d-impact-de-la-convention-d-assurance-chomage-du-15-novembre-2024_uid_67bd15ee824c1.pdf"
UNE_IN2=[{"label": "Chiffrage indépendant de la réforme de 2024", "value": "« entre 3,2 Md€ et 4,4 Md€ en 2027 » (troisième année) ; « entre 4,0 Md€ et 5,4 Md€ » par an en régime de croisière (4 à 5 ans)", "source": "Unédic, Situation financière de l'Assurance chômage pour 2024-2027 (11/06/2024), encadré p. 11 (aussi rapporté par franceinfo avec AFP)", "url": UNE_PDF},
         {"label": "Mesures déjà en vigueur (convention de 2024)", "value": "2027 : bornes de la filière seniors −135, maintien des droits −30, mensualisation −265, cumul avec une activité non salariée −575, second versement de l'ARCE −25 = −1 030 M€ ; 1,5 Md€ en régime de croisière pour toute la convention", "source": "Unédic, étude d'impact de la convention d'assurance chômage du 15 novembre 2024 (25/02/2025), p. 10", "url": UNE_EI}]
UNE_E2={'source': 'Unédic (11/06/2024)', 'year': 2024, 'value': "Réforme de 2024 : 4 à 5,4 Md€ d'économies par an à quatre-cinq ans ; 3,2 à 4,4 Md€ dès 2027 ; dont 1,03 Md€ (troisième année) déjà appliqués par la convention de 2024", 'low_md': 2.2, 'high_md': 3.4, 'url': UNE_PDF}
UNE_N2="Note de l'Unédic du 11/06/2024 ouverte ; les mesures de ce projet déjà appliquées par la convention de 2024 (bornes seniors, maintien des droits, mensualisation, cumul avec une activité non salariée, ARCE) sont retirées, à leur troisième année (1,03 Md€, étude d'impact de l'Unédic de février 2025) : ordre de grandeur, les paramètres de 2024 et ceux de la convention diffèrent un peu et les mesures interagissent. Économies sur les points de retraite complémentaire citées par l'Unédic : transfert entre administrations, non compté."
UNE_F="Réforme de 2024 (Unédic, 11/06/2024) : 3,2 à 4,4 Md€ la troisième année ; appliquée au plus tôt en 2028, elle est dans sa troisième année en 2030. Moins les mesures de ce projet déjà en vigueur par la convention de 2024 (bornes seniors, maintien, mensualisation, cumul avec une activité non salariée, ARCE), à leur troisième année (Unédic, février 2025 : 1,03 Md€) → 2,2 à 3,4, milieu 2,8 (même réforme, même valeur chez Attal et Retailleau)"
for cid,mid in (('attal','travail'),('retailleau','chomage')):
    m=M(cid,mid); k=m['claude']; assert k['central']==3.8 and UNE_N in k['note'], (cid,mid)
    n0=len(m['estimates']); m['estimates']=[e for e in m['estimates'] if e!=UNE_E]+[UNE_E2]; assert len(m['estimates'])==n0
    n0=len(k['inputs']); k['inputs']=UNE_IN2+[i for i in k['inputs'] if i!=UNE_IN]; assert len(k['inputs'])==n0+1
    k['note']=k['note'].replace(UNE_N,UNE_N2).replace("Estimation de l'Unédic faite avec les règles de 2024 ; les règles en vigueur ont changé depuis (convention de 2024-2025) : ordre de grandeur. ","")
    assert 'franceinfo.fr/economie/emploi/chomage' not in json.dumps(m['estimates'])+json.dumps(k['inputs'])
SET('attal','travail',2.8,2.2,3.4,UNE_F+". Le chiffre du gouvernement de mai 2024 (3,6), repris par le candidat dans la PPL n° 1791, est le chiffre du camp : hors médiane. Heures sup : 0.")
SET('retailleau','chomage',2.8,2.2,8.0,UNE_F+" ; le chiffre du gouvernement de mai 2024 (3,6), repris comme le sien par un autre candidat, et celui du camp (4 à 5) n'entrent pas dans la médiane. Ruptures conventionnelles limitées à 6 mois : dépenses de 9,1 Md€ en 2029 (Unédic) ; avec une durée moyenne d'≈ 11 mois après la réforme de 2023 (15 mois × 0,75), environ la moitié est versée après le 6e mois → ≈ +4,6 Md€ avant tout report vers les licenciements (non documenté) : en borne haute seulement (3,4 + 4,6 = +8,0). Plafonds (ruptures, hauts revenus) non publiés ; frontaliers : chiffre du camp seul (0,5-0,7), non compté. Borne basse : bas de la fourchette (2,2)")
# listes « non compté » : nouvelles mesures sans paramètre publié, transfert entre administrations, lignes sous 1 Md€ (même règle pour tous)
for cid,txt in (('le-pen',"recentralisation de l'aide sociale à l'enfance par l'État, rebaptisée « aide sociale à la famille », et ministère de plein exercice (transfert entre administrations, sans dépense nouvelle publiée : sans effet sur le solde public), fin ou baisse de l'aide à l'Ukraine (« nous n'avons plus les moyens » d'une aide qui « nous a coûté, en engagement, 6 milliards d'euros par an » selon la candidate, 15/10/2026 ; niveau non publié, même lecture que la hausse de l'aide de Glucksmann, non chiffrable ; matériels livrés : 0,94 Md€ en 2025 selon le ministère des Armées), trains gratuits pour les 18-25 ans sur les places invendues de la SNCF (paramètres non publiés)"),
                ('attal',"garantie universelle des loyers et nouvelles résidences universitaires pour les étudiants et les jeunes actifs (paramètres non publiés)")):
    t0=C[cid]['claude_total']; t0['missing']=(t0.get('missing','')+', '+txt).strip(', ')
t0=C['lisnard']['claude_total']; a0=", à confirmer en 2026 : "; assert t0['missing'].count(a0)==1
t0['missing']=t0['missing'].replace(a0,", impôt résidentiel universel payé par tous les habitants (taux, assiette et baisses en contrepartie non publiés), réforme de l'assurance chômage pour réduire les dépenses (non détaillée), budgets revus « à partir de zéro » (montant non publié)"+a0)
# S118 : postes d'enseignants du projet de budget 2027 (chiffre officiel : 1 588 suppressions nettes), même libellé pour Attal et Glucksmann ;
# sous 1 Md€ et position sur le budget en discussion du Gouvernement en place : pas de fiche
S118L="annulation des 1 588 suppressions nettes de postes d'enseignants du projet de budget 2027 (≈ 0,1 Md€, sous 1 Md€)"
for cid,a0 in (('attal',"annulation des suppressions de postes d'enseignants du budget 2027 (sous 1 Md€)"),('glucksmann',"annulation des suppressions de postes de l'Éducation nationale du budget 2027 (sous 1 Md€)")):
    t0=C[cid]['claude_total']; assert t0['missing'].count(a0)==1, cid; t0['missing']=t0['missing'].replace(a0,S118L)

# --- review 28 : agences, impôt sur les sociétés récupéré, prix des carburants (29/10/2026) ; registre S145, S139, S081
# S145 : suppression ou fusion de la plupart des agences et opérateurs (missions reprises par l'État) : même valeur pour les trois candidats qui la
# proposent (Le Pen, Retailleau, Lisnard), tirée du seul chiffrage indépendant de ce périmètre (commission d'enquête du Sénat, rapport n° 807, 2025) :
# fonctions support des opérateurs 2,7 Md€ (10 % des charges de personnel, 14 Md€, et de fonctionnement, 13,2 Md€), réduites de 20 % = 0,54 Md€.
# Double compte vérifié : ces 0,54 comprennent des économies de personnel, déjà comptées dans les postes supprimés de chaque plan (agents des
# agences compris) ; on ne garde que la part hors personnel, la même pour les trois : 0,54 × 13,2/27,2 = 0,26 (borne basse 0, réduction jugée
# « très volontariste » par le Sénat ; borne haute 1,06 = 8 % des 13,2 Md€ de fonctionnement). Montants des camps (RN 3,4 Md€ en 2027, Retailleau
# 12,5 Md€ en 2032) : chiffres de camp, non comptés au-delà. Philippe (« regrouper les opérateurs », sans source de 2026) et Zemmour (agences
# nommées, autre périmètre) : registre, rien de compté.
SEN807="https://www.senat.fr/rap/r24-807-1/r24-807-122.html"
AGF="agences et opérateurs supprimés ou fusionnés, missions reprises : 0,26 (valeur commune : part hors personnel, 13,2 Md€ de fonctionnement sur 27,2 Md€ de charges, de l'économie chiffrée par la commission d'enquête du Sénat en 2025 sur les fonctions support des opérateurs, 2,7 Md€ réduits de 20 % = 0,54 ; la part de personnel est dans les postes supprimés)"
IN_AG={"label":"Agences et opérateurs : économie chiffrée par le Sénat","value":"fonctions support des opérateurs (hors universités et recherche) : 10 % des charges de personnel (≈ 14 Md€) et de fonctionnement (13,2 Md€), soit 2,7 Md€ ; « une réduction de 20 % du coût des fonctions support, ce qui paraît très volontariste […], apporterait donc une économie de l'ordre de 540 millions d'euros » ; −8 % des charges de personnel et de fonctionnement : 2,2 Md€, « pas réellement à missions constantes »","source":"Sénat, commission d'enquête sur les agences, opérateurs et organismes consultatifs de l'État, rapport n° 807 (2024-2025)","url":SEN807}
AGN="Agences : valeur commune de 0,26 Md€, la même chez Le Pen, Retailleau et Lisnard : part hors personnel (13,2 Md€ de fonctionnement sur 27,2 Md€ de charges) de l'économie chiffrée par la commission d'enquête du Sénat en 2025 (fonctions support des opérateurs réduites de 20 % : 0,54 Md€), la part de personnel étant déjà dans les postes supprimés ; borne basse 0 (réduction jugée « très volontariste » par le Sénat) ; borne haute 1,06 (−8 % des 13,2 Md€ de fonctionnement des opérateurs). Le montant annoncé par le camp est un chiffre de camp, non compté au-delà."
RNCB="https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf"
# Le Pen : le nombre de postes (≈ 200 000) n'est donné par aucune source qui parle pour la candidate (contre-budget, site du RN, entretiens de
# Le Pen ou de Bardella) : seul un site (FranceTransactions, 6/10/2026) rapporte 85 000 postes dans les agences et 116 000 dans les collectivités
# d'ici 2032 d'après le député J.-P. Tanguy. Même règle que pour Lisnard avant le 28/10 : partie postes non chiffrable, fourchette indicative en
# note, hors total. La partie agences garde la valeur commune (même mesure, même valeur chez les trois : règle n° 1).
WEAK.append('francetransactions.com')
m=M('le-pen','etat'); k=m['claude']; assert k['formula']==POST+" ; 200 000 postes × 70 % × 30,8 k€ = 4,3 + agences ≈ 0,7 → +5 Md€" and k['central']==5
assert m['proposal']=="Supprimer la plupart des agences, ~200 000 postes publics, fin des intercommunalités et métropoles." and m['claimed_md']==20.7
SET('le-pen','etat',0.26,0,1.06,"Agences et opérateurs supprimés ou fusionnés, missions reprises : 0,26 Md€ (valeur commune : part hors personnel, 13,2 Md€ de fonctionnement sur 27,2 Md€ de charges, de l'économie chiffrée par la commission d'enquête du Sénat en 2025 sur les fonctions support des opérateurs, 2,7 Md€ réduits de 20 % = 0,54) ; borne basse 0, borne haute 1,06. Postes : non chiffrable, hors total (nombre non publié par une source qui parle pour la candidate : le contre-budget n'en donne pas et n'inscrit qu'un « ajustement des effectifs » des collectivités de 0,8 Md€ en 2027, chiffre du camp sous 1 Md€, non compté) ; fourchette indicative en note, même règle que pour Lisnard avant la publication de son nombre de postes",method='ascendant',
    proposal="Supprimer la plupart des agences et opérateurs de l'État, réduire les effectifs publics par le non-remplacement de départs (nombre de postes non publié par la candidate), fin des intercommunalités et métropoles.",
    claimed="Agences et opérateurs : 3,4 Md€ en 2027 ; effectifs des collectivités : 0,8 Md€ en 2027 (contre-budget 2027 du groupe RN, sans nombre de postes)",
    note="Postes, indicatif (hors total) : si les ≈ 201 000 postes non renouvelés d'ici 2032 (85 000 dans les agences et organismes, 116 000 dans les collectivités), rapportés par un seul site d'après le député J.-P. Tanguy lors de la présentation du contre-budget (6/10/2026), étaient repris par la candidate, la règle commune donnerait ≈ +4,3 Md€ en 2030 (200 000 × 70 % × 30,8 k€), jusqu'à +6,2 si le plan était entièrement réalisé. "+AGN+" Contre-budget du RN : « suppressions et réinternalisations d'agences et d'opérateurs » 3,4 Md€ en 2027, sans liste. Le simulateur francebudget.fr (13,5 Md€ en 2032) ne sert plus de borne (source faible).")
m['claimed_md']=4.2
n0=len(k['inputs']); k['inputs']=[IN_AG if i['label']=="Agences à missions constantes / −8 %" else i for i in k['inputs']]; assert IN_AG in k['inputs'] and len(k['inputs'])==n0
k['inputs']+=[{"label":"Lignes du contre-budget (2027)","value":"« Suppressions et réinternalisations d'agences et d'opérateurs » 3,400 Md€ ; « Ajustement des effectifs à la suite de la rationalisation des compétences des collectivités » 0,800 Md€ ; aucun nombre de postes","source":"Groupe RN à l'Assemblée nationale, contre-budget 2027 (annexe, « Postes d'économies et de dépenses »)","url":RNCB},
    {"label":"Nombre de postes rapporté (non retenu)","value":"« Jean-Philippe Tanguy chiffre à 85 000 le nombre de postes qui ne seraient pas renouvelés » dans les agences et organismes d'ici 2032 ; « Le parti estime pouvoir ne pas renouveler 116 000 postes dans les collectivités territoriales d'ici 2032 » ; seule source trouvée, ne cite pas la candidate","source":"FranceTransactions (6/10/2026), compte rendu de la présentation du contre-budget","url":"https://www.francetransactions.com/actus/actualites-socio-economiques/proposition-rn-budget-2027.html"}]
sp=C['le-pen']['sim']; assert sp['fonctionnaires']=="Au moins 200 000 postes supprimés en cinq ans (collectivités, agences, organismes)."
sp['fonctionnaires']="Suppression de la plupart des agences et non-remplacement de départs dans les agences et les collectivités (nombre de postes non publié par la candidate)."
t0=C['le-pen']['claude_total']; t0['missing']+=", postes publics non remplacés (nombre non publié par la candidate ; ≈ 201 000 d'ici 2032 selon un seul site citant un député RN : fourchette indicative dans la fiche), agences et opérateurs au-delà de la valeur commune (3,4 Md€ en 2027, chiffre du camp)"
# Retailleau : même valeur pour les agences ; bornes de la partie postes calculées comme pour les 400 000 postes de Lisnard
RFP="https://www.avecretailleau.fr/api/media/file/20261011_Fiches_presse_comptes_publics_mise_en_page%20(1).pdf"
m=M('retailleau','etat'); k=m['claude']; assert k['formula']==POST+" ; 400 000 postes × 70 % × 30,8 k€ = 8,6 + agences 1,6 + carence 0,1 ≈ +10,3 Md€" and m['claimed']=="25 Md€ (400 000 départs non remplacés) + 12,5 Md€ (agences), cumulés d'ici 2032"
SET('retailleau','etat',9.0,5.3,13.5,POST+" ; 400 000 postes × 70 % × 30,8 k€ = 8,62 + "+AGF+" + 3 jours de carence 0,11 ≈ +9,0 Md€. Bornes de la partie postes comme pour les 400 000 postes de Lisnard : un départ à la retraite sur trois non remplacé sur 3,5 ans (5,17), plan entièrement réalisé en 2030 (12,3) ; agences 0 à 1,06 ; d'où 5,3 à 13,5",method='ascendant',
    claimed="25 Md€ (400 000 départs non remplacés) et 12,5 Md€ (agences et opérateurs) par an en 2032",
    note="Camp (fiche 3 du plan du 12/10/2026, niveaux de 2032) : postes 25 Md€ ; agences 12,5 Md€ (contrats non renouvelés et départs volontaires des opérateurs 5, structures 4, concours recentrés 3,5) ; carence surévaluée (3 Md€ annoncés, 0,1 mesuré). "+AGN)
n0=len(k['inputs']); k['inputs']=[IN_AG if i['label']=='Agences' else i for i in k['inputs']]; assert IN_AG in k['inputs'] and len(k['inputs'])==n0
k['inputs'].append({"label":"Agences et opérateurs (fiche 3 du plan)","value":"« Les 1 153 agences, comités et opérateurs (Sénat, rapport n° 807, 2025) supprimés ou rapatriés » ; contrats non renouvelés et départs volontaires, hors départs en retraite (opérateurs) 5,0 + agences et opérateurs : structures (4), concours recentrés (3,5) 7,5 = 12,5 Md€ en 2032","source":"Fiches presse du camp (12/10/2026), fiche 3","url":RFP})
t0=C['retailleau']['claude_total']; t0['missing']+=", agences et opérateurs au-delà de la valeur commune (contrats non renouvelés et départs volontaires 5, structures 4, concours recentrés 3,5 ; niveaux 2032, chiffres du camp)"
# Lisnard : même valeur pour les agences (ARS, DREAL, DDTM nommées : missions reprises, pas d'économie propre publiée ni de chiffrage indépendant)
m=M('lisnard','fonction'); k=m['claude']; f0=k['formula']; assert k['central']==8.6 and f0.endswith("400 000 × 30,8 k€ ≈ +12,3. Agences, ARS et DREAL : économie propre non publiée, non comptée en plus des postes")
for a0 in (" ≈ +8,6 Md€ (même calcul que les 400 000 postes de Retailleau)","≈ +5,2 ; borne haute"): assert f0.count(a0)==1, a0
SET('lisnard','fonction',8.9,5.2,13.4,f0.replace(" ≈ +8,6 Md€ (même calcul que les 400 000 postes de Retailleau)"," = 8,62 (même calcul que les 400 000 postes de Retailleau) + "+AGF+" ≈ +8,9 Md€")
    .replace("≈ +5,2 ; borne haute","≈ +5,2, agences 0 ; borne haute")
    .replace("≈ +12,3. Agences, ARS et DREAL : économie propre non publiée, non comptée en plus des postes","≈ +12,3, + agences 1,06 = 13,4. ARS, DREAL et DDTM nommées par le candidat : missions reprises, ni économie propre publiée ni chiffrage indépendant au-delà de la valeur commune"),
    note=k['note']+" "+AGN)
k['inputs']+=[IN_AG,{"label":"Agences visées","value":"« on supprimera l'essentiel de ces machins. Il faudra garder quelques agences qui sont des garantes de l'indépendance » (Le Crayon, 11/10/2026) ; « environ 1 200 organismes publics ont été créés en vingt-cinq ans » ; sont nommées les directions régionales de l'environnement, les directions départementales des territoires et de la mer et les agences régionales de santé","source":"Nouvelle Énergie, « Quelles économies propose David Lisnard ? » (mis à jour le 16/10/2026)","url":"https://www.unenouvelleenergie.fr/questions/quelles-economies-david-lisnard-propose-t-il-et-ou-exactement/"}]
# S139 : règle générale, dans les deux sens et pour les 8 : un prélèvement sur les entreprises déductible du bénéfice imposable est compté net de
# l'impôt sur les sociétés qu'il fait varier, à 20 % (17,5 % en borne), en entier en 2030, sauf si le chiffrage retenu est déjà net. Tous les
# chiffrages publiés trouvés le comptent ainsi (Gouvernement : PLF 2021, 2023 et 2024 ; Cour des comptes et CPO 2025 ; Institut Montaigne 2022 et
# 2024 ; CAE 2019), comme l'impôt sur le revenu récupéré des fiches CSG. Pas pour l'impôt sur les sociétés lui-même ni pour un impôt non déductible
# (TVA, récupérée par les entreprises). Inventaire des fiches : registre S139 et PR.
EVP24="https://www.assemblee-nationale.fr/dyn/content/download/705211/file/Evaluations%20pr%C3%A9alables%20des%20articles%20du%20projet%20de%20loi.pdf"
CPO25="https://www.ccomptes.fr/sites/default/files/2025-09/20250922-Tracer-cadre-fiscal-et-social-pluriannuel%20pour-industrie-francaise.pdf"
IN_IS=[{"label":"Méthode du Gouvernement (étalement de la suppression de la CVAE)","value":"« Les impôts de production étant déductibles du résultat imposable, le coût net pour l'État de la présente mesure tient compte de l'impact sur les recettes d'impôt sur le revenu (IR) et d'impôt sur les sociétés (IS), via l'application d'un taux moyen d'IR/IS de 20 % » ; 70 % de l'effet dès la première année (« cinquième acompte »)","source":"Projet de loi de finances pour 2024, évaluations préalables, article 8 (p. 196)","url":EVP24},
       {"label":"Suppression de la C3S (Conseil des prélèvements obligatoires)","value":"effet brut −5 361 M€ ; retour d'impôt sur les sociétés +938 M€ (taux effectif avant crédits d'impôt de 17,5 %) ; effet net −4 423 M€","source":"Conseil des prélèvements obligatoires (Cour des comptes), « Tracer un cadre fiscal et social pluriannuel pour l'industrie française », septembre 2025, p. 134-135, tableau 15","url":CPO25}]
IN_ISC={"label":"Cotisations patronales : retour d'impôt sur les sociétés (Conseil des prélèvements obligatoires)","value":"« Lorsque l'incidence porte sur les entreprises, l'effet retour sur l'impôt sur les sociétés est calculé en utilisant le taux implicite moyen de 17,5 % avant crédit d'impôts » ; tableau 18 : déduction de cotisations patronales sur les heures supplémentaires, 860 M€, retour d'impôt sur les sociétés jusqu'à 151 M€","source":"Conseil des prélèvements obligatoires (Cour des comptes), septembre 2025, p. 137-138","url":CPO25}
ISR="impôt sur les sociétés récupéré : ces prélèvements sont déductibles du bénéfice imposable, et tous les chiffrages publiés trouvés comptent ce retour (Gouvernement, Cour des comptes, Institut Montaigne, Conseil d'analyse économique) ; règle commune, la même dans les deux sens pour tout prélèvement déductible : 20 % (taux retenu par le Gouvernement, l'Institut Montaigne et le CAE ; 17,5 %, taux de la Cour des comptes, en borne basse), en entier en 2030, comme l'impôt sur le revenu récupéré des fiches CSG"
ISN="Coût net de l'"+ISR+"."
def _isnet(cid,mid,c,l,h,f,note=None,inputs=IN_IS):
    k=M(cid,mid)['claude']; assert PRODN in k['note'], (cid,mid)
    SET(cid,mid,c,l,h,f,note=(note or k['note']).replace(PRODN,ISN)); k['inputs']=k['inputs']+inputs
PRODF2="Rendements officiels : C3S 5,36 Md€ (prévision 2026, CCSS) + CFE 8,38 Md€ (produit 2025, DGCL) = 13,74, moins l'impôt sur les sociétés récupéré (20 %, règle commune) = −11,0 Md€ ; CVAE : 0 (déjà supprimée par la loi en 2030, règle commune). Borne basse −11,7 : C3S prévue en 2027 (5,47) + CFE 2025 accrue de sa hausse de 2025 (+4,4 %) = 14,22, impôt récupéré au taux de la Cour des comptes (17,5 %) ; borne haute −10,7 : rendements de l'année précédente (C3S 2025 5,34 + CFE 2024 8,03 = 13,36), impôt récupéré à 20 %. Produit brut de la CFE : les dégrèvements payés par l'État (qui disparaîtraient) et les frais de gestion perçus par l'État (perdus) ne sont pas chiffrés ici et jouent en sens contraire"
k=M('le-pen','production')['claude']; a0="Le contre-budget compte aussi 4,27 Md€ de « retour d'IS lié à la baisse des impôts de production » : non compté. "; assert k['note'].startswith(a0) and k['central']==-13.7
_isnet('le-pen','production',-11.0,-11.7,-10.7,PRODF2,note=k['note'].replace(a0,"Le contre-budget compte 4,27 Md€ de « retour d'IS lié à la baisse des impôts de production » (taux normal de 25 % appliqué à 17,1 Md€, CVAE comprise) : chiffre du camp, non retenu ; la fiche compte ce retour avec la règle commune. "))
k=M('zemmour','production')['claude']; a0="(CVAE retirée, sans impôt sur les sociétés récupéré), elle vaudrait −26,4 (30,4 − 4)"; assert a0 in k['note'] and k['central']==-13.7
_isnet('zemmour','production',-11.0,-11.7,-10.7,"Même calcul que Le Pen : "+PRODF2[0].lower()+PRODF2[1:],note=k['note'].replace(a0,"(CVAE retirée, impôt sur les sociétés récupéré à 20 %), elle vaudrait −21,1 ((30,4 − 4) × 0,8)"))
assert M('lisnard','impots')['claude']['central']==-5.4 and M('retailleau','production')['claude']['central']==-10.1
_isnet('lisnard','impots',-4.3,-4.5,-4.3,"C3S : 5,36 Md€ (prévision 2026, CCSS, même base que Le Pen, Zemmour et Retailleau), moins l'impôt sur les sociétés récupéré (20 %, règle commune) → −4,3 ; borne basse : prévision 2027 (5,47), impôt récupéré à 17,5 % → −4,5 ; borne haute : 2025 (5,34) à 20 % → −4,3. CVAE : 0 (déjà supprimée par la loi)")
IN_FS={"label":"Forfait social : déductible du bénéfice imposable","value":"« Au plan fiscal, l'administration a admis la déductibilité de cette contribution du résultat imposable »","source":"CMS Francis Lefebvre, « Le forfait social est exclu de l'assiette du CIR selon l'administration » (29/04/2015)","url":"https://cms.law/fr/fra/a-la-une/le-forfait-social-est-exclu-de-l-assiette-du-cir-selon-l-administration"}
_isnet('retailleau','production',-8.0,-13.2,-6.4,"C3S 5,36 (rendement officiel 2026, CCSS, même base que Le Pen, Zemmour et Lisnard) + forfait social 2,8 + CFE industrielle 1,9 (détail du camp) = 10,06, moins l'impôt sur les sociétés récupéré (20 %, règle commune ; les trois prélèvements sont déductibles du bénéfice) = −8,0 Md€ ; bornes de la fiche (−16 et −8) nettes de la même façon (17,5 % et 20 %) : −13,2 et −6,4 (CVAE retirée : déjà supprimée par la loi ; heures au-delà de 1 623 heures exonérées : fiche à part)",inputs=IN_IS+[IN_FS])
# cotisations patronales (Retailleau) : montant de cotisations en moins publié par le camp (fiche 14), brut comme les 15 Md€ d'impôts de production du même plan
m=M('retailleau','cotisations'); k=m['claude']; f0=k['formula']; assert k['central']==-15.0 and k['low']==-15.0 and k['high']==-10.5
a0="Baisse annoncée : 15 Md€ de cotisations patronales (plan du 12/10/2026, montants « entreprises » annuels : les 15 Md€ d'impôts de production correspondent au rendement annuel des taxes visées). "; a1="fait l'objet d'une fiche à part (−4,3) ; borne haute : 70 % en 2030 (−10,5)"
assert f0.startswith(a0) and f0.endswith(a1)
SET('retailleau','cotisations',-12.0,-12.4,-8.4,"Baisse annoncée : 15 Md€ de cotisations patronales (plan du 12/10/2026, fiche 14 : « Cotisations patronales sur toute l'échelle des salaires 15,0 », montant de cotisations en moins, comme les 15 Md€ d'impôts de production du même plan correspondent au rendement annuel des taxes visées), moins l'impôt sur les sociétés récupéré (les cotisations patronales sont déductibles du bénéfice ; règle commune des prélèvements déductibles : 20 %, 17,5 % en borne basse, taux retenu par le Conseil des prélèvements obligatoires quand la baisse profite aux entreprises) : −15 × 0,8 = −12,0 Md€. "+f0[len(a0):-len(a1)]+"fait l'objet d'une fiche à part ; borne basse : impôt récupéré à 17,5 % (−12,4) ; borne haute : 70 % en 2030, net (−8,4)")
k['inputs']=k['inputs']+[IN_ISC,{"label":"Plan du candidat (fiche 14)","value":"« Entreprises : 30 Md€ » : « Cotisations patronales sur toute l'échelle des salaires 15,0 » ; « Impôts de production supprimés 15,0 » (Md€ 2032)","source":"Fiches presse du camp (12/10/2026), fiche 14","url":RFP}]
k=M('retailleau','menages')['claude']; a0="la même lecture vaudrait pour les cotisations patronales : −12,0 et −10,5."; assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"la même lecture vaudrait pour les cotisations patronales : −12,0 et −8,4 (cotisations patronales nettes de l'impôt sur les sociétés récupéré).")
# seuil « zéro cotisation » (Retailleau) : « restituer 4,3 milliards d'euros aux entreprises » (cotisations patronales, déductibles)
k=M('retailleau','seuil_zero_cotisation')['claude']; a0="Coût statique annoncé par le camp sur les heures supplémentaires existantes (4,3 Md€ rendus aux entreprises) ; autofinancement par les heures nouvelles non compté (effet de comportement non documenté) ; ±50 %"
assert k['formula']==a0 and k['central']==-4.3
SET('retailleau','seuil_zero_cotisation',-3.4,-5.4,-1.8,"Coût statique annoncé par le camp sur les heures supplémentaires existantes (« restituer 4,3 milliards d'euros aux entreprises » : cotisations patronales, déductibles du bénéfice ; côté salarié, les cotisations sont déjà en grande partie exonérées), moins l'impôt sur les sociétés récupéré (20 %, règle commune) = −3,4 ; autofinancement par les heures nouvelles non compté (effet de comportement non documenté) ; ±50 %, nets de l'impôt récupéré (17,5 % et 20 %) : −5,4 et −1,8")
k['inputs']=k['inputs']+[{"label":"Ce que rend la mesure","value":"« La mesure permettrait d'abord de restituer 4,3 milliards d'euros aux entreprises sur les heures supplémentaires déjà réalisées » ; aujourd'hui, « pour le salarié : exonération de cotisations à hauteur de 11,31 % du salaire brut »","source":"Les Républicains, livret « Le travail gagnant » (janvier 2026), p. 20-21","url":"https://republicains.fr/wp-content/uploads/2026/01/51705_LesRepublicains_Brochures_A5-40P_DEF.pdf"},IN_ISC]
# accises sur les carburants (Le Pen, Zemmour) : part payée par les entreprises, déductible ; la moitié, même hypothèse « à mi-chemin » que pour la TVA
ISA=" Impôt sur les sociétés récupéré (règle commune des prélèvements déductibles) : l'accise payée par les entreprises est déductible de leur bénéfice ; il est compté sur la moitié de l'accise, la même hypothèse « à mi-chemin » que pour la TVA (part des entreprises non publiée par une source officielle : registre), à 20 % (17,5 % en borne basse), de la même façon chez Le Pen et Zemmour."
k=M('le-pen','ticpe')['claude']; a0="; + TVA à mi-chemin entre 0 et 5,5 % : 0,06 → ≈ −2,1. Borne haute : volumes 2030 si les tendances 2025 continuent (−1,9) ; borne basse : chiffre du camp (−3,9), hors calcul"
assert k['formula'].endswith(a0) and k['central']==-2.1
SET('le-pen','ticpe',-1.9,-3.6,-1.7,k['formula'][:-len(a0)]+"; + TVA à mi-chemin entre 0 et 5,5 % : 0,06 = 2,13 ; moins l'impôt sur les sociétés récupéré sur la part de l'accise payée par les entreprises (la moitié, comme pour la TVA ; 20 %, règle commune) : 2,07 × 50 % × 20 % = 0,21 → ≈ −1,9. Borne haute : volumes 2030 si les tendances 2025 continuent (−1,9 brut, −1,7 net) ; borne basse : chiffre du camp (−3,9), hors calcul, net au taux de 17,5 % sur la moitié (−3,6)",
    note=k['note']+ISA)
k['inputs']=k['inputs']+[IN_IS[1]]
k=M('zemmour','accise')['claude']; a0=" : 0,8 → ≈ −9,0. Borne haute : accise seule (−8,2) ; borne basse : chiffre du camp (−12)"
assert k['formula'].endswith(a0) and k['central']==-9.0
SET('zemmour','accise',-8.2,-10.95,-7.4,k['formula'][:-len(a0)]+" : 0,8 ; moins l'impôt sur les sociétés récupéré sur la part payée par les entreprises (la moitié, comme pour la TVA ; 20 %, règle commune) : 8,2 × 50 % × 20 % = 0,8 → ≈ −8,2. Borne haute : accise seule, nette de l'impôt sur les sociétés (−7,4) ; borne basse : chiffre du camp (−12), net au taux de 17,5 % sur la moitié (−10,95)",
    note=k['note']+ISA)
k['inputs']=k['inputs']+[IN_IS[1]]
# Philippe, « deal » de 50 Md€ : impôts de production supprimés (déductibles) contre aides retirées (supposées imposables, liste non publiée) :
# même taux des deux côtés, la valeur centrale reste 0 ; borne basse nette
k=M('philippe','production')['claude']; assert k['formula']=="−50 + 50 = 0 ; si seules 18,5 Md€ d'aides sont supprimables : −31,5" and k['low']==-31.5
SET('philippe','production',0,-26.0,0,"−50 + 50 = 0 ; nets de l'impôt sur les sociétés (règle commune des prélèvements déductibles : les impôts de production supprimés sont déductibles du bénéfice, les aides retirées sont supposées imposables, la liste n'étant pas publiée ; même taux des deux côtés) : −40 + 40 = 0 ; si seules 18,5 Md€ d'aides sont supprimables : −31,5 brut, −26,0 net (taux de 17,5 %, borne basse)")
k['inputs']=k['inputs']+[IN_IS[1]]
# mesures non chiffrables du même type : la règle est notée (dans les deux sens)
k=M('philippe','heures_sup')['claude']; assert k['central']==k['low']==k['high']==0; k['note']=k['note']+" Si elle était chiffrée, la baisse de cotisations patronales serait comptée nette de l'impôt sur les sociétés récupéré (règle commune des prélèvements déductibles)."
k=M('melenchon','niches')['claude']; assert k['central']==k['low']==k['high']==0; k['note']=k['note']+". Si elle était chiffrée, la fin des exonérations de cotisations patronales serait comptée nette de l'impôt sur les sociétés perdu (règle commune des prélèvements déductibles, dans les deux sens)."
# mesures où la règle n'est pas appliquée faute de base établie (registre)
k=M('le-pen','octroi-de-mer')['claude']; k['note']=k['note']+". Impôt sur les sociétés : contenu de la réforme et part payée par les entreprises non publiés, la règle des prélèvements déductibles n'est pas appliquée (registre)."
k=M('melenchon','ttf')['claude']; k['note']=k['note']+". Pas de retour d'impôt sur les sociétés compté : la taxe est payée par l'acheteur de titres, quel qu'il soit (ménage, fonds, non-résident ou société), et la part payée par des sociétés imposables en France n'est pas établie (registre)."
k=M('retailleau','ia')['claude']; k['note']=k['note']+" Fin de la contribution patronale sur les actions gratuites (déductible) : non isolée dans les 2 Md€ des mesures « talents » du camp, impôt sur les sociétés récupéré non compté (moins de 0,1 Md€ par an au plus)."
# S081 (2) : prix de référence des carburants = moyenne des 52 dernières semaines publiées par le ministère (DGEC, « année mobile »), la même
# partout (fiches, simulateur, notes) ; relevé du 23/10/2026 : gazole 1,978, SP95-E5 1,938, SP95-E10 1,892, fioul domestique 1,517 €/l
PRIXCARB="https://www.ecologie.gouv.fr/sites/default/files/documents/Prix%20HTT%20et%20TTC%20depuis%20janvier%202020_0.xlsx"
assert SQ['prix_sp95']==2.18 and SQ['prix_gazole']==2.35
SQ.update(prix_sp95=1.94,prix_gazole=1.98,prix_carburant_url=PRIXCARB)
cb=C['melenchon']['sim']['carburant']; a0="contre 2,18 €/l pour le SP95 la semaine du 23 octobre 2026 (relevé du ministère)"; assert cb['actuel']==2.18 and a0 in cb['note']
cb.update(actuel=1.94,note=cb['note'].replace(a0,"contre 1,94 €/l pour le SP95 en moyenne sur les 12 derniers mois (ministère, 52 semaines au 23/10/2026)"))
k=M('melenchon','prix')['claude']; a0="les prix pétroliers d'octobre 2026 étant au niveau de la crise de 2022 (SP95 2,18 €/l, gazole 2,35 €/l, Brent 119 $)"; assert a0 in k['formula']
k['formula']=k['formula'].replace(a0,"les prix à la pompe des 12 derniers mois (moyenne publiée par le ministère sur 52 semaines au 23/10/2026 : gazole 1,98 €/l, SP95 1,94 €/l) étant au-dessus de leurs moyennes de 2022, année de crise (1,85 et 1,81 €/l), et de 2024, année de l'hypothèse basse (1,69 et 1,82 €/l)")
n0=len(k['inputs']); k['inputs']=[i for i in k['inputs'] if i['label']!="Prix à la pompe, semaine du 23 octobre 2026"]; assert len(k['inputs'])==n0-1
k['inputs'].append({"label":"Prix à la pompe, moyenne des 12 derniers mois (52 semaines au 23/10/2026)","value":"gazole 1,978 €/l ; SP95-E5 1,938 ; SP95-E10 1,892 ; fioul domestique 1,517 (moyennes de 2022 : 1,848 / 1,809 / 1,765 / 1,482 ; de 2024 : 1,694 / 1,821 / 1,784 / 1,200)","source":"Ministère de la Transition écologique (DGEC), prix TTC hebdomadaires des carburants depuis janvier 2020 (même moyenne « année mobile » dans la note hebdomadaire du 23/10/2026, p. 6)","url":PRIXCARB})
k=M('le-pen','tva')['claude']; a0="Bercy et l'Institut Montaigne chiffrent aux prix de 2024"; assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"l'Institut Montaigne chiffre sur la TVA de 2022 (« données pour 2022 » : produits pétroliers 10,4 Md€) et Bercy (juin 2024) ne publie pas son année de prix").rstrip('.')+". Prix de référence (moyenne des 12 derniers mois, 52 semaines au 23/10/2026) : gazole 1,98 €/l, SP95-E10 1,89 €/l, environ 7 % au-dessus des moyennes de 2022 (1,85 et 1,77 €/l) : chiffrages non réajustés tant que l'année de prix de Bercy n'est pas connue (registre)."
k['inputs'].append({"label":"Prix à la pompe, moyenne des 12 derniers mois (52 semaines au 23/10/2026)","value":"gazole 1,978 €/l ; SP95-E10 1,892 (moyennes de 2022 : 1,848 et 1,765)","source":"Ministère de la Transition écologique (DGEC), prix TTC hebdomadaires des carburants depuis janvier 2020","url":PRIXCARB})
D['asof']='29 octobre 2026'

# --- review 29 : impôt sur le revenu récupéré (29/10/2026) ; registre S153
# Pendant de S139 pour les ménages, dans les deux sens et pour les 8 : un prélèvement payé par les ménages et déductible de leur revenu imposable
# (CSG déductible sur les revenus d'activité, de remplacement ou du capital ; cotisations salariales et des indépendants) est compté net de
# l'impôt sur le revenu qu'il fait varier, au taux des fiches CSG de Zemmour et de Lisnard : 10,7 % de la part déductible (iFRAP 2023 : 2,0 Md€
# d'impôt pour 18,64 Md€ de CSG rendue déductible sur les revenus d'activité), en entier en 2030, sauf si le chiffrage retenu est déjà net ; si
# la mesure ne dit pas quelle part de la CSG baisse, la part déductible est celle du taux actuel (6,8 points sur 9,2). Pas pour la part non
# déductible de la CSG, la CRDS ni l'impôt sur le revenu lui-même. Taux revérifié à la source ; autres chiffrages du même mécanisme (Institut
# Montaigne 2022 : 11 % sur la part déductible ; Gouvernement, PLF 2018 : 3,9 Md€ pour 22,9 Md€, 17 %, assiette plus large) : registre S154.
# Inventaire des fiches : registre S153 et PR.
IFRAP_IR="https://www.ifrap.org/budget-et-fiscalite/pourquoi-il-faut-rendre-la-csg-totalement-deductible-de-lir-sur-les-revenus-dactivite"
IN_IR={"label":"Impôt sur le revenu récupéré : ratio commun (fiches CSG)","value":"rendre déductibles les 2,4 points de CSG non déductibles des revenus d'activité (18,64 Md€ en 2021) coûterait ≈ 2,0 Md€ d'impôt sur le revenu par an (2,05 avant arrondi ; 1,8 Md€ pour les 16,4 Md€ des seuls salaires) : 10,7 % de la CSG devenue déductible","source":"iFRAP (mai 2023)","url":IFRAP_IR}
IRR="moins l'impôt sur le revenu récupéré (règle commune des prélèvements déductibles du revenu imposable, la même dans les deux sens : 10,7 % de la part déductible, ratio des fiches CSG de Zemmour et de Lisnard, iFRAP 2023)"
# Retailleau : 15 Md€ de cotisations salariales en moins (fiche 14 du plan : montant de cotisations, brut) ; entièrement déductibles du revenu imposable
m=M('retailleau','menages'); k=m['claude']; f0=k['formula']; assert k['central']==-17.1 and k['low']==-17.1 and k['high']==-12.0
a0="cotisations salariales en moins dès le premier euro −15 + relais"; a1=") = −17,1 ;"; a2="; borne haute : 70 % en 2030 (−12,0)."
for a in (a0,a1,a2): assert f0.count(a)==1, a
SET('retailleau','menages',-15.5,-17.1,-10.8,f0.replace(a0,"cotisations salariales en moins dès le premier euro −15, "+IRR+" : les cotisations salariales sont entièrement déductibles, 15 × 10,7 % = 1,6 → −13,4 ; + relais")
    .replace(a1,") = −15,5 ;")
    .replace(a2,"; borne basse : sans impôt récupéré (−17,1 : barème non publié, une baisse concentrée sur des salaires non imposables ne fait pas remonter l'impôt) ; borne haute : 70 % en 2030, net de l'impôt récupéré (−10,8)."))
k['inputs']=k['inputs']+[IN_IR]
# Glucksmann : 15 Md€ « transférés directement sur la fiche de paie », lus comme une baisse de la CSG (part déductible : celle du taux actuel)
m=M('glucksmann','heritages'); k=m['claude']; f0=k['formula']; assert k['central']==-3.6 and k['low']==-8 and k['high']==0
a0="− 15 Md€ de baisse de CSG promise = −3,6 Md€"; assert f0.endswith(a0)
SET('glucksmann','heritages',-2.4,-8.0,1.6,f0[:-len(a0)]+"− 15 Md€ de baisse de CSG promise, "+IRR+" : la part de la baisse qui touche la CSG déductible n'étant pas publiée, on prend celle du taux actuel (6,8 points sur 9,2) : 15 × 6,8/9,2 × 10,7 % = 1,2 → −2,4 Md€ ; borne basse −8,0 (recette de 7 Md€, baisse prise sur la part non déductible : pas d'impôt récupéré) ; borne haute +1,6 (recette égale aux 15 Md€ rendus, mesure conçue neutre ; baisse prise sur la part déductible de la CSG ou sur les cotisations salariales, entièrement déductibles : 15 × 10,7 %)",
    note=k['note']+". Instrument non précisé dans les déclarations retrouvées (« transférer directement sur la fiche de paie », Public Sénat, 24/08/2026) : lu comme une baisse de la CSG sur les salaires ; une hausse du salaire net fait remonter l'impôt sur le revenu, compté avec la même règle que la baisse des cotisations salariales de Retailleau.")
k['inputs']=k['inputs']+[IN_IR]
# fiches CSG déjà nettes (Zemmour, hors total ; Lisnard) : valeurs inchangées, source du ratio ajoutée chez Zemmour (déjà citée chez Lisnard)
k=M('zemmour','csg')['claude']; assert "soit 10,7 %" in k['formula'] and k['central']==-101.6; k['inputs']=k['inputs']+[IN_IR]
assert "ratio de 10,7 %, comme Zemmour" in M('lisnard','csg_actifs')['claude']['formula'] and M('lisnard','csg_actifs')['claude']['central']==-29.2
# règle notée là où rien n'est chiffré ou rien n'est à récupérer
k=M('lisnard','cotisations')['claude']; assert k['central']==k['low']==k['high']==0 and k.get('exclude')
k['note']=k['note']+" Si le reste était paramétré, une baisse de cotisations salariales ou de CSG déductible serait comptée nette de l'impôt sur le revenu récupéré (règle commune des prélèvements déductibles du revenu imposable)."
k=M('retailleau','seuil_zero_cotisation')['claude']; assert k['central']==-3.4
k['note']=k['note']+" Impôt sur le revenu : rien à récupérer côté salarié (cotisations salariales des heures supplémentaires déjà en grande partie exonérées, et ces heures exonérées d'impôt sur le revenu jusqu'à 7 500 € par an) ; le montant compté ne porte que sur les cotisations patronales."
k=M('le-pen','pfu')['claude']; assert k['central']==-1.5
k['note']=k['note']+" Pas d'impôt sur le revenu récupéré : la hausse de 1,4 point n'est pas déductible (part déductible de la CSG sur les revenus du capital restée à 6,8 %, et nulle sous la flat tax)."
k['inputs']=k.get('inputs',[])+[{"label":"CSG déductible sur les revenus du capital","value":"« une part de la CSG versée au taux de 10,6 % (ou de 9,2 %) est déductible de vos revenus. […] Cette part déductible est de 6,8 % » ; pas de CSG déductible avec le prélèvement forfaitaire unique","source":"service-public.gouv.fr, F2329 (vérifié le 30/06/2026)","url":"https://www.service-public.gouv.fr/particuliers/vosdroits/F2329"}]

# --- review 30 : registre du 31/10 (31/10/2026)
# Décisions du porteur du projet (consignes du 31/10, lots A, B et C), chaque fait revérifié à la source le 31/10 ; points du registre : voir suivi.json
# (S004, S111, S125, S127, S128, S135, S136, S141, S143, S147, S149, S150, S152, S154, S156 et la règle du plan de sortie de crise de Glucksmann).
# Volet « Vie quotidienne » : bloc « review 30 » de life.py ; quiz : data/quiz_plain.json, data/quiz_effets.json.
GPLAN="https://bsky.app/profile/placepublique.bsky.social/post/3myhxt47cic2k"
GPLAN_S="Place publique (compte officiel), « Plan de sortie de crise » du candidat (« Mes 10 propositions »), remis à Matignon et publié le 22/10/2026"
PSAL="https://www.publicsenat.fr/actualites/economie/presidentielle-que-proposent-les-candidats-pour-augmenter-les-salaires"
# Glucksmann, SMIC : document de la campagne publié après la désignation (plan du 22/10, en-tête du candidat, compte officiel de Place publique),
# qui prévaut sur le texte de juin 2025 ; mesure de structure présentée par le candidat = proposition de programme, même remise au Gouvernement
# (la règle S134 ne vise que les demandes d'utiliser un outil existant face à une crise). Même montant que Mélenchon : même calcul, mêmes valeurs.
m=M('glucksmann','smic'); k=m['claude']; assert k['central']==-11.9 and m['title']=="SMIC à 1 600 € net" and k['note']=="Étalement sur deux ans : effet en 2030 à pleine charge"
km=M('melenchon','smic')['claude']; assert (km['central'],km['low'],km['high'])==(-21.6,-23.9,-19.4)
SET('glucksmann','smic',-21.6,-23.9,-19.4,km['formula'],title="SMIC à 1 700 € net",
    proposal="Porter le SMIC à 1 700 € net par mois, conférence salariale, CSG progressive (plan de sortie de crise du 22/10/2026).",
    note="Même montant et même calcul que Mélenchon (proportionnalité linéaire supposée). Le plan du 22/10/2026 (1 700 €) remplace le texte de juin 2025 (1 600 € en deux ans) ; aucun délai publié : effet en 2030 à pleine charge.")
k['inputs']=k['inputs']+[{"label":"Proposition du candidat (plan du 22/10/2026, n° 5)","value":"« Porter le SMIC à 1 700 euros net par mois et conférence salariale telle que demandée par les syndicats, avec une augmentation immédiate du pouvoir d'achat des salariés par la mise en place d'une CSG progressive »","source":GPLAN_S,"url":GPLAN},
    {"label":"Confirmation (30/10/2026)","value":"« Raphaël Glucksmann promet lui aussi une revalorisation du SMIC à 1 700 euros net par mois », et non de « 100 euros par an » comme l'avait dit son porte-parole","source":"Public Sénat (30/10/2026)","url":PSAL}]
C['glucksmann']['sim']['smic_net']=1700
# Glucksmann, chèque énergie : paramètres publiés dans le même plan (même mesure que le 19/09, même montant de 500 €) → calcul ascendant
m=M('glucksmann','cheque_energie'); k=m['claude']; assert k['central']==-4.0 and k['method']=='camp'
SET('glucksmann','cheque_energie',-4.2,-5.0,-1.9,"Paramètres publiés par le candidat (plan de sortie de crise du 22/10/2026) : 500 € pour six millions de familles et 200 € pour dix millions de ménages = 3,0 + 2,0 = 5,0 Md€, moins le chèque énergie actuel, que la mesure remplace (5,5 M de foyers × 150 € ≈ 0,8 Md€, Sénat) ≈ −4,2 Md€ ; borne basse −5,0 (sans déduire le chèque actuel) ; borne haute −1,9 (triplement à périmètre constant : 5,5 M de foyers × (500 − 150 €))",method='ascendant',
    proposal="Chèque énergie de 500 € pour six millions de familles et de 200 € pour dix millions de ménages (le triple du montant moyen actuel, ouvert aux classes moyennes) ; financement annoncé par une taxe sur les superprofits, non chiffrée.",
    note="Calcul ascendant depuis la publication des paramètres (22/10/2026), à la place du chiffre du camp (≈ 4 Md€, 19/09/2026) : même mesure (même montant de 500 €), présentée dans le plan comme « aide d'urgence ». Seuils de revenu non publiés. La taxe sur les superprofits qui doit financer la mesure n'est pas chiffrée par une source vérifiée : hors total. Le même plan propose d'encadrer les marges de raffinage et de distribution des carburants (« réduire immédiatement de 20 centimes les prix à la pompe ») : sans coût public direct, en « Vie quotidienne ». Simulateur : seuils non publiés, non calculé (note).")
k['inputs']=k['inputs']+[{"label":"Paramètres publiés (plan du 22/10/2026, n° 6)","value":"« Des chèques énergie, financés par une taxation des superprofits, avec 500 euros pour six millions de familles, et 200 euros pour dix millions de ménages. Un encadrement des marges de raffinage et de distribution pour réduire immédiatement de 20 centimes les prix à la pompe »","source":GPLAN_S,"url":GPLAN}]
tg=C['glucksmann']['sim']['tous']; a0="Chèque énergie triplé (500 € par an) et ouvert aux classes moyennes : seuils non publiés, non calculé ici."; assert tg.count(a0)==1
tg[tg.index(a0)]="Chèque énergie : 500 € par an pour six millions de familles et 200 € pour dix millions d'autres ménages (plan du 22/10/2026) ; seuils de revenu non publiés, non calculé ici."
# Philippe, opérateurs (S147) : source du candidat de 2026 (site de campagne) ; « des dizaines » d'opérateurs, pas « la plupart des agences » :
# rien de compté, même règle que les agences nommées de Zemmour ; une privatisation est une opération financière, sans effet sur le solde
m=M('philippe','fonction'); k=m['claude']; assert m['proposal']=="Ne pas remplacer un départ à la retraite sur trois, ≈250 000 postes en moins sur 5 ans ; regrouper les opérateurs." and k['central']==5.4
m['proposal']="Ne pas remplacer un départ à la retraite sur trois, plus de 250 000 postes en moins sur le quinquennat ; fusionner et supprimer des dizaines d'opérateurs, d'agences et de comités publics."
k['note']=k['note'].rstrip('.')+". Opérateurs et agences : « des dizaines » fusionnés ou supprimés (site de campagne), liste non publiée, périmètre plus étroit que la suppression de la plupart des agences (valeur commune de 0,26 Md€ chez Le Pen, Retailleau et Lisnard) : rien de compté, comme les agences nommées de Zemmour ; les privatisations sont des opérations financières, sans effet sur le solde."
k['inputs']=k['inputs']+[{"label":"Proposition du candidat (site de campagne)","value":"« Supprimer un tiers des fonctionnaires partant à la retraite, soit plus de 250 000 postes sur le quinquennat » ; « Fusionner et supprimer des dizaines d'opérateurs, d'agences et de comités publics » ; « regroupant ou privatisant les agences et opérateurs enchevêtrés »","source":"Site de campagne d'Édouard Philippe, « Pour une France plus prospère »","url":"https://www.edouardphilippe.fr/priorites/pour-une-france-plus-prospere"}]
# S152 : prix de référence de l'électricité et du gaz = moyenne des 12 derniers mois des séries officielles de la CRE (même règle que les
# carburants) : tarif réglementé Base 6 kVA 0,196 €/kWh TTC (part variable, du 1/11/2025 au 31/10/2026, pondérée par les jours de chaque tarif) ;
# prix repère moyen du gaz 151,7 €/MWh TTC (moyenne des 12 valeurs mensuelles de novembre 2025 à octobre 2026). Cités en note, valeurs inchangées.
CRE_E="https://www.cre.fr/fileadmin/Documents/Open_data/Marches_de_detail/Option_Base.csv"
CRE_G="https://www.cre.fr/fileadmin/Documents/Open_data/Marches_de_detail/OPEN_DATA_GRDF.xlsx"
IN_CRE=[{"label":"Électricité, prix de référence (moyenne des 12 derniers mois)","value":"tarif réglementé Bleu résidentiel, option Base 6 kVA : 0,196 €/kWh TTC du 1/11/2025 au 31/10/2026, part variable pondérée par les jours de chaque tarif (moyennes annuelles : 0,173 en 2022, 0,212 en 2023, 0,250 en 2024) ; abonnement 188 €/an TTC","source":"Commission de régulation de l'énergie, historique des tarifs réglementés de vente d'électricité (données ouvertes, option Base)","url":CRE_E},
        {"label":"Gaz, prix de référence (moyenne des 12 derniers mois)","value":"prix repère de vente de gaz moyen, tous consommateurs : 151,7 €/MWh TTC de novembre 2025 à octobre 2026 (126,5 en 2024, 141,4 en 2025 ; 194,9 pour novembre 2026) ; série publiée depuis janvier 2024","source":"Commission de régulation de l'énergie, prix repère de vente de gaz naturel, « Historique PRVG moyen » (données ouvertes)","url":CRE_G}]
k=M('melenchon','prix')['claude']; a0="prix de l'électricité et du gaz de 2026 non relevés ici"; assert k['note'].count(a0)==1 and k['central']==-22
k['note']=k['note'].replace(a0,"prix de référence de l'électricité et du gaz (moyenne des 12 derniers mois des séries officielles de la CRE, même règle que les carburants) : tarif réglementé Base 6 kVA 0,196 €/kWh TTC (0,173 en moyenne en 2022, 0,250 en 2024), prix repère du gaz 151,7 €/MWh TTC (126,5 en 2024) ; l'hypothèse basse de 9 Md€ supposait des prix en baisse")
k['inputs']=k['inputs']+IN_CRE
TVAAB="https://www.entreprises.cci-paris-idf.fr/actualites/tva-electricite-et-gaz-passage-de-55-20-au-1er-aout-2025"
k=M('le-pen','tva')['claude']; assert k['central']==-14.1 and "(registre)." in k['note']
k['note']=k['note']+" Électricité et gaz, prix de référence (moyenne des 12 derniers mois, CRE) : tarif réglementé Base 6 kVA 0,196 €/kWh TTC, 13,6 % au-dessus de sa moyenne de 2022 (0,173) ; prix repère du gaz 151,7 €/MWh TTC (série publiée depuis 2024 seulement). Depuis le 1/08/2025, les abonnements d'électricité et de gaz sont taxés à 20 % (5,5 % auparavant, loi de finances pour 2025) : la baisse à 5,5 % les toucherait aussi, alors que l'Institut Montaigne les excluait (« Cette assiette, déjà taxée à 5,5 %, n'est pas concernée ») ; chiffrages non réajustés tant que la méthode de Bercy n'est pas connue (registre)."
k['inputs']=k['inputs']+IN_CRE+[{"label":"TVA des abonnements d'électricité et de gaz","value":"à compter du 1er août 2025, la TVA « passera intégralement à 20 %, aussi bien sur l'abonnement que sur la consommation » (loi de finances pour 2025)","source":"CCI Paris Île-de-France (5/09/2025)","url":TVAAB}]
# Retailleau, impôts de production (S143) : détail officiel sur le site du candidat (mesure n° 34, 11/09/2026) à la place de l'agrégateur ;
# forfait social « refondu » (pas supprimé) ; CFE industrielle au rendement officiel, même règle que la C3S et la CFE de Le Pen et Zemmour
# (rendement officiel le plus récent) : part industrielle de 24,4 % du produit de la CFE en 2023 (CPO, septembre 2025), appliquée au produit 2025
RMES34="https://www.avecretailleau.fr/projet/mesure/reduire-de-60-le-handicap-fiscal-de-nos-entreprises-par"
m=M('retailleau','production'); k=m['claude']; assert k['central']==-8.0 and k['low']==-13.2 and k['high']==-6.4
a0=" Détail du camp (forfait social, CFE industrielle) lu seulement sur un agrégateur : source officielle à trouver (registre)."; assert k['note'].count(a0)==1
SET('retailleau','production',-8.2,-13.2,-6.4,"C3S 5,36 (rendement officiel 2026, CCSS, même base que Le Pen, Zemmour et Lisnard) + forfait social 2,8 (refonte : intéressement, participation supra-légale et épargne retraite individuelle exonérées ; montant du camp, sans chiffrage indépendant de cette part) + part industrielle de la CFE 2,04 (rendement officiel : 24,4 % du produit de la CFE payés par les entreprises industrielles en 2023, Conseil des prélèvements obligatoires, appliqués au produit 2025 de 8,38 Md€, DGCL, même base que Le Pen et Zemmour ; le camp annonce 1,9) = 10,20, moins l'impôt sur les sociétés récupéré (20 %, règle commune ; les trois prélèvements sont déductibles du bénéfice) = −8,2 Md€ ; bornes de la fiche (−16 et −8) nettes de la même façon (17,5 % et 20 %) : −13,2 et −6,4 (CVAE retirée : déjà supprimée par la loi ; heures au-delà de 1 623 heures exonérées : fiche à part)",
    proposal="Supprimer la C3S, refondre le forfait social (exonérer l'intéressement, la participation supra-légale et l'épargne retraite individuelle ; 20 % maintenus sur la participation légale) et exonérer la part industrielle de la CFE (la CVAE est déjà supprimée par la loi).",
    note=k['note'].replace(a0," Détail du camp : mesure n° 34 du projet en ligne (mise à jour du 11/09/2026) ; part du forfait social visée (2,8 Md€ sur 6,6) : montant du camp, sans ventilation officielle par assiette (registre)."))
n0=len(k['inputs']); k['inputs']=[i for i in k['inputs'] if 'votons-2027' not in i['url']]; assert len(k['inputs'])==n0-1
k['inputs']=[{"label":"Détail du camp (mesure n° 34, mise à jour du 11/09/2026)","value":"« suppression intégrale de la C3S (5,3 milliards), suppression définitive de la CVAE (4,3 milliards), refonte du forfait social (2,8 milliards), exonération de la part industrielle de la CFE (1,9 milliard) » ; « Le forfait social resterait à 20 % sur la participation légale obligatoire, mais l'intéressement, la part supra-légale et l'épargne retraite individuelle en seraient exonérés »","source":"Bruno Retailleau 2027, projet en ligne, mesure n° 34 « Réduire de 60 % le handicap fiscal de nos entreprises »","url":RMES34}]+k['inputs']+[
    {"label":"CFE payée par les entreprises industrielles (2023)","value":"« Le produit prélevé sur les entreprises industrielles était de 2,1 Md€ en 2023 » (2 145 M€) ; « elles versent 24,4 % du produit de la CFE en 2023 »","source":"Conseil des prélèvements obligatoires (Cour des comptes), « Tracer un cadre fiscal et social pluriannuel pour l'industrie française », septembre 2025, p. 16 et 84","url":CPO25},
    [i for i in M('le-pen','production')['claude']['inputs'] if i['label'].startswith('Produit de la CFE')][0]]
# Lisnard, impôts de production (S150) : règle commune, la même pour tout candidat dont le programme change le taux normal de l'impôt sur les sociétés
# et compte un prélèvement déductible : le taux d'impôt récupéré (20 % pour un taux normal de 25 %, 17,5 % en borne) est réduit dans la même
# proportion que le taux du programme ; seul Lisnard est concerné (baisse à 20 % comptée ; l'IS progressif de Mélenchon et l'IS sur le chiffre
# d'affaires du RN ne sont pas comptés)
k=M('lisnard','impots')['claude']; assert k['central']==-4.3 and k['low']==-4.5 and k['high']==-4.3 and M('lisnard','is20')['claude']['central']<0
SET('lisnard','impots',-4.5,-4.7,-4.5,"C3S : 5,36 Md€ (prévision 2026, CCSS, même base que Le Pen, Zemmour et Retailleau), moins l'impôt sur les sociétés récupéré au taux commun ajusté au taux du programme (règle commune : 20 % pour un taux normal de 25 % ; le candidat ramène ce taux à 20 %, fiche « IS ramené à 20 % », comptée : 20 % × 20/25 = 16 %) → −4,5 ; borne basse : prévision 2027 (5,47), impôt récupéré à 14 % (17,5 % × 20/25) → −4,7 ; borne haute : 2025 (5,34) à 16 % → −4,5. CVAE : 0 (déjà supprimée par la loi)",
    note=k['note']+" Taux ajusté : le programme baisse aussi le taux normal de l'impôt sur les sociétés de 25 % à 20 %, ce qui réduit d'autant l'impôt récupéré quand un prélèvement déductible disparaît (règle commune).")
# S111 : verdicts inchangés, chemins complétés avec la même règle que les autres mesures liées au droit de l'UE
CE499702="https://conseil-etat.fr/Media/actualites/documents/2025/mars-2025/499702.pdf"
m=M('retailleau','immigration'); assert m['verdict']=='bloque' and m['proposal'].endswith("expulsion obligatoire de tout étranger condamné.")
m['proposal']=m['proposal'][:-1]+", contrôles aux frontières intérieures sans limitation de temps."
m['obstacle']=m['obstacle']+" Contrôles aux frontières intérieures sans limite de temps : le code frontières Schengen les limite à deux ans, trois au plus (règlement (UE) 2016/399, art. 25 bis) : il faut un accord européen pour Schengen, comme chez Attal."
m['claude']['inputs']=m['claude']['inputs']+[{"label":"Contrôles aux frontières intérieures : durée maximale","value":"« le contrôle aux frontières peut, sous certaines conditions, être prolongé pour deux périodes supplémentaires successives ne pouvant chacune excéder six mois et atteindre ainsi une durée maximale de trois ans » (règlement (UE) 2016/399 modifié, art. 25 bis)","source":"Conseil d'État, décision n° 499702 du 7/03/2025","url":CE499702}]
m=M('lisnard','aides5'); assert m['verdict']=='bloque' and m['proposal'].endswith("des fichés S étrangers.")
m['proposal']=m['proposal'][:-1]+" ; rétention administrative portée à 24 mois et nouveaux centres de rétention."
m['obstacle']=m['obstacle']+" Rétention de 24 mois : permise par le règlement européen « retour » de 2026 (règlement (UE) 2026/2280), mais au-delà de ce qu'admet le Conseil constitutionnel (prolongation à 18 mois censurée en 2011, 6 à 7 mois censurés en 2025, article 66 de la Constitution) : révision de la Constitution."
m['claude']['inputs']=m['claude']['inputs']+[{"label":"Rétention administrative : proposition du candidat","value":"« Construire plus de centres de rétention administrative et allonger la durée de la rétention administrative à 24 mois »","source":"Nouvelle Énergie, programme « Immigration »","url":"https://www.unenouvelleenergie.fr/notre-programme/immigration/"},
    {"label":"Règlement européen « retour »","value":"« La détention [...] pourra durer jusqu'à 24 mois. Une prolongation pouvant aller jusqu'à six mois au total sera possible » ; adopté par le Conseil le 1/10/2026, publié au JO de l'UE le 15/10/2026 (règlement (UE) 2026/2280)","source":"Parlement européen, Observatoire législatif, procédure 2025/0059(COD)","url":"https://oeil.europarl.europa.eu/oeil/fr/procedure-file?reference=2025/0059(COD)"},
    {"label":"Rétention de 18 mois censurée (2011)","value":"« ces dispositions apportent à la liberté individuelle une atteinte contraire à l'article 66 de la Constitution » (cons. 76)","source":"Conseil constitutionnel, décision n° 2011-631 DC","url":"https://www.conseil-constitutionnel.fr/decision/2011/2011631DC.htm"},
    {"label":"Rétention de 6 à 7 mois censurée (2025)","value":"« en permettant de porter jusqu'à six mois, voire sept mois, la durée de la rétention administrative [...] le législateur n'a pas assuré une conciliation équilibrée » (§ 13)","source":"Conseil constitutionnel, décision n° 2025-895 DC du 7/08/2025","url":"https://www.conseil-constitutionnel.fr/decision/2025/2025895DC.htm"}]
# S125 : coût des certificats d'économies d'énergie à la pompe : chiffre officiel (moyenne 2022-2025) ; même hypothèse au simulateur pour Retailleau
# et Zemmour (gaz et électricité : pas de chiffre officiel par kWh)
QE14453="https://questions.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE14453.pdf"
IN_CEE7={"label":"Coût des certificats sur le litre de carburant","value":"« En moyenne sur la 5ème période des CEE, les CEE ont représenté 7c€/TTC sur le litre de carburant » (2022-2025)","source":"Réponse du Gouvernement à la question écrite n° 14453 (JO du 30/06/2026, p. 6057)","url":QE14453}
CEE7="Coût moyen officiel sur 2022-2025 : 7 c€ TTC par litre de carburant (réponse du Gouvernement publiée au JO le 30/06/2026) ; plus élevé en 2026 (obligation relevée), sans chiffre officiel par litre (15 à 17 c€ selon l'Ufip, chiffre professionnel). Simulateur : −7 c€ par litre, la même hypothèse chez Retailleau et Zemmour."
for cid in ('retailleau','zemmour'):
    k=M(cid,'cee')['claude']; assert k['note'].count(CEEN)==1 and k['central']==-0.9, cid
    k['note']=k['note'].replace(CEEN,CEE7); k['inputs']=k['inputs']+[IN_CEE7]
    C[cid]['sim']['cee_carburant']={"litre":0.07,"note":"Fin des certificats d'économies d'énergie : −7 c€ par litre de carburant, TTC (coût moyen 2022-2025 selon le Gouvernement ; plus élevé en 2026, sans chiffre officiel) ; gaz et électricité non chiffrés"}
# S149 (4) : part des taxes sur l'énergie payée par les entreprises : 37 % (SDES, 2023, répartition stable depuis 2018) au lieu de l'hypothèse
# « à mi-chemin » (50 %), pour la TVA (perdue sur le reste) et pour l'impôt sur les sociétés récupéré, la même chez Le Pen et Zemmour ; aucune part
# propre aux carburants n'est publiée
SDES25="https://www.statistiques.developpement-durable.gouv.fr/la-fiscalite-environnementale-en-france-etat-des-connaissances-en-2025"
IN_SDES={"label":"Taxes sur l'énergie : qui les paie (2023)","value":"« Sur les 37 Md€ de recettes fiscales environnementales dans le domaine de l'énergie, les ménages sont de loin les principaux contributeurs (59 %) contre 15 % pour les activités des services, 10 % pour la branche des transports, 5 % pour le commerce, 4 % pour l'industrie manufacturière et la construction et 3 % pour les autres branches » (branches d'activité : 37 %) ; « Cette répartition est stable sur la période 2018-2023 » ; pas de répartition propre aux carburants","source":"SDES (ministère de la Transition écologique), « La fiscalité environnementale en France : état des connaissances en 2025 » (1/02/2026)","url":SDES25}
ISA2=" Impôt sur les sociétés récupéré et TVA (règle commune des prélèvements déductibles) : l'accise payée par les entreprises est déductible de leur bénéfice, et la TVA qui s'y ajoute est récupérée par elles ; leur part est prise à 37 %, part des taxes sur l'énergie payée par les branches d'activité en 2023 (SDES, répartition stable depuis 2018), aucune part propre aux carburants n'étant publiée ; la même chez Le Pen et Zemmour, pour la TVA comme pour l'impôt sur les sociétés."
k=M('le-pen','ticpe')['claude']; a0="; + TVA à mi-chemin entre 0 et 5,5 % : 0,06 = 2,13 ; moins l'impôt sur les sociétés récupéré sur la part de l'accise payée par les entreprises (la moitié, comme pour la TVA ; 20 %, règle commune) : 2,07 × 50 % × 20 % = 0,21 → ≈ −1,9. Borne haute : volumes 2030 si les tendances 2025 continuent (−1,9 brut, −1,7 net) ; borne basse : chiffre du camp (−3,9), hors calcul, net au taux de 17,5 % sur la moitié (−3,6)"
assert k['formula'].endswith(a0) and k['note'].count(ISA)==1 and k['central']==-1.9
SET('le-pen','ticpe',-2.0,-3.6,-1.8,k['formula'][:-len(a0)]+"; + TVA sur la part qui n'est pas payée par les entreprises (63 %), au taux de 5,5 % du programme : 2,07 × 63 % × 5,5 % = 0,07 → 2,14 ; moins l'impôt sur les sociétés récupéré sur la part de l'accise payée par les entreprises (37 %, SDES ; 20 %, règle commune) : 2,07 × 37 % × 20 % = 0,15 → ≈ −2,0. Borne haute : volumes 2030 si les tendances 2025 continuent (−1,9 brut, −1,8 net) ; borne basse : chiffre du camp (−3,9), hors calcul, net au taux de 17,5 % sur 37 % (−3,6)",
    note=k['note'].replace(ISA,ISA2))
k['inputs']=k['inputs']+[IN_SDES]
k=M('zemmour','accise')['claude']; a0="+ TVA assise sur cette part d'accise, à mi-chemin entre 0 (entreprises) et 20 % : 0,8 ; moins l'impôt sur les sociétés récupéré sur la part payée par les entreprises (la moitié, comme pour la TVA ; 20 %, règle commune) : 8,2 × 50 % × 20 % = 0,8 → ≈ −8,2. Borne haute : accise seule, nette de l'impôt sur les sociétés (−7,4) ; borne basse : chiffre du camp (−12), net au taux de 17,5 % sur la moitié (−10,95)"
assert k['formula'].endswith(a0) and k['note'].count(ISA)==1 and k['central']==-8.2
SET('zemmour','accise',-8.6,-11.2,-7.6,k['formula'][:-len(a0)]+"+ TVA assise sur cette part d'accise, sur la part qui n'est pas payée par les entreprises (63 %), à 20 % : 8,2 × 63 % × 20 % = 1,0 ; moins l'impôt sur les sociétés récupéré sur la part payée par les entreprises (37 %, SDES ; 20 %, règle commune) : 8,2 × 37 % × 20 % = 0,6 → ≈ −8,6. Borne haute : accise seule, nette de l'impôt sur les sociétés (−7,6) ; borne basse : chiffre du camp (−12), net au taux de 17,5 % sur 37 % (−11,2)",
    note=k['note'].replace(ISA,ISA2))
k['inputs']=k['inputs']+[IN_SDES]
# S154 et S156 : impôt sur le revenu récupéré = médiane des chiffrages publiés du même mécanisme : iFRAP 2023 (2,05 Md€ pour 18,64 Md€, 11,0 %),
# Institut Montaigne 2022 (11 %), évaluation préalable du PLF 2018 (17,1 % pour les salariés du privé, barème de 2018, avant la baisse de la
# première tranche) → 11,0 % au centre, 17,1 % (chiffre officiel, barème plus ancien) pour la borne qui récupère le plus d'impôt, l'autre borne
# inchangée dans chaque fiche ; base des trois fiches CSG : DSS 2025 (12,0 Md€ par point, chiffre officiel le plus récent)
AN273="https://www.assemblee-nationale.fr/dyn/opendata/RAPPANR5L15B0273-tIII.html"
IN_IR11=[dict(IN_IR,label="Impôt sur le revenu récupéré : taux commun (iFRAP)",value="rendre déductibles les 2,4 points de CSG non déductibles des revenus d'activité (18,64 Md€ en 2021) coûterait « probablement » 2,05 Md€ d'impôt sur le revenu par an (≈ 2,0 ; 1,8 Md€ pour les 16,4 Md€ des seuls salaires) : 11,0 % de la CSG devenue déductible"),
    {"label":"Impôt sur le revenu récupéré : taux commun (Gouvernement)","value":"hausse de la CSG déductible de 2018 : « a été appliqué le taux marginal d'imposition moyen constaté pour les contribuables déclarant les revenus correspondants » : actifs privés 17,1 % (11 Md€ → 1,9 Md€), agents publics 17,9 %, indépendants 15,8 %, revenus de remplacement 20,9 % (barème de 2018, avant la baisse de la tranche à 14 % à 11 %)","source":"Assemblée nationale, rapport général n° 273, tome III, article 38 du PLF 2018 (tableau « Source : évaluation préalable »)","url":AN273},
    {"label":"Impôt sur le revenu récupéré : taux commun (Institut Montaigne)","value":"« il faut tenir compte de la hausse de l'IR pour les revenus imposés au taux marginal de 11 % » sur les 6,8 points déductibles","source":"Institut Montaigne (présidentielle 2022, CSG de Zemmour)","url":"https://www.institutmontaigne.org/presidentielle-2022/eric-zemmour/baisser-le-taux-de-la-csg-sur-les-revenus-dactivite-de-92-a-25"}]
IRR2="moins l'impôt sur le revenu récupéré (règle commune des prélèvements déductibles du revenu imposable, la même dans les deux sens : 11,0 % de la part déductible, médiane des chiffrages publiés : iFRAP 2023, 11,0 % ; Institut Montaigne 2022, 11 % ; évaluation préalable du PLF 2018, 17,1 % pour les salariés du privé, barème de 2018, retenu en borne)"
def _ir11(k):
    n0=len(k['inputs']); k['inputs']=[i for i in k['inputs'] if 'ifrap.org/budget-et-fiscalite/pourquoi-il-faut-rendre-la-csg' not in i['url']]+IN_IR11; assert len(k['inputs'])>=n0+1
k=M('retailleau','menages')['claude']; f0=k['formula']; a=[IRR," : les cotisations salariales sont entièrement déductibles, 15 × 10,7 % = 1,6 → −13,4 ;","; borne haute : 70 % en 2030, net de l'impôt récupéré (−10,8)."]
assert all(f0.count(x)==1 for x in a) and (k['central'],k['low'],k['high'])==(-15.5,-17.1,-10.8)
SET('retailleau','menages',-15.5,-17.1,-10.2,f0.replace(a[0],IRR2).replace(a[1]," : les cotisations salariales sont entièrement déductibles, 15 × 11,0 % = 1,65 → −13,35 ;")
    .replace(a[2],"; borne haute : 70 % en 2030, impôt récupéré au taux de 17,1 % : 0,7 × (−15 × 0,829 − 2,1) = −10,2."))
_ir11(k)
k=M('glucksmann','heritages')['claude']; f0=k['formula']; a=[IRR,"15 × 6,8/9,2 × 10,7 % = 1,2 → −2,4 Md€","; borne haute +1,6 (recette égale aux 15 Md€ rendus, mesure conçue neutre ; baisse prise sur la part déductible de la CSG ou sur les cotisations salariales, entièrement déductibles : 15 × 10,7 %)"]
assert all(f0.count(x)==1 for x in a) and (k['central'],k['low'],k['high'])==(-2.4,-8.0,1.6)
a1="Instrument non précisé dans les déclarations retrouvées (« transférer directement sur la fiche de paie », Public Sénat, 24/08/2026) : lu comme une baisse de la CSG sur les salaires"; assert k['note'].count(a1)==1
SET('glucksmann','heritages',-2.4,-8.0,2.6,f0.replace(a[0],IRR2).replace(a[1],"15 × 6,8/9,2 × 11,0 % = 1,2 → −2,4 Md€")
    .replace(a[2],"; borne haute +2,6 (recette égale aux 15 Md€ rendus, mesure conçue neutre ; baisse prise sur la part déductible de la CSG ou sur les cotisations salariales, entièrement déductibles, impôt récupéré au taux de 17,1 % : 15 × 17,1 %)"),
    note=k['note'].replace(a1,"Instrument : « CSG progressive » (plan de sortie de crise du 22/10/2026), barème non publié : lu comme une baisse de la CSG sur les salaires"))
_ir11(k); k['inputs']=k['inputs']+[{"label":"Instrument (plan du 22/10/2026, n° 5)","value":"« une augmentation immédiate du pouvoir d'achat des salariés par la mise en place d'une CSG progressive » ; barème non publié","source":GPLAN_S,"url":GPLAN}]
k=M('zemmour','csg')['claude']; f0=k['formula']; a=["impôt sur le revenu récupéré au même ratio que la CSG déductible de Lisnard (iFRAP 2023 : 2,0 Md€ pour 18,64 Md€, soit 10,7 %) ≈ 8,8 Md€ → −101,6 Md€","borne haute −80,6 (périmètre du camp, 87,5 Md€ hors parts de la Cades et de l'Unédic, même retour d'impôt)"]
assert all(f0.count(x)==1 for x in a) and (k['central'],k['low'],k['high'])==(-101.6,-110.4,-80.6)
SET('zemmour','csg',-101.4,-110.4,-76.4,f0.replace(a[0],"impôt sur le revenu récupéré au taux commun de 11,0 % (règle commune des prélèvements déductibles du revenu imposable, médiane des chiffrages publiés : iFRAP 2023, 11,0 % ; Institut Montaigne 2022, 11 % ; évaluation préalable du PLF 2018, 17,1 %) ≈ 9,0 Md€ → −101,4 Md€")
    .replace(a[1],"borne haute −76,4 (périmètre du camp, 87,5 Md€ hors parts de la Cades et de l'Unédic, impôt récupéré au taux de 17,1 % : 87,5 × 6,8/9,2 × 17,1 % = 11,1)"))
_ir11(k)
IN_DSS=[i for i in M('lisnard','csg_actifs')['claude']['inputs'] if i['label']=="CSG sur les revenus d'activité 2025"]; assert len(IN_DSS)==1
k=M('lisnard','csg_deductible')['claude']; assert (k['central'],k['low'],k['high'])==(-2.4,-3.5,-2.0) and k['note'].startswith("Base 2021 non revalorisée")
SET('lisnard','csg_deductible',-3.8,-6.0,-3.2,"Base 2025 : CSG sur les revenus d'activité 110,4 Md€ pour 9,2 points, soit 12,0 Md€ par point (DSS, chiffre officiel le plus récent, même base que la fiche « CSG des actifs » et la fiche CSG de Zemmour) ; 2,4 points de CSG non déductible + 0,5 point de CRDS = 2,9 points × 12,0 = 34,8 Md€ rendus déductibles ; impôt sur le revenu perdu au taux commun de 11,0 % (règle commune des prélèvements déductibles du revenu imposable, médiane des chiffrages publiés : iFRAP 2023, Institut Montaigne 2022, évaluation préalable du PLF 2018) → −3,8 Md€ ; borne basse −6,0 (taux de 17,1 %, évaluation préalable du PLF 2018 pour les salariés du privé, barème de 2018) ; borne haute −3,2 (CSG seule, 2,4 points, à 11,0 %). Le chiffrage de l'iFRAP (2,05 Md€ pour 18,64 Md€ en 2021, salaires déclarés à l'impôt) donne le taux, pas la base",
    note="Revenus de remplacement (pensions, allocations) non chiffrés : base non relevée. Une loi de finances suffit.")
k['inputs']=IN_DSS+[i for i in k['inputs'] if 'ifrap.org' not in i['url']]+IN_IR11
k=M('lisnard','csg_actifs')['claude']; assert (k['central'],k['low'],k['high'])==(-29.2,-31.6,-26.2)
SET('lisnard','csg_actifs',-27.8,-31.6,-25.9,"2,6 points × 12,0 Md€ par point (CSG sur les revenus d'activité 2025 : 110,4 Md€ pour 9,2 points, DSS, même base que la fiche CSG de Zemmour et la fiche « CSG et CRDS déductibles ») = 31,2 Md€ ; avec la déductibilité de toute la CSG et de la CRDS (fiche « CSG et CRDS déductibles », −3,8, comptée à part), la part déductible passe de 6,8 à 7,1 points : impôt sur le revenu −0,4 (0,3 point × 12,0 × 11,0 %, taux commun) ; total des deux mesures −31,6, dont −3,8 comptés dans l'autre fiche → −27,8 (soit −31,2 + 2,6 × 12,0 × 11,0 % : la baisse est prise sur la part déductible) ; borne basse −31,6 (inchangée : baisse sans impôt récupéré, déductibilité étendue comptée ici) ; borne haute −25,9 (impôt récupéré au taux de 17,1 %, évaluation préalable du PLF 2018 : −31,2 + 2,6 × 12,0 × 17,1 %)")
_ir11(k)
D['asof']='31 octobre 2026'

# --- review 31 : verdicts et textes, relecture du 31/10 (31/10/2026) ; registre S162 à S178
# Relecture indépendante du 31/10 (constats 4 à 37, lot « verdicts et textes ») ; chaque constat revérifié sur les données du jour.
# S162 et S163 : le verdict porte sur la voie juridique et pratique de la mesure, ni sur son coût ni sur l'écart entre le chiffre du camp et
# le chiffrage (montré par le chiffrage, pour tous) : le critère « rendement surévalué » est retiré. Dépenses et baisses de prélèvements non
# financées : une seule règle, celle qui change le moins de verdicts. Inventaire du 31/10 : 89 fiches qui coûtent (effet central négatif ou
# coût indicatif des non chiffrables, hors « Exige une révision »), 48 « faisable », 37 « sous conditions », 4 « très difficile ». Lecture (a),
# « faisable » par décret ou loi ordinaire avec des paramètres publiés, « financement non précisé dans la mesure » dit dans l'obstacle,
# « sous conditions » réservé à une condition identifiée hors de la décision : 13 verdicts changent. Lecture (b), « sous conditions » pour
# toute mesure non financée : 49 changent. Lecture (a) retenue, la même pour tous les types (enseignants, impôts et cotisations, dépenses).
FNP="financement non précisé dans la mesure"
def V(cid,mid,old,new,ob=None):
    m=M(cid,mid); assert m['verdict']==old,(cid,mid,m['verdict']); m['verdict']=new
    if ob: m['obstacle']=ob
def OB(cid,mid,ob): M(cid,mid)['obstacle']=ob
def NOTE(cid,mid,note): M(cid,mid)['claude']['note']=note
def REP(cid,mid,field,a,b):
    k=M(cid,mid)['claude']; assert k[field].count(a)==1,(cid,mid,field,a); k[field]=k[field].replace(a,b)
# (a) dépenses et baisses de prélèvements non financées : « faisable » quand rien d'autre que le financement ne manque (S162)
V('le-pen','retraites','sous_conditions','faisable',"Par la loi ; "+FNP+" ; détail de la réforme annoncé pour le 17/11.")
V('glucksmann','retraites','sous_conditions','faisable',"Par la loi ; "+FNP+" ; modulation selon la pénibilité non publiée.")
TPROF="Par la loi de finances et par décret (grilles) ; "+FNP+"."
V('philippe','profs','sous_conditions','faisable',TPROF); V('lisnard','profs','sous_conditions','faisable',TPROF); V('glucksmann','ecole','sous_conditions','faisable',TPROF)
OB('attal','profs',TPROF); OB('retailleau','profs',TPROF)
NOTE('philippe','profs',"Financement annoncé par la baisse du nombre d'élèves : non compté (même règle pour toutes les hausses des enseignants).")
NOTE('lisnard','profs',"Hausse liée par le candidat à une réorganisation et aux économies de son plan : financement non compté (même règle pour toutes les hausses des enseignants).")
NOTE('glucksmann','ecole',"Seul chiffrage de la hausse graduée : celui du candidat (aucun chiffrage indépendant) ; la part +10 % pour tous suit la valeur commune. Baisse des effectifs par classe (à effectif enseignant constant selon le camp) et rénovation des écoles non chiffrées.")
V('lisnard','is20','sous_conditions','faisable',"Par la loi de finances ; "+FNP+".")
TCSG="Par la loi de financement de la Sécurité sociale ; perte de recettes de la Sécurité sociale à compenser ; "+FNP+"."
V('lisnard','csg_actifs','sous_conditions','faisable',TCSG)
V('retailleau','menages','sous_conditions','faisable',"Par les lois de finances et de financement de la Sécurité sociale ; barème des cotisations et forme du relais de MaPrimeRénov' non publiés ; "+FNP+".")
# même baisse uniforme de la CSG (S167) : l'argument des dispositifs dégressifs censurés ne vaut que pour une baisse dégressive
V('zemmour','csg','tres_difficile','faisable',TCSG)
NOTE('zemmour','csg',"Hors total : proposée en 2026 par Sarah Knafo, non reprise par le candidat. Les dispositifs censurés en 2000, 2014 et 2015 étaient des baisses dégressives, comme la version de 2022 (9,2 % → 2,5 % jusqu'à 2 000 € net) ; la suppression uniforme chiffrée ici a le même verdict que la baisse uniforme de Lisnard.")
# conditions identifiées hors de la décision : même verdict que les mesures de même situation juridique
V('melenchon','chomage','faisable','sous_conditions',"Convention d'assurance chômage et décret ; "+FNP+".")
OB('philippe','chomage',"Convention d'assurance chômage et décret ; jours de carence : par la loi.")
V('melenchon','hopitaux','faisable','sous_conditions',"Par la loi de financement de la Sécurité sociale ; 10 000 soignants à recruter ; "+FNP+".")
V('melenchon','cantine','faisable','sous_conditions',"Par la loi de finances ; restauration scolaire organisée par les collectivités (communes, départements, régions) : mise en œuvre avec elles ; "+FNP+".")
V('philippe','heures_sup','faisable','sous_conditions',"Par la loi de financement de la Sécurité sociale ; heures concernées fixées par accord d'entreprise, volume non publié (mesure non chiffrable) ; recoupe l'exonération existante ; "+FNP+".")
# obstacles des mesures « faisable » non financées : le manque de financement est dit, et seulement lui
for cid,mid,ob in [('le-pen','tva-produits-essentiels',"Par la loi de finances, dans les limites de la directive TVA ; baisse en partie captée par les marges ; "+FNP+"."),
                   ('melenchon','jeunes',"Par la loi de finances ; "+FNP+"."),
                   ('melenchon','point_indice',"Un décret suffit ; "+FNP+"."),
                   ('melenchon','smic',"Un décret suffit ; coût des allègements de cotisations et effet sur l'emploi peu qualifié ; "+FNP+"."),
                   ('glucksmann','smic',"Un décret suffit ; coût des allègements de cotisations et effet sur l'emploi peu qualifié ; "+FNP+"."),
                   ('philippe','fonds_climat',"Par la loi de finances ; financement par redéploiement non précisé."),
                   ('philippe','jeunes_parents',"Par la loi de finances ; "+FNP+" ; coût non vérifié indépendamment (impôt payé par les foyers ayant un enfant de moins de 3 ans non publié)."),
                   ('attal','bebe',"Une loi de finances suffit ; "+FNP+"."),
                   ('retailleau','cotisations',"Par la loi de financement de la Sécurité sociale ; "+FNP+"."),
                   ('retailleau','ia',"Par la loi de finances ; "+FNP+" ; économies attendues de l'IA non chiffrées indépendamment."),
                   ('lisnard','impots',"Par la loi de financement de la Sécurité sociale ; "+FNP+" (le candidat lie ses baisses d'impôts aux économies de son plan)."),
                   ('lisnard','succession',"Par la loi de finances ; baisse conditionnée par le candidat à la réduction de la dépense ; "+FNP+"."),
                   ('zemmour','succession',"Par la loi de finances ; "+FNP+"."),
                   ('zemmour','famille',"Par la loi de finances et la loi de financement de la Sécurité sociale ; "+FNP+".")]:
    OB(cid,mid,ob)
# impôts de production : même obstacle (S167), CVAE déjà supprimée par la loi (règle commune)
TPROD="Par les lois de finances et de financement de la Sécurité sociale ; compensation des collectivités pour la CFE ; "+FNP+"."
for cid in ('le-pen','zemmour','retailleau'): OB(cid,'production',TPROD)
OB('philippe','production',"Aides supprimées non identifiées (liste non publiée) ; CVAE déjà supprimée d'ici 2030 par la loi.")
# impôts nouveaux et économies : pas de « financement non précisé » (S167)
TREND="rendement dépendant des comportements (départs, optimisation)"
OB('le-pen','iff',"Par la loi de finances ; "+TREND+".")
OB('melenchon','ttf',"Par la loi de finances ; rendement dépendant du volume des transactions.")
OB('zemmour','anah',M('retailleau','fin_maprimerenov')['obstacle'])
# taxe Zucman : mêmes éléments chez Glucksmann et Mélenchon (S167)
OB('glucksmann','zucman',"Taxe Zucman : avis défavorable du Conseil d'État ; risque de censure pour caractère confiscatoire (Conseil constitutionnel) ; "+TREND+".")
OB('melenchon','fiscalite',"Taxe Zucman : avis défavorable du Conseil d'État ; ISF, Zucman et héritages cumulés : risque de censure pour caractère confiscatoire (Conseil constitutionnel) ; "+TREND+".")
# retours à 62 ans et reculs de l'âge : obstacle type, sans élément propre à un camp (S167)
OB('melenchon','retraites',"Par la loi ; échéance du passage à 60 ans non publiée ; "+FNP+".")
OB('philippe','retraites',"Par la loi ; capitalisation alimentée par les excédents de l'Agirc-Arrco, régime géré par les partenaires sociaux ; exemptions non chiffrées.")
OB('lisnard','retraites',"Par la loi ; calendrier du recul et de la bascule vers la capitalisation non publié ; coût de la transition (double cotisation) non chiffré.")
OB('zemmour','retraites',"Par la loi ; âge retenu (64 ou 65 ans) non tranché ; coût de la transition vers la capitalisation non chiffré.")
OB('retailleau','retraites',"Par la loi ; calendrier non publié ; coût de la transition vers la capitalisation non chiffré.")
OB('attal','retraites',"Par la loi ; décotes, surcotes et durée de cotisation non publiées.")
# AME et renouvelables : même mesure, même obstacle, même verdict (S167) ; l'AME passe par une loi, sans condition hors de la décision
TAME="Une loi suffit ; report de dépenses vers l'hôpital (soins urgents)."
for cid in ('le-pen','retailleau','lisnard','zemmour'): V(cid,'ame','sous_conditions','faisable',TAME)
OB('zemmour','enr',M('le-pen','enr')['obstacle'])
NOTE('zemmour','enr',"Les 8 Md€ du camp ≈ tout le soutien actuel, contrats en cours compris : seuls les nouveaux soutiens peuvent être arrêtés, comme chez Le Pen et Retailleau.")
# obstacles génériques remplacés par le paramètre qui manque
OB('attal','ia',"Part nouvelle des 100 Md€ publics non publiée (fonds européens et crédits existants cités).")
OB('attal','batiments_scolaires',"Périmètre, part de l'État et part déjà prévue non publiés ; bâtiments des collectivités.")
OB('lisnard','foncier',"Taux et rendement de la fiscalité foncière de remplacement non publiés ; droits de mutation perçus par les départements.")
OB('philippe','famille',"Seuils de dégressivité et aides remplacées non publiés.")
OB('retailleau','travail',"Par la loi ; RSA versé par les départements ; modalités du plafond à 70 % du SMIC non publiées.")
OB('melenchon','recherche',"Par la loi de finances ; 40 000 recrutements statutaires à bâtir ; trajectoire 2027-2032 non publiée.")
# S163 : verdicts qui reposaient sur le rendement, revus avec la voie juridique
V('le-pen','fraude','tres_difficile','sous_conditions',"Prélèvement de la TVA à la source : mécanisme non publié ; un paiement scindé de la TVA suppose une dérogation à la directive TVA, accordée par le Conseil de l'UE à l'unanimité (art. 395) ; pour le reste, moyens de contrôle à bâtir, rendement lié aux contrôles effectivement menés.")
NOTE('le-pen','fraude',"Le camp compte 18 Md€ sur la TVA (Institut de l'Entreprise) ; l'écart de TVA total était estimé à 12,1 Md€ en 2023 (Commission européenne). Comme pour toutes les fiches, l'écart entre le chiffre du camp et le chiffrage est montré par le chiffrage et ne fonde pas le verdict ; si le mécanisme publié est un paiement scindé, le verdict devient « très difficile » (accord à l'unanimité).")
M('le-pen','fraude')['claude']['inputs']+=[{"label":"Dérogation à la directive TVA","value":"« The Council, acting unanimously on a proposal from the Commission, may authorise any Member State to introduce special measures for derogation from the provisions of this Directive […] to prevent certain forms of tax evasion or avoidance » (art. 395, paragraphe 1)","source":"Directive 2006/112/CE, art. 395 (legislation.gov.uk, copie des textes de l'UE)","url":"https://www.legislation.gov.uk/eudr/2006/112/article/395/data.html"},
    {"label":"Paiement scindé autorisé par le Conseil (Italie)","value":"TVA des fournisseurs des administrations versée sur un compte bloqué : dérogation aux articles 206 et 226 de la directive, sur la base de l'article 395, paragraphe 1","source":"Décision d'exécution (UE) 2015/1401 du Conseil, 14/07/2015","url":"https://legislation.gov.uk/eudn/2015/1401/pdfs/eudn_20151401_adopted_en.pdf"}]
OB('melenchon','fraude',"Par la loi de finances : effectifs de contrôle à reconstituer (recrutements) ; rendement lié aux contrôles effectivement menés.")
OB('retailleau','fraude',"Par la loi et des moyens de contrôle à bâtir ; rendement lié aux contrôles effectivement menés.")
V('zemmour','aide_developpement','tres_difficile','sous_conditions',"Crédits nationaux : par la loi de finances ; engagements multilatéraux et conventions déjà signés restent à payer ; part de l'aide versée par le budget de l'UE : unanimité des 27, comptée 0 comme « Moins payer à l'UE ».")
V('lisnard','depense','tres_difficile','sous_conditions',"Économies non ventilées : chaque poste identifié est chiffré dans sa propre fiche ; 80 % restitués en baisses de prélèvements.")
# S165 : revenu familial de Retailleau, condition de 5 ans de résidence et de travail = même situation juridique que les autres aides réservées
V('retailleau','revenu_familial','sous_conditions','bloque',"Chemin : la condition de 5 ans de résidence et de travail pour les familles étrangères suppose une révision de la Constitution (égalité devant les aides, condition censurée en 2024), par l'article 89 (vote identique de l'Assemblée et du Sénat, puis référendum), comme les autres aides réservées ; le reste (revenu familial à la place de 12 aides) relève de la loi, liste des aides remplacées non publiée.")
NOTE('retailleau','revenu_familial',"Indicatif : de 0 à +1,5 Md€ selon le camp (41 + 0,6 à 0,8 − 40,3) ; non vérifiable sans la liste des aides. Le coût annoncé de 40,3 Md€ correspond à 240 € × 12 mois × ≈ 14 millions d'enfants, sans le doublement au 3e enfant (registre). Même situation juridique que les aides réservées après cinq ans de la fiche immigration du candidat et que celles de Lisnard : « Exige une révision ».")
# S164 : plans de postes, même critère (toutes les sorties, hors secteurs épargnés), même obstacle type, mêmes bornes
SORT="sorties de la fonction publique civile ≈ 2,4 millions en 5 ans (dont ≈ 720 000 départs à la retraite ; DGAFP)"
COLL="collectivités et hôpitaux hors du contrôle direct de l'État"
IN_SORT=next(i for i in M('lisnard','fonction')['claude']['inputs'] if i['label']=='Sorties de la fonction publique civile 2024')
BPOST="Bornes (règle commune des plans de postes) : basse, un départ à la retraite sur trois non remplacé (144 000 par an, DGAFP 2025) sur 3,5 ans"
OB('philippe','fonction',"Non-remplacement de départs, sans licenciement possible : plus de 250 000 postes sur le quinquennat ; "+SORT+" ; "+COLL+".")
OB('retailleau','etat',"Non-remplacement de départs, sans licenciement possible : 400 000 postes en 5 ans ; "+SORT+" ; "+COLL+" ; agences : missions à reprendre.")
OB('lisnard','fonction',"Non-remplacement de départs, sans licenciement possible : plus de 400 000 postes sur le mandat ; "+SORT+" ; "+COLL+" ; agences, ARS et DREAL : missions à reprendre.")
OB('le-pen','etat',"Fin des intercommunalités et des métropoles : libre administration des collectivités ; agences : liste non publiée, missions à reprendre.")
V('zemmour','fonctionnaires','tres_difficile','sous_conditions',"Non-remplacement de départs, sans licenciement possible : 800 000 postes en 5 ans ; "+SORT+", dont environ 37 % dans les secteurs épargnés (2,2 millions d'agents sur 5,9) ; "+COLL+".")
m=M('attal','fonctionnaires'); assert m['proposal']=="Supprimer 100 000 postes publics par départs volontaires et non-remplacements, hors Éducation, Armées, Justice et Intérieur."
m['proposal']="Supprimer 100 000 postes de fonctionnaires d'État par départs volontaires et non-remplacements, hors Éducation nationale, Armées, Justice et Intérieur."
m['obstacle']="Non-remplacement de départs et départs volontaires indemnisés, sans licenciement possible : 100 000 postes de l'État, sur ≈ 800 000 agents hors ministères épargnés (Éducation nationale, Armées, Justice et Intérieur : plus des deux tiers des 2,57 millions d'agents de l'État)."
k=m['claude']; assert k['formula']==POST+" ; 100 000 postes × 70 % × 30,8 k€ ≈ +2,2 Md€" and (k['low'],k['high'])==(1.5,4.3)
SET('attal','fonctionnaires',2.2,0.7,3.1,POST+" ; 100 000 postes × 70 % × 30,8 k€ ≈ +2,2 Md€. "+BPOST+", rapporté aux agents visés (≈ 800 000 hors ministères épargnés, sur 5,88 millions : 13,6 %) : 168 000 × 13,6 % ≈ 22 900 postes × 30,8 k€ ≈ +0,7 ; haute, plan entièrement réalisé en 2030 : 100 000 × 30,8 k€ ≈ +3,1")
k['inputs'].append({"label":"Postes et ministères visés","value":"100 000 postes de fonctionnaires d'État ; Éducation nationale, Armées, Justice et Intérieur épargnés (plus des deux tiers des 2,57 millions d'agents de l'État) : l'effort porte sur environ 800 000 agents","source":"Public Sénat","url":"https://www.publicsenat.fr/actualites/politique/reduction-de-nombre-de-fonctionnaires-le-virage-a-180-degres-de-gabriel-attal"})
k=M('philippe','fonction')['claude']; assert k['formula']==POST+" ; 250 000 postes × 70 % × 30,8 k€ ≈ +5,4 Md€" and (k['low'],k['high'])==(2.7,8)
SET('philippe','fonction',5.4,5.2,7.7,POST+" ; 250 000 postes × 70 % × 30,8 k€ ≈ +5,4 Md€. "+BPOST+" : 168 000 postes × 30,8 k€ ≈ +5,2 ; haute, plan entièrement réalisé en 2030 : 250 000 × 30,8 k€ ≈ +7,7. Opérateurs et agences (« des dizaines » fusionnés ou supprimés) : hors valeur commune des agences, qui vise la plupart d'entre elles ; rien de compté (voir la note)")
k=M('zemmour','fonctionnaires')['claude']; assert k['central']==17.2 and (k['low'],k['high'])==(9.7,17.2)
SET('zemmour','fonctionnaires',17.2,3.2,24.6,"Règle commune : 61,6 k€ par poste, moitié rendue aux agents, 70 % du plan en 2030 : 800 000 × 70 % × 30,8 k€ = +17,2 Md€ (même calcul que Philippe, Attal, Retailleau et Lisnard) ; le camp compte toutes les sorties (2,3 M en 5 ans), le critère retenu pour tous les plans de postes (sorties toutes causes, hors secteurs épargnés). "+BPOST+", rapporté aux agents hors secteurs épargnés ((5,9 − 2,2)/5,9 ≈ 62,7 %) : 168 000 × 62,7 % ≈ 105 400 postes × 30,8 k€ ≈ +3,2 ; haute, plan entièrement réalisé en 2030 : 800 000 × 30,8 k€ ≈ +24,6",
    note="Reprise par le candidat le 17/09/2026 (BFMTV) ; plan publié sur budget2027.fr. Les sorties disponibles relèvent du verdict, avec le même critère pour tous les plans de postes : ≈ 2,4 millions de sorties de la fonction publique civile en 5 ans (481 600 en 2024, DGAFP), dont environ 63 % hors secteurs épargnés, pour 800 000 postes. Fipeco (30 à 40 Md€) chiffre l'effet complet d'une réduction effective, sans part rendue aux agents ni montée en charge ; la règle commune (moitié rendue, 70 % du plan en 2030) vaut pour tous les plans de postes.")
k['inputs'].append(IN_SORT)
for i in k['inputs']: i['source']=i['source'].replace("Shango Media, agrégateur à signaler","Shango Media, agrégateur")
REP('retailleau','etat','formula',"Bornes de la partie postes comme pour les 400 000 postes de Lisnard :","La mesure entre dans la valeur commune des agences (suppression de la quasi-totalité des agences). Bornes de la partie postes (règle commune des plans de postes, comme Lisnard) :")
REP('retailleau','etat','note',"carence surévaluée (3 Md€ annoncés, 0,1 mesuré)","carence : 3 Md€ annoncés, 0,11 Md€ comptés (216 − 108 M€, Public Sénat ; même valeur que Philippe)")
REP('lisnard','fonction','formula',"Borne basse : un départ à la retraite sur trois","Bornes (règle commune des plans de postes) : basse, un départ à la retraite sur trois")
REP('lisnard','fonction','formula',"agences 0 ; borne haute : plan entièrement réalisé en 2030,","agences 0 ; haute, plan entièrement réalisé en 2030 :")
REP('lisnard','fonction','formula',"ARS, DREAL et DDTM nommées par le candidat : missions reprises, ni économie propre publiée ni chiffrage indépendant au-delà de la valeur commune","La mesure entre dans la valeur commune des agences (le candidat supprime « l'essentiel » des agences) ; ARS, DREAL et DDTM, nommées par le candidat, y sont comprises : missions reprises, sans économie propre publiée ni chiffrage indépendant, comme les ARS du plan de Zemmour, non comptées")
REP('le-pen','etat','formula',"borne basse 0, borne haute 1,06.","borne basse 0 (réduction jugée « très volontariste » par le Sénat), borne haute 1,06 (−8 % des 13,2 Md€ de fonctionnement des opérateurs) ; la mesure entre dans la valeur commune des agences (suppression de la plupart des agences et opérateurs).")
t0=C['zemmour']['claude_total']; a0="associations 1 à 2, ARS et autres agences 2)"; assert t0['missing'].count(a0)==1
t0['missing']=t0['missing'].replace(a0,"associations 1 à 2, ARS 1 et autres agences nommées 1 : agences nommées, hors valeur commune des agences, qui vise la suppression ou la fusion de la plupart d'entre elles ; économies sans chiffrage indépendant, comme les ARS de Lisnard, sans économie propre)")
# S169 : textes périmés. Agences : l'écart entre le montant annoncé et la valeur commune n'est écrit dans aucun obstacle ni résumé (Le Pen, Retailleau)
assert C['retailleau']['total']['independent']=="aucun chiffrage global ; agences 0,5 à 3 Md€ contre 12,5 annoncés ; AME 1,5 Md€/an au plus"
C['retailleau']['total']['independent']="aucun chiffrage global"
NOTE('melenchon','fraude',"Règle commune pour la fraude : leviers du Conseil d'analyse économique correspondant au champ de la mesure, dans la limite du chiffre du camp (Le Pen 1,0 ; Mélenchon 2,0 ; Retailleau 4,1).")
m=M('retailleau','fraude'); assert m['claimed_md']==1.2
m.update(proposal="Lutte contre la fraude fiscale et aux aides (5 Md€) et contre la fraude sociale (4 Md€) : 9 Md€ par an en 2032 (plan du 12/10/2026).",claimed="9 Md€ par an en 2032 (plan du 12/10/2026, fiches 5 et 10)",claimed_md=9)
m=M('retailleau','retraites'); assert m['claimed']=="42 Md€ sur 5 ans, dont 12 Md€ par la décote"
m.update(claimed="Mesures d'âge (63/65 ans, carrières longues) : 12 Md€ par an en 2032 (plan du 12/10/2026)",claimed_md=12)
REP('retailleau','retraites','formula',"Lecture corrigée : 12 Md€ = niveau de 2032, pas un cumul.","Plan du 12/10/2026 : 12 Md€ par an en 2032 (niveau annuel, pas un cumul).")
NOTE('retailleau','retraites',"Le départ à 63 ans avec décote peut avoir un effet dès 2028 (décote sur les nouveaux retraités), dans un sens ou dans l'autre selon les générations ; sans chiffrage indépendant du dispositif, la valeur commune s'applique, comme pour Philippe, Lisnard et Zemmour.")
m=M('retailleau','production'); assert m['claimed']=="51 Md€ rendus d'ici 2032 (21 ménages, 30 entreprises)"
m['claimed']="15 Md€ d'impôts de production supprimés par an en 2032, dans 51 Md€ de baisses (21 pour les ménages, 30 pour les entreprises ; plan du 12/10/2026)"
REP('retailleau','production','note',"Chiffres du camp différents selon les documents (51 Md€ cumulés contre 40 Md€ par an).","Montants du plan du 12/10/2026 lus comme des niveaux annuels de 2032 (fiche 14 : 51 Md€ de baisses, dont 30 pour les entreprises), la même lecture que pour les cotisations ; un autre document du camp donne 40 Md€ par an.")
# S171 : bornes sur les rendements officiels, comme Le Pen (C3S et CFE 2027 à 17,5 %, de l'année précédente à 20 %)
k=M('retailleau','production')['claude']; a0="bornes de la fiche (−16 et −8) nettes de la même façon (17,5 % et 20 %) : −13,2 et −6,4"; assert k['formula'].count(a0)==1 and k['central']==-8.2
SET('retailleau','production',-8.2,-8.6,-8.1,k['formula'].replace(a0,"bornes sur les rendements officiels, comme Le Pen : basse, C3S prévue en 2027 (5,47) et CFE de 2025 accrue de sa hausse de 2025 (part industrielle : 24,4 % × 8,75 = 2,13), impôt récupéré à 17,5 % : (5,47 + 2,8 + 2,13) × 0,825 = −8,6 ; haute, rendements de l'année précédente (C3S 2025 5,34 ; part industrielle de la CFE 2024, 24,4 % × 8,03 = 1,96) à 20 % : −8,1 ; forfait social au montant du camp (registre)").replace("registre) (CVAE retirée : déjà supprimée par la loi ; heures au-delà de 1 623 heures exonérées : fiche à part)","registre). CVAE retirée : déjà supprimée par la loi ; heures au-delà de 1 623 heures exonérées : fiche à part"))
k=M('zemmour','retraites')['claude']; assert (k['central'],k['low'],k['high'])==(1.8,0,5.8)
SET('zemmour','retraites',1.8,1.8,5.8,"Le droit actuel mène déjà à 64 ans : en 2030, seule compte la fin de la suspension de la réforme de 2023 (+1,8 Md€), que l'âge retenu soit 64 ou 65 ans ; 65 ans après les 64 ans : effet à partir de 2032 (Cour des comptes 2025) ; borne haute +5,8 si le recul était accéléré (même règle et mêmes bornes que Philippe et Lisnard)",note="Capitalisation : coût de transition non chiffré.")
k=M('zemmour','anah')['claude']; assert (k['central'],k['low'],k['high'])==(2.0,2.0,4.0)
SET('zemmour','anah',2.0,1.2,2.1,"Part publique de l'Anah, même base que la fin de MaPrimeRénov' de Retailleau : dotation de l'État 1,45 + recettes des quotas carbone ≈ 0,6 ≈ +2,0 Md€ ; la part financée par les certificats d'économies d'énergie est payée par les fournisseurs, hors budget, sans effet sur le solde (règle « part publique seulement ») ; mêmes bornes que Retailleau : basse, dotation prévue au PLF 2027 seule (1,23) ; haute, dotation 2026 et plafond des quotas carbone (1,45 + 0,6 = 2,05)",
    note="Dossiers engagés à payer. Part publique seulement, comme la fin de MaPrimeRénov' de Retailleau : le budget total de l'agence (4,01 Md€ après gel) comprend la part financée par les certificats d'économies d'énergie, hors budget.")
REP('retailleau','fin_maprimerenov','formula',"borne basse : dotation prévue au PLF 2027 seule (1,23 Md€)","borne basse : dotation prévue au PLF 2027 seule (1,23 Md€) ; borne haute : dotation 2026 et plafond des quotas carbone (1,45 + 0,6 = 2,05)")
# S170 : quotient familial, même décomposition et même valeur pour le doublement du plafond (médiane Institut Montaigne / iFRAP)
k=M('lisnard','quotient')['claude']; assert (k['central'],k['low'],k['high'])==(-3.3,-6.6,-2.2)
SET('lisnard','quotient',-2.2,-6.6,-1.0,"Aucun chiffrage publié du déplafonnement intégral ; il coûte au moins le doublement du plafond. Même décomposition que Zemmour : doublement du plafond 3,3 Md€ (Institut Montaigne 2022) ou 1,0 à 1,3 (iFRAP 2022), médiane ≈ 2,2, la valeur retenue pour la même composante chez Zemmour → central −2,2 (plancher) ; borne haute −1,0 (bas de l'iFRAP) ; borne basse −6,6 (hypothèse : deux fois le doublement de l'Institut Montaigne). Les allocations familiales universelles (0,8 chez Zemmour) ne font pas partie de la mesure",
    note="Central = plancher (coût du seul doublement) faute de chiffrage du déplafonnement complet ; à revoir dès qu'un chiffrage DGFiP, IPP ou parlementaire est trouvé.")
k=M('zemmour','famille')['claude']; assert (k['central'],k['low'],k['high'])==(-3.0,-4.1,-1.8)
k['formula']="Même décomposition que Lisnard : doublement du plafond du quotient familial 3,3 Md€ (Institut Montaigne 2022) ou 1,0 à 1,3 (iFRAP 2022), médiane ≈ 2,2 ; allocations familiales universelles 0,8 (les deux sources) → ≈ −3,0 Md€ ; bornes : Institut Montaigne (−4,1) et bas de l'iFRAP (−1,8)"
# notes de travail publiées (S168) : arbitrages tranchés par les règles communes, consignes et identifiants du registre retirés
NOTE('le-pen','ir-moins-30-ans',"Base 2022. La fiche PDF de synthèse de l'Institut Montaigne de 2024 affiche 0,7 Md€, contre 3,7 sur sa page de synthèse et 3,65 dans le chiffrage de 2022 dont elle dit partir : les deux valeurs publiées entrent dans la médiane (écart noté au registre). L'Institut Montaigne juge la mesure « probablement inconstitutionnelle » (égalité devant l'impôt) ; l'exonération des salaires des étudiants de moins de 26 ans existe déjà (art. 81 bis du CGI) : risque de censure sur un point précis, d'où « sous conditions ».")
NOTE('le-pen','dutreil',"Le chiffrage de l'Institut Montaigne de 2024 pour la même mesure (5,3) égale le coût total du pacte actuel, ce qui suggère un calcul qui ne tient pas compte des 75 % déjà exonérés ; la règle commune (médiane ajustée aux paramètres en vigueur) donne 1,8, la valeur de 2024 restant en borne basse.")
NOTE('le-pen','donations',"Version 2026 : grands-parents alignés sur les parents (100 000 € tous les 10 ans).")
REP('le-pen','ticpe','note',"Simulateur (S071) : baisse par litre","Dans le simulateur : baisse par litre")
REP('melenchon','af-apl','note',"Montant des allocations familiales tiré d'un exposé des motifs : à remplacer par les comptes de la Cnaf. ","")
REP('melenchon','ttf','note',"vérifier le taux en vigueur en 2026 avant de retenir l'écart (base 2024 : 0,3 %)","chiffrage de l'Institut Montaigne sur le taux de 2024 (0,3 %), taux en vigueur en 2026 à relever (registre)")
REP('melenchon','recherche','note'," (S001/S037)","")
REP('melenchon','recherche','note',"À reprendre avec le programme","À revoir avec le programme")
NOTE('philippe','chomage',"Dans le privé, les 3 jours de carence existent déjà pour les indemnités de la Sécurité sociale ; le site ne dit pas que l'employeur ne pourra plus les couvrir (à la différence du jour « d'ordre public » de Retailleau) : aucun effet compté. Le simulateur applique trois jours de carence dans le public et le privé.")
NOTE('philippe','premier_contrat',"Financement par les dividendes de l'État : recette déjà existante, donc sans effet propre sur le solde.")
REP('philippe','armees','note',"À trancher : échéance non publiée, règle par défaut appliquée.","Échéance non publiée : règle commune par défaut (fin du quinquennat, 70 % en 2030).")
REP('retailleau','immigration','note',"Statut de l'OID tranché (S087) : ses estimations ne sont pas reprises telles quelles.","Les estimations de l'Observatoire de l'immigration et de la démographie (association qui prend position sur le sujet) ne sont pas reprises telles quelles.")
REP('retailleau','chomage','note',"Verdict proposé : sous conditions (convention d'assurance chômage et décret ; risque de report des ruptures conventionnelles vers les licenciements). ","")
REP('lisnard','succession','note',"Verdict proposé : faisable (« Une loi de finances suffit ; baisse conditionnée par le candidat à la réduction de la dépense »), comme pour Zemmour. À TRANCHER (changement important du total).","La condition posée par le candidat porte sur le financement, pas sur la voie juridique : « faisable » (loi de finances), comme la même mesure chez Zemmour.")
REP('lisnard','foncier','note'," Verdict proposé : sous conditions.","")
REP('zemmour','accise','note',"Verdict proposé : faisable (loi de finances ; les taux restent au-dessus des minima de la directive 2003/96).","Les taux restent au-dessus des minima de la directive 2003/96 : une loi de finances suffit.")
REP('zemmour','ue','note',"Verdict proposé : très difficile (unanimité des 27), comme Le Pen.","Unanimité des 27, comme pour Le Pen.")
NOTE('zemmour','rsa3',"Fourchette indicative 0 à +4,8. Le paramètre du candidat est publié (3 ans, personnes aptes au travail, lues comme celles tenues de s'inscrire à France Travail) ; seule manque une donnée publique, la part des allocataires au-delà de 3 ans, que le site de la DREES (inaccessible les 28 et 31/10) doit donner : la mesure sera comptée avec la même base que le RSA de Retailleau (≈ +4,2) dès qu'elle est relevée (registre). Droit à des « moyens convenables d'existence » pour qui ne peut pas travailler (alinéa 11 du Préambule de 1946) : « sous conditions ».")
REP('zemmour','rsa3','formula',"(site inaccessible le 28/10)","(site inaccessible les 28 et 31/10)")
OB('zemmour','rsa3',"Par la loi ; droit à des moyens convenables d'existence pour qui ne peut pas travailler (alinéa 11 du Préambule de 1946) : aptitude au travail à définir ; RSA versé par les départements.")
for i in M('zemmour','rsa3')['claude']['inputs']: i['source']=i['source'].replace("(d'après la DREES ; à vérifier à la source)","(d'après la DREES ; chiffre non relu à la source, site de la DREES inaccessible)")
NOTE('zemmour','succession',"Hors total : non reprise par le candidat. Même base que Lisnard : droits de succession exécutés en 2024, 16,0 Md€ (Voies et moyens). Reprise par le candidat recherchée (registre).")
NOTE('le-pen','part-fiscale',"Chiffrage de l'Institut Montaigne de 2024, réalisé avec le modèle LexImpact ; le quotient familial de Lisnard (déplafonnement) n'a pas de chiffrage publié et suit la même décomposition que celui de Zemmour.")
# S172 : une valeur par référence ; même libellé que la source (Institut Montaigne : « pertes d'emploi »)
for cid in ('melenchon','glucksmann'):
    e=M(cid,'smic')['estimates'][0]; assert 'institutmontaigne' in e['url'] and '230 000 à 380 000' in e['value']
    e.update(source="Institut Montaigne (SMIC à 1 600 € net)",value="19 Md€/an (17-21) ; 230 000 à 380 000 pertes d'emploi")
REP('le-pen','tva','note',"gazole 1,98 €/l, SP95-E10 1,89 €/l, environ 7 % au-dessus des moyennes de 2022 (1,85 et 1,77 €/l)","gazole 1,98 €/l, SP95-E5 1,94 €/l, environ 7 % au-dessus des moyennes de 2022 (1,85 et 1,81 €/l)")
for i in M('le-pen','tva')['claude']['inputs']:
    if i['value']=="gazole 1,978 €/l ; SP95-E10 1,892 (moyennes de 2022 : 1,848 et 1,765)": i['value']="gazole 1,978 €/l ; SP95-E5 1,938 (moyennes de 2022 : 1,848 et 1,809)"
NOTE('philippe','ingenieurs',"Indicatif : si toutes les places étaient nouvelles et publiques, 60 000 diplômés de plus par an × 3 ans × 12 250 € (dépense moyenne par étudiant à l'université, même coût que les places à l'université de Mélenchon) ≈ 2,2 Md€ à terme, ≈ −1,5 en 2030 (70 %) ; −1,0 si un tiers des places sont dans des écoles privées.")
IN_PROF10={"label":"+10 % pour tous les enseignants (Institut Montaigne 2022, salaires de 2019 ; valeur commune remise aux salaires de 2024 : 3,9 Md€)","value":"≈ 3,3 Md€/an","source":"Institut Montaigne (2022)","url":"https://www.institutmontaigne.org/presidentielle-2022/legislatives-2022/ensemble/revaloriser-les-salaires-des-enseignants-de-10"}
for cid,mid in (('attal','profs'),('glucksmann','ecole')):
    k=M(cid,mid)['claude']; n0=sum(1 for i in k['inputs'] if i['source']=="Institut Montaigne (valeur commune)"); assert n0==1,(cid,mid)
    k['inputs']=[IN_PROF10 if i['source']=="Institut Montaigne (valeur commune)" else i for i in k['inputs']]
k=M('attal','profs')['claude']; assert k['high']==-1.8
for i in k['inputs']:
    if i['label']=="Salaire net moyen 2024": i.update(label="Salaire net moyen des enseignants en 2024",value="3 190 €/mois (Insee, équivalent temps plein, base de la valeur commune) ; 3 090 € selon la DEPP (salaire individuel, enseignants de l'Éducation nationale seulement)",source="DEPP, NI 2026-36 (qui cite l'Insee Première n° 2100)")
SET('attal','profs',-1.9,-2.8,-1.7,"Chiffre du candidat : 2,5 à 3 Md€ ; 70 % en 2030 (règle commune) ≈ −1,9 ; borne haute : part explicite seule, +200 € net = +6,3 % de 3 190 € (salaire net moyen de 2024 de la valeur commune) → 2,4 Md€ au barème commun (3,9 par +10 %), 70 % = −1,7 ; borne basse : ≈ 4 Md€ si les 500 € concernent une large part des enseignants, 70 % = −2,8")
# S173 : adjectifs de jugement et coquilles
REP('le-pen','suramortissement','note',"Aucun chiffrage indépendant trouvé Repères :","Aucun chiffrage indépendant trouvé. Repères :")
REP('le-pen','proches-aidants','note',"sans montant Paramètres","sans montant. Paramètres")
REP('melenchon','hopitaux','note',"du NFP Dont ≈ 0,6 Md€ pour 10 000 soignants au coût commun d'un poste public (61,6 k€).","du NFP. Les 10 000 soignants coûtent ≈ 0,6 Md€ au coût commun d'un poste public (61,6 k€).")
for i in M('melenchon','fiscalite')['claude']['inputs']:
    if i['value']=="14 à 34 % (14 à 34 %)": i['value']="14 à 34 %"
# S166 : règle d'or par référendum, même fiche que celle d'Attal pour Le Pen, Philippe et Retailleau (même voie : même verdict)
RO=M('attal','regle_or'); assert RO['verdict']=='bloque' and RO['claude']['formula']=="Règle de procédure, sans effet direct sur le solde"
LANDOT=RO['estimates'][0]
CH89="Chemin : article 89, vote identique de l'Assemblée et du Sénat puis référendum ; l'article 11 est contesté."
TA722="https://www.assemblee-nationale.fr/13/pdf/ta/ta0722.pdf"
for cid,prop,cl,ob,ins in [
  ('le-pen',"Inscrire dans la Constitution, par référendum, une règle d'or budgétaire : déficit ramené de 4,9 % du PIB en 2027 à 2,4 % en 2033, sous le seuil qui stabilise la dette, jusqu'au retour de la dette sous 60 % du PIB.","Déficit de 2,4 % du PIB en 2033",CH89,
   [{"label":"Règle d'or proposée","value":"inscription dans la Constitution par référendum ; déficit de 4,9 % du PIB en 2027, 3,9 % en 2030, 2,4 % en 2033 ; exceptions votées aux trois cinquièmes","source":"LCP (2/10/2026), tribune de la candidate dans L'Opinion (1/10)","url":"https://lcp.fr/actualites/budget-comment-fonctionnerait-la-regle-d-or-que-marine-le-pen-veut-faire-adopter-par"}]),
  ('philippe',"Inscrire dans la Constitution, par référendum, une règle d'or de maîtrise des déficits ; déficit ramené à 2 % du PIB à la fin du quinquennat.","Déficit de 2 % du PIB en fin de quinquennat",CH89,
   [{"label":"Règle d'or proposée","value":"« Inscrire dans la Constitution une règle d'or de maîtrise des déficits via un référendum » ; déficit ramené « à 2 % du PIB à la fin du quinquennat »","source":"Site d'Édouard Philippe, « Pour une France plus prospère »","url":"https://www.edouardphilippe.fr/priorites/pour-une-france-plus-prospere"}]),
  ('retailleau',"Soumettre au référendum, dans les cent jours, la règle d'or de 2011 (texte voté par les deux assemblées) : plafond de dépenses annuel et minimum de recettes nouvelles inscrits dans la Constitution.","Non chiffré",
   "Chemin : article 89 ; le texte de 2011, déjà voté en termes identiques par l'Assemblée et le Sénat (13/07/2011), ne devient définitif qu'après approbation par référendum ou par le Congrès : le référendum suffit.",
   [{"label":"Texte de 2011","value":"projet de loi constitutionnelle relatif à l'équilibre des finances publiques, « voté par les deux assemblées du Parlement en termes identiques » ; « ce projet ne deviendra définitif, en application de l'article 89 de la Constitution, qu'après avoir été approuvé par référendum ou par le Parlement réuni en Congrès » ; lois-cadres fixant « pour chaque année, un plafond de dépenses et un minimum de mesures nouvelles afférentes aux recettes »","source":"Assemblée nationale, texte adopté n° 722 (13/07/2011)","url":TA722},
    {"label":"Proposition du candidat","value":"référendum dans les cent jours sur la règle d'or de 2011","source":"Fiches presse du camp (12/10/2026), fiche 15","url":RFP}])]:
    est=[dict(LANDOT)]+([{"source":"Assemblée nationale, texte adopté n° 722","year":2011,"value":"Texte voté en termes identiques par les deux assemblées ; définitif après référendum ou Congrès (article 89)","low_md":None,"high_md":None,"url":TA722}] if cid=='retailleau' else [])
    ADD(cid,{"id":"regle_or","theme":"institutions","title":"Règle d'or par référendum","proposal":prop,"claimed":cl,"claimed_md":None,"estimates":est,"consensus":"isolé","verdict":"bloque","obstacle":ob,
      "claude":{"id":"regle_or","central":0,"low":0,"high":0,"method":"ascendant","formula":RO['claude']['formula'],"inputs":ins,"note":RO['claude']['note'],"nc":True}})
D['asof']='31 octobre 2026'

# --- review 32 : simulateur et affichage, relecture du 31/10 (31/10/2026)
# Relecture indépendante du 31/10, lot « simulateur, affichage, Vie quotidienne » (la Vie quotidienne est dans life.py, l'affichage dans
# template.html, la typographie et la méthode dans build.py, le contrôle « une URL, une année » dans run.py). Totaux inchangés.
D['asof']='31 octobre 2026'
# (0) Salaire des enseignants : toute fiche « enseignants » comptée donne sa ligne au simulateur, avec le paramètre publié par le candidat ;
# hausse publiée en fourchette (« jusqu'à ») : montant minimal retenu, l'autre borne en note (même règle qu'Attal, +200 € « jusqu'à 500 € »).
# Glucksmann : « +10 % de salaire pour tous les enseignants » (Capital, 30/08/2026, propos sur France 2), jusqu'à +25 % en milieu de carrière dans le primaire.
# Retailleau : « 135 euros nets de plus par mois en début de carrière, jusqu'à 300 euros en milieu » (Les Républicains, « Éducation », 31/08/2026, p. 3 et 9).
sg=C['glucksmann']['sim']; assert not sg.get('enseignants_pct') and 'sans montant' in sg['fonctionnaires']
sg['enseignants_pct']=10; sg['enseignants_note']="+10 % pour tous d'ici la fin du mandat, jusqu'à +25 % en milieu de carrière dans le primaire (montant minimal retenu)"
sg['fonctionnaires']="Enseignants : +10 % pour tous, jusqu'à +25 % en milieu de carrière dans le primaire, sur 5 ans ; moins d'élèves par classe en primaire."
sr=C['retailleau']['sim']; assert not sr.get('enseignants_eur') and not sr.get('enseignants_pct')
sr['enseignants_eur']={"montant":135,"note":"+135 € net par mois en début de carrière, ≈ +300 € au cœur de la carrière (montant minimal retenu)"}
for c0 in D['candidates']:  # contrôle : une fiche « enseignants » comptée ⇒ un paramètre au simulateur
    for m in c0['measures']:
        if m['id'] in ('profs','ecole') and 'nseignant' in m['title'] and m.get('claude') and not m.get('a_confirmer') and not m['claude'].get('nc'):
            assert c0['sim'].get('enseignants_pct') or c0['sim'].get('enseignants_eur'), f"simulateur : {c0['id']}.{m['id']} sans paramètre enseignants"
# (1) Gel des prestations : chaque prestation gelée est nommée dans gel_status (le simulateur ne gèle que celles-là) ; Attal, « toutes les
# prestations sociales gelées, sauf les petites retraites » : pensions, minima, allocations familiales et APL ; Lisnard : pensions seules.
C['attal']['sim']['gel_status']=['retraite','minima','af','apl']
assert C['lisnard']['sim']['gel_status']==['retraite']
# (29) Textes du simulateur alignés sur les fiches. Retailleau : seuil « zéro cotisation » de 1 623 heures par an (livret « Le travail
# gagnant », p. 6, 10 et 20 : « Le seuil est fixé à 1 623 heures par an, au lieu de 1 607 heures aujourd'hui ») ; Zemmour : CSG et successions
# = version 2026 de S. Knafo, comme les fiches ; Attal : le gel de 2028 ne dit pas si les allocations chômage sont concernées.
assert '1 607 h' in C['retailleau']['sim']['overtime']['label']
C['retailleau']['sim']['overtime']={"label":"Heures au-delà de 1 623 h par an sans cotisation sociale, salariale ni patronale (CSG et CRDS dues ; exonération d'impôt actuelle maintenue)"}
sz=C['zemmour']['sim']
assert 'programme 2022' in sz['heritage'][0]['effet'] and 'programme 2022' in sz['salaire_note'] and 'programme 2022' in sz['independants']
sz['heritage']=[{"seuil":100000,"effet":"Abolition des droits de succession : proposée en 2026 par S. Knafo, non reprise par le candidat (en 2022 : abattements de 200 000 €), donc non comptée ici ; la plupart des héritages en ligne directe sous 100 000 € par enfant ne sont déjà pas taxés."}]
sz['salaire_note']="Suppression de la CSG sur les revenus d'activité : proposée en 2026 par S. Knafo, non reprise par le candidat (en 2022 : baisse jusqu'à 2 000 € net), donc non comptée ici."
sz['independants']="Concernés par la suppression de la CSG sur les revenus d'activité proposée en 2026 par S. Knafo, non reprise par le candidat (non comptée)."
assert 'probablement' in C['attal']['sim']['chomeurs']
C['attal']['sim']['chomeurs']="Réforme de l'assurance chômage de 2024 : 8 mois de travail sur 20 pour ouvrir des droits, 15 mois d'indemnisation au plus. Gel des prestations en 2028 : application aux allocations chômage non précisée."
# (2, 20) Sources faibles : domaines exacts (le nom d'hôte est testé, pas une sous-chaîne : franceinfo.fr, radio publique, n'est pas un
# agrégateur ; « info.fr/ » ne visait aucun autre site des données) ; agrégateurs de la Vie quotidienne ajoutés à la même liste.
for d0,d1 in (('info.fr/',None),('monvote2027','monvote2027.fr'),('wikiglucksmann','wikiglucksmann.fr')):
    WEAK.remove(d0)
    if d1: WEAK.append(d1)
WEAK.extend(['repere2027.fr','france-vote.fr'])
assert D['weak_domains'] is WEAK
# (32) Une année (de publication) et une attribution par source. Le Pen : la commission d'enquête du Sénat citée par un article de 2026 →
# le rapport lui-même (n° 807, 2025), même entrée que chez Retailleau ; même titre pour un même document (MoneyVox, Capital, Public Sénat).
SYN807="https://www.senat.fr/rap/r24-807-1/r24-807-1-syn.pdf"; T807="Sénat, commission d'enquête sur les agences, rapport n° 807"
e=next(e for e in M('le-pen','etat')['estimates'] if e['source']=="Commission d'enquête du Sénat"); assert e['year']==2026
e0=next(e for e in M('retailleau','etat')['estimates'] if e['url']==SYN807)
e.update(source=T807,year=2025,value=e0['value'],url=SYN807); e0['source']=T807
TITRES={"https://www.moneyvox.fr/retraite/actualites/98707/abroger-la-reforme-des-retraites-et-le-depart-a-64-ans-combien-ca-coute":"Étude d'impact du Gouvernement et Institut Montaigne (MoneyVox, AFP)",
        "https://www.publicsenat.fr/actualites/politique/2-a-3-milliards-deconomies-sur-les-agences-de-letat-pourquoi-le-chiffre-de-la-ministre-interroge-la-commission-denquete-du-senat":"Public Sénat (Gouvernement ; commission d'enquête du Sénat)"}
CAP="https://www.capital.fr/votre-carriere/salaires-des-enseignants-raphael-glucksmann-assure-vouloir-les-augmenter-d-au-moins-10-pour-tous-1529686"
n0=0
for c0 in D['candidates']:
    for m in c0['measures']:
        for x in m['estimates']+(m.get('claude') or {}).get('inputs',[]):
            if x['url'] in TITRES: x['source']=TITRES[x['url']]; n0+=1
            elif x['url']==CAP:
                x['source']="Capital (30/08/2026)"+(", propos du candidat sur France 2" if c0['id']=='glucksmann' else ", entretien du candidat au Monde" if c0['id']=='attal' else ""); n0+=1
assert n0==12, n0  # 2 estimations et 4 données d'entrée MoneyVox, 2 estimations Public Sénat, 2 estimations et 2 données d'entrée Capital

# --- review 33 : liens rouverts le 31/10 (31/10/2026) ; registre S027, S193
# Les 17 adresses restées sans réponse au contrôle du 31/10 rouvertes avec Chromium, curl et un second accès au web : deux sont mortes.
# (1) Page des annexes du PLFSS sur securite-sociale.fr : 404 (site réorganisé) → l'annexe 3 du PLFSS 2025 elle-même, appendice p. 64 :
# « CSG sur les revenus d'activité » 110 386 M€ prévus en 2025 (vérifié le 31/10). (2) PDF du discours de Saint-Raphaël de D. Lisnard :
# le fichier n'est plus sur le stockage du parti (accès refusé, alors que les autres fichiers du même dossier répondent ; déjà le cas le 27/10)
# → compte rendu officiel du meeting par Nouvelle Énergie (3/07/2026), qui reprend les mêmes chiffres : « 80 milliards d'euros d'économies
# dès la première année, puis 200 milliards d'euros par an à la fin du quinquennat ».
ANX3_OLD="https://www.securite-sociale.fr/la-secu-en-detail/loi-de-financement/annexes"
ANX3="https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/PLFSS/2025/PLFSS2025-Annexe03.pdf"
STR_OLD="https://www.unenouvelleenergie.fr/app/uploads/2026/07/Discours-de-David-Lisnard-a-Saint-Raphael.pdf"
STR_CR="https://www.unenouvelleenergie.fr/a-saint-raphael-david-lisnard-lance-sa-campagne-pour-faire-gagner-la-france-qui-fait/"
STR_L="Nouvelle Énergie, compte rendu du meeting de Saint-Raphaël (3/07/2026)"
x=next(i for i in M('lisnard','csg_actifs')['claude']['inputs'] if i['url']==ANX3_OLD)
x.update(url=ANX3,source="DSS, PLFSS 2025, annexe 3, appendice p. 64 : 110 386 M€ prévus en 2025 (même base que la fiche CSG de Zemmour)")
n0=0
for mid in ('depense','cotisations'):
    m=M('lisnard',mid)
    for x in m['estimates']+m['claude']['inputs']:
        if x['url']==STR_OLD:
            x['url']=STR_CR; n0+=1
            if x.get('source')=="Discours de Saint-Raphaël": x['source']=STR_L
            if x.get('value')=="80 Md€ en an 1, ≥200 Md€ en fin de mandat": x['value']="80 Md€ dès la première année, 200 Md€ par an à la fin du quinquennat"
assert n0==3, n0
assert ANX3_OLD not in json.dumps(D) and STR_OLD not in json.dumps(D)

# --- review 34 : une source qui parle pour le candidat, chaque proposition (31/10/2026) ; registre S193, S106 (volet « Vie quotidienne » : life.py)
# Lisnard, TVA unique à 25 % : seul un site non officiel (lisnard.cards) la lui attribue ; son programme dit la question de la TVA « pas
# tranchée » et sa tribune du 16/04/2026 parle seulement de simplifier les taux. Même règle que la Vie quotidienne (une proposition sans source
# qui parle pour le candidat n'est pas affichée) : retirée de la liste « non compté » et de la note du simulateur. Sans effet sur les totaux.
t=C['lisnard']['claude_total']; assert t['missing'].count('TVA unique à 25 %, ')==1
t['missing']=t['missing'].replace('TVA unique à 25 %, ','')
sc=C['lisnard']['sim']; n0=len(sc['tous'])
sc['tous']=[x for x in sc['tous'] if not x.startswith('TVA unique')]; assert len(sc['tous'])==n0-1
D['asof']='31 octobre 2026'

# --- review 35 : même règle d'attribution dans les fiches (31/10/2026) ; registre S194
# Zemmour, sortie de la CEDH : seule source, le programme des européennes de 2024 de Reconquête (document de parti antérieur à la désignation,
# règle S133) ; rien dans le programme de 2022 ni dans une source de 2026 qui parle pour lui (S194). Retirée de la proposition de la fiche, de la
# liste « non compté » et du résumé (bloc des résumés), comme dans la Vie quotidienne. L'obstacle garde la dénonciation de la CEDH, chemin
# juridique de la suppression du regroupement familial (art. 8 de la Convention). Fiche non chiffrable : totaux inchangés.
m=M('zemmour','cedh'); a0="Supprimer le regroupement familial, sortir de la CEDH (programme 2024), référendum sur l'immigration (2022, non reconfirmé)."
assert m['proposal']==a0
m['proposal']="Supprimer le regroupement familial ; référendum sur l'immigration (2022, non reconfirmé)."
t=C['zemmour']['claude_total']; assert t['missing'].count('sortie de la CEDH, ')==1
t['missing']=t['missing'].replace('sortie de la CEDH, ','')

# --- review 36 : quiz, familles de propositions (01/11/2026) ; registre S199
# Deux propositions de la même famille ne s'affrontent plus et une famille ne revient qu'une fois par partie : data/quiz_familles.json,
# calcul des familles dans build.py, tirage dans template.html. Aucune donnée de fiche ne change.
D['asof']='1er novembre 2026'

# --- review 37 : veille du 31/10 au 1/11 et propositions non affichées (01/11/2026) ; registre S195, S113 (volet « Vie quotidienne » : life.py)
# Décisions du porteur du 1/11, même règle pour les 8 ; chaque source rouverte le 1/11. Aucun total ne change (listes « non compté », sources).
# (1) Régularisation des sans-papiers : aucun coût public direct publié ; l'effet sur les cotisations n'est chiffré pour la France par aucune
# source vérifiée (paramètres de rendement non publiés ; l'étude espagnole de 2005 n'est pas transposée) → liste « non compté », dans les deux
# sens et chez tous ceux qui en publient une : Glucksmann (≈ 300 000, RTL 28/10, franceinfo 29/10), Le Pen (« zéro régularisation », porte-parole
# de campagne, RTL 28/10), Mélenchon (synthèse des contributions de son site, 17/07/2026). Philippe (« verrou Schengen ») : règle européenne qui
# soumet toute régularisation massive d'un État membre à l'accord des autres, sans effet direct sur les comptes publics français : rien.
# (2) Le Pen, « imposer les surprofits » tirés des crises (compte X officiel, 29/10/2026) : ni taux, ni assiette, ni rendement → « non compté »,
# même règle que la taxe sur les superprofits de Glucksmann (hors total, fiche « chèque énergie ») et les « superprofits » de Mélenchon.
# (3) Lisnard, « simplifier les taux de TVA » (tribune du 16/04/2026) : taux non publiés → « non compté » (même règle que l'impôt résidentiel).
# (4) Le Pen, retraites : franceinfo (14/10/2026, citation de la candidate) ajouté comme source de la date du 17/11 ; chiffrage inchangé.
t=C['le-pen']['claude_total']; assert 'surprofits' not in t['missing'] and 'régularisation' not in t['missing']
t['missing']+=(", imposition des « surprofits » des multinationales tirés des crises (message de la candidate du 29/10/2026 : ni taux, ni assiette, ni rendement publiés)"
               ", fin des régularisations d'étrangers en situation irrégulière (« zéro régularisation », porte-parole de campagne, 28/10/2026 : effet sur les cotisations non chiffré, paramètres non publiés)")
t=C['glucksmann']['claude_total']; assert 'régularisation' not in t['missing']
t['missing']+=", régularisation d'environ 300 000 travailleurs sans papiers (28/10/2026 : effet sur les cotisations non chiffré, paramètres non publiés)"
t=C['melenchon']['claude_total']; assert 'régularisation' not in t['missing']
t['missing']+=", régularisation des travailleurs, étudiants et parents d'enfants scolarisés sans papiers (nombre non publié ; effet sur les cotisations non chiffré)"
t=C['lisnard']['claude_total']; assert t['missing'].count(', à confirmer en 2026 :')==1 and 'TVA' not in t['missing']
t['missing']=t['missing'].replace(', à confirmer en 2026 :',", simplification des taux de TVA (tribune du 16/04/2026 : taux non publiés), à confirmer en 2026 :")
M('le-pen','retraites')['claude']['inputs'].append({'label':'Date de présentation (14/10/2026)','value':"réforme présentée « de manière extrêmement précise » le 17 novembre : « Nous la présenterons de manière chiffrée »",
    'source':'franceinfo (14/10/2026)','url':'https://www.franceinfo.fr/elections/presidentielle/marine-le-pen-presentera-de-maniere-extremement-precise-sa-reforme-des-retraites-le-17-novembre_8237821.html'})
D['asof']='1er novembre 2026'

# --- review 38 : revue du 2/11 (02/11/2026) ; registre S140, S141, S201, S092, S155 (volet « Vie quotidienne » : life.py)
# Décisions du porteur du 2/11, même règle pour les 8 ; chaque source rouverte le 2/11. Aucun total ne change.
# (1) Glucksmann, baisse de la CSG : deux montants publiés (Face-à-Face BFMTV-RMC du 2/11, cités par écrit par BFMTV le même jour : « 100 euros
# par mois pour un salarié au salaire médian » et « 83 euros pour un salarié au Smic »). Règle du simulateur (tout paramètre annoncé et confirmé
# s'applique) : ces deux montants remplacent la répartition des 15 Md€ au prorata des salaires ; entre le SMIC et le salaire médian (2 238 € net,
# Insee Première n° 2132, 22/10/2026), interpolation linéaire (notre calcul) ; en dessous du SMIC, au prorata (temps partiel) ; au-dessus du
# salaire médian, rien, faute de barème publié (note). Fiche « héritages » inchangée en valeur (enveloppe de 15 Md€ du camp) ; note ajoutée.
# Même règle chez les autres : Lisnard publie un taux (appliqué), Retailleau aucun barème (répartition au prorata, signalée comme hypothèse).
# (2) Loi SRU, article 55 (S201) : le chiffrage de l'Institut Montaigne (≈ 1,1 Md€, programme Zemmour de 2022) repose sur une baisse de 20 % de
# la production de logements sociaux supposée par cette seule fiche ; règle écrite (une économie qui repose sur un comportement supposé par une
# seule note n'est pas comptée) → 0 chez Le Pen, Lisnard et Zemmour, même ligne dans leurs listes « non compté » ; le prélèvement sur les
# communes carencées (≈ 83 M€) est un transfert entre administrations, neutre selon la même fiche. Retailleau (objectifs gardés en volume en zone
# tendue) : mesure différente, rien.
BFM0211_CSG='https://www.bfmtv.com/politique/elections/presidentielle/manifestation-du-5-novembre-raphael-glucksmann-affirme-qu-il-sera-dans-la-rue-ce-jeudi-malgre-les-campagnes-de-harcelement_AV-202611020336.html'
INSEE_MED='https://www.insee.fr/fr/statistiques/9087193'
m=M('glucksmann','heritages'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-2.4,-8.0,2.6) and not any(i['url']==BFM0211_CSG for i in k['inputs'])
k['inputs']+=[{'label':'Barème partiel (2/11/2026)','value':"« 100 euros par mois pour un salarié au salaire médian » et « 83 euros pour un salarié au Smic » ; montant non publié au-dessus du salaire médian",
               'source':'BFMTV, Face-à-Face BFMTV-RMC (2/11/2026)','url':BFM0211_CSG},
              {'label':'Salaire net médian du secteur privé (2025)','value':"2 238 € par mois en équivalent temps plein",'source':'Insee Première n° 2132 (22/10/2026)','url':INSEE_MED}]
k['note']+=(" Barème partiel publié le 2/11/2026 (83 €/mois au SMIC, 100 €/mois au salaire médian, appliqué au simulateur) : les 15 Md€ ne tiennent que si"
            " la baisse décroît vite au-dessus du salaire médian, ce que le barème publié ne dit pas.")
sg=C['glucksmann']['sim']; assert sg['salaire_net']['prorata'] and sg['salaire_net']['gain_mensuel']==round(15e9/SQ['salaries']/12,1)
sg['salaire_net']={"points":[[SQ['smic_net'],83],[2238,100]],"public":"salariés",
 "note":"Baisse de la CSG sur les salaires annoncée le 2/11/2026 : 83 €/mois au SMIC, 100 €/mois au salaire médian (2 238 € net, Insee) ; entre les deux, interpolation (notre calcul) ; en dessous du SMIC, au prorata du salaire",
 "au_dela":"Baisse de la CSG au-delà du salaire médian (2 238 € net) : montant non publié, pas de gain calculé"}
SRU_NC="fin des quotas de logements sociaux (article 55 de la loi SRU) : économie qui dépend d'une baisse supposée de la construction, non comptée"
t=C['le-pen']['claude_total']; assert 'SRU' not in t['missing']; t['missing']+=", "+SRU_NC
t=C['lisnard']['claude_total']; assert 'SRU' not in t['missing'] and t['missing'].count(', à confirmer en 2026 :')==1
t['missing']=t['missing'].replace(', à confirmer en 2026 :',", "+SRU_NC+", à confirmer en 2026 :")
t=C['zemmour']['claude_total']; assert 'SRU' not in t['missing']; t['missing']+=", "+SRU_NC+" (programme de 2022, non reconfirmée)"
D['asof']='2 novembre 2026'

# --- review 39 : revue du 3/11 (03/11/2026) ; registre S148, S155, S176 à S178
# Décisions du porteur du 3/11, même règle pour les 8 ; chaque source rouverte le 3/11.
# (1) S176, Mélenchon, taxe sur les transactions financières : taux de 0,4 % en vigueur depuis le 1/04/2025 (Cour des comptes, rapport délibéré
# le 18/05/2026, p. 24 ; PLF 2026, Voies et moyens, p. 37) : droit en vigueur = situation de départ. Le chiffrage de l'Institut Montaigne (3,0,
# droit de 2024, taux de 0,3 %) comprend la hausse à « au moins 0,4 % » du programme de 2022 : elle est retirée, mesurée sur la même année que le
# chiffrage (rendement officiel de 2023, 1 605 M€, Cour p. 34) : 1,605 × 0,1/0,3 ≈ 0,5 → +2,5 (bornes +1,2 / +5,0). Aucun autre candidat n'a de
# mesure sur cette taxe.
# (2) S177, Le Pen, impôt sur le revenu des moins de 30 ans : la valeur de 0,7 Md€ ne figure que sur la carte de la fiche PDF de synthèse et égale
# celle de la carte voisine (impôt sur les sociétés des entreprises créées par un moins de 30 ans) ; la page de synthèse du même travail donne 3,7,
# comme le calcul de 2022 qu'elle reprend : seul chiffrage indépendant confirmé → −3,7 (bornes −3,7 / −2,0, chiffre du camp hors médiane).
# (3) S148, agences nommées, la même règle chez les 8 (méthode et CLAUDE.md) : missions reprises (par l'État, une autre structure, ou imposées
# par le droit) → valeur commune de 0,26 si le plan vise la plupart des agences, sinon 0 ; mission qui disparaît → part publique de son budget
# officiel (hors part payée hors budget, dispositifs exclus par la mesure ou déjà comptés ailleurs ; restes à payer non économisés) ; une ligne de
# 1 Md€ ou plus d'un budget publié donne une fiche, comptée sur le budget officiel. Zemmour, Ademe (ligne 9, 3,4 Md€, « hors dispositifs de soutien
# aux renouvelables déjà comptabilisés à la ligne 6 ») : +0,4 (bornes +0,3 / +0,4), Fonds chaleur exclu (la fiche « enr » ne compte que
# l'électricité : compté nulle part, pas de double compte). ARS et autres agences nommées (Zemmour), OFB (Retailleau, « à effectifs transférés »),
# ARS, DREAL et DDTM (Lisnard) : missions reprises, 0.
# (4) S178 : revenu familial de Retailleau et allocation de Philippe, notes indicatives sur les mêmes effectifs (Insee : 13,855 M de mineurs au
# 1/01/2026 ; familles selon le nombre d'enfants mineurs, recensement de 2023) ; mesures non chiffrables, hors total.
# (5) S151 : Le Pen, TVA sur l'énergie : le bois, visé par la ligne du contre-budget 2027, ajouté au texte ; chiffrage inchangé.
# (6) S155 : simulateur, impôt sur le revenu sur tous les gains de salaire, au barème du simulateur (template.html) ; ici, la part imposable des
# gains dus à une baisse de prélèvement (cotisations : 1 ; CSG non précisée : 6,8/9,2 ; Lisnard, CSG et CRDS rendues déductibles : 1).
# (7) Attal, « droit au brut » (site du candidat, depuis juillet 2026) : 250 € nets de plus par mois au salaire médian (2 238 €, Insee), même règle
# que Glucksmann le 2/11 (au prorata sous le point publié, rien au-delà, avec une note) ; la mesure reste hors total (barème et coût non publiés).
# (8) Veille : Retailleau, prêt à taux zéro pour tous les primo-accédants listé « non compté », comme celui de Le Pen ; (9) Le Pen, hausse de 10 %
# exonérée « jusqu'à 3 fois le SMIC » (porte-parole de campagne, BFMTV 2/11) précisée dans la liste « non compté » (la note du simulateur le dit déjà).
CC_TTF="https://www.ccomptes.fr/sites/default/files/2026-09/20260910_Taxe-sur-les-transactions-financieres.pdf"
VM26="https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1087930/file/PLF%202026%20-%20V%26M%20TI%20-%20Evaluations%20des%20recettes.pdf"
k=M('melenchon','ttf')['claude']; assert (k['central'],k['low'],k['high'])==(3.0,1.5,5.0)
SET('melenchon','ttf',2.5,1.2,5.0,"Institut Montaigne (2024, même mesure du programme NFP) : 3,0 Md€ retenus dans la synthèse, calculés sur le droit de 2024 (taux de 0,3 %) avec la hausse du taux « pour atteindre au moins 0,4 % » du programme de 2022 ; ce taux est en vigueur depuis le 1er avril 2025 (situation de départ) : sa part est retirée, mesurée sur la même année que le chiffrage avec le rendement officiel de 2023 (1 605 M€ au taux de 0,3 %, Cour des comptes) : 1,605 × 0,1/0,3 ≈ 0,5 ; 3,0 − 0,5 ≈ +2,5 Md€ (la fiche de l'Institut donne 9,3 en estimation haute : taux de 0,5 % étendu à l'intrajournalier, appliqué partout dans le monde) ; chiffre du camp (5) hors médiane, en borne haute ; borne basse −50 % (1,2)",
    note="Taux en vigueur : 0,4 % depuis le 1er avril 2025 (Cour des comptes, rapport délibéré le 18/05/2026) ; recette de 2,5 Md€ en 2025 et de 2,63 Md€ prévus en 2026 (projet de loi de finances pour 2026). Le chiffrage de l'Institut Montaigne part du taux de 2024 (0,3 %) et comprend la hausse à 0,4 % du programme de 2022, déjà votée : 0,5 Md€ retirés (rendement de 2023, 1,6 Md€, × 0,1/0,3). Taux et assiette non publiés par LFI en 2026. Pas de retour d'impôt sur les sociétés compté : la taxe est payée par l'acheteur de titres, quel qu'il soit (ménage, fonds, non-résident ou société) ; environ trois quarts sont payés par des investisseurs non-résidents (Cour des comptes, 2026), et la part payée par des sociétés imposables en France n'est pas établie.")
k['inputs']+=[{'label':'Taux en vigueur','value':"« Depuis son entrée en vigueur, ses principaux paramètres n'ont pas varié, à l'exception de son taux qui a été relevé à 0,3 % au 1er janvier 2017 puis à 0,4 % au 1er avril 2025 » (p. 24) ; « Environ trois quarts de la taxe sont acquittés par des investisseurs non-résidents » (p. 65)",
               'source':"Cour des comptes, « La taxe sur les transactions financières : un équilibre délicat entre rendement et régulation » (2026)",'url':CC_TTF},
              {'label':'Rendement de la taxe','value':"2023 : 1 605 M€ ; 2024 : 1 860 M€ ; 2025 : 2 526 M€ (tableau n° 3, p. 34)",'source':"Cour des comptes (2026)",'url':CC_TTF},
              {'label':'Prévision 2026','value':"« La prévision s'établit à 2 630 M€ en 2026, soit une hausse de +244 M€ par rapport à 2025 en raison de l'application en année pleine du taux relevé à 0,4 %. » (p. 37)",
               'source':"Annexe au projet de loi de finances pour 2026, « Évaluation des voies et moyens », tome I",'url':VM26}]
# (2) S177
MT24SYN="https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/synthese/"
m=M('le-pen','ir-moins-30-ans'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-2.2,-3.7,-0.7)
SET('le-pen','ir-moins-30-ans',-3.7,-3.7,-2.0,"Seul chiffrage indépendant confirmé : Institut Montaigne, 3,7 Md€ (page de synthèse de 2024, qui reprend le calcul de 2022 : 3,65 Md€, sans plafond, « sujet à caution ») ; la carte de la fiche PDF de synthèse de 2024 affiche 0,7 Md€, valeur contredite par la page de synthèse du même travail et par le calcul de 2022 dont elle dit partir, et identique à celle de la carte voisine (impôt sur les sociétés des entreprises créées par un moins de 30 ans) : non retenue ; le plafond de 4 SMIC de la version 2026 réduit peu le coût ; chiffre du camp (2,0) hors médiane, en borne haute",
    note="Base 2022 (données de 2019), sans plafond. La fiche PDF de synthèse de l'Institut Montaigne de 2024 affiche 0,7 Md€ ; la page de synthèse du même travail donne 3,7 Md€, comme le chiffrage de 2022 dont la fiche dit partir, et 0,7 Md€ est la valeur de la mesure voisine (impôt sur les sociétés des entreprises créées par un moins de 30 ans) : seule la valeur de 3,7 est retenue. L'Institut Montaigne juge la mesure « probablement inconstitutionnelle » (égalité devant l'impôt) ; l'exonération des salaires des étudiants de moins de 26 ans existe déjà (art. 81 bis du CGI) : risque de censure sur un point précis, d'où « sous conditions ».")
es=[e for e in m['estimates'] if e['url']==MT24]; assert len(es)==1 and es[0]['low_md']==-0.7
es[0].update(source="Institut Montaigne (2024), page de synthèse",value="Exonérer les jeunes de moins de 30 ans d'impôt sur le revenu : 3,7 Md€ (la carte de la fiche PDF, 0,7 Md€, reprend la valeur de la mesure voisine)",low_md=-3.7,high_md=-3.7,url=MT24SYN)
ins=[i for i in k['inputs'] if i['url']==MT24]; assert len(ins)==1
ins[0].update(label="Carte de la fiche PDF de synthèse (valeur non retenue)",value="0,7 Md€/an (p. 2), identique à la carte voisine sur l'impôt sur les sociétés des entreprises créées par un moins de 30 ans (p. 4) ; la page de synthèse du même travail donne 3,7 Md€")
# (3) S148
B27="https://www.budget2027.fr/"
SENRG26="https://www.senat.fr/rap/l25-139-310-1/l25-139-310-111.html"
SEN807T1="https://www.senat.fr/rap/r24-807-1/r24-807-11.pdf"
MI27="https://www.maire-info.com/budget-de-la%C2%A9tat/transition-a%C2%A9cologique-logement-outre-mera%E2%82%AC%C2%A6-ce-quil-faut-retenir-du-budget-2027-article-31139"
assert not any(x['id']=='ademe' for x in C['zemmour']['measures'])
ADD('zemmour',{"id":"ademe","theme":"depense","title":"Suppression de l'Ademe","proposal":"Supprimer l'Agence de l'environnement et de la maîtrise de l'énergie (Ademe), hors soutien aux énergies renouvelables.",
  "claimed":"3,4 Md€ (plan de 140 Md€)","claimed_md":None,
  "estimates":[{"source":"Plan budget2027.fr","year":2026,"value":"budget2027.fr, ligne 9 : « Suppression de l'Agence de l'environnement et de la maîtrise de l'énergie (Ademe), hors dispositifs de soutien aux renouvelables déjà comptabilisés à la ligne 6. 3,4 Md€ »","low_md":None,"high_md":None,"url":B27}],
  "consensus":"isolé","verdict":"faisable","obstacle":"Aides déjà accordées à payer (2,9 Md€ d'engagements fin 2023, surtout des restes à payer).",
  "claude":{"id":"ademe","central":0.4,"low":0.3,"high":0.4,"method":"ascendant",
    "formula":"Agence nommée dont la mission disparaît : part publique de son budget officiel (même règle que l'Anah), hors Fonds chaleur (soutien à la chaleur renouvelable, exclu par la ligne 9 elle-même) : budget de moyens 153 M€ + Fonds économie circulaire 95 + autres politiques 131 = 379 M€ (autorisations d'engagement de 2026, Sénat) ≈ +0,4 Md€ ; borne basse au projet de loi de finances pour 2027 (budget d'intervention réduit de 350 M€, dont 300 sur le Fonds chaleur) : 379 − 50 = 329 M€ ≈ +0,3 ; borne haute : valeur de 2026",
    "inputs":[{"label":"Budget de l'Ademe en 2026","value":"subvention de 2,09 Md€ en autorisations d'engagement (dont 856 M€ pour payer des engagements passés) et de 1,06 Md€ en crédits de paiement ; budget de moyens 153 M€ ; budget incitatif (autorisations d'engagement) : Fonds chaleur 800, Fonds économie circulaire 95, autres politiques 131, total 1 026 M€",
               "source":"Sénat, rapport général sur le projet de loi de finances pour 2026, Écologie, développement et mobilité durables (C. Lavarde, 24/11/2025)","url":SENRG26},
              {"label":"Projet de loi de finances pour 2027","value":"budget d'intervention de l'Ademe réduit de 350 M€, « entraînant une baisse de 300 millions d'euros sur le Fonds chaleur »","source":"Maire-info (2/10/2026)","url":MI27},
              {"label":"Agence supprimée, aides maintenues","value":"« si l'Ademe ou l'ANAH étaient supprimées, mais que les aides qu'elles apportent à des particuliers ou à des entreprises étaient maintenues, leur coût pèserait tout autant sur le budget de l'État » (p. 89) ; engagements hors bilan de l'Ademe fin 2023 : 2,9 Md€, « principalement des restes à payer » (p. 86)",
               "source":"Sénat, commission d'enquête sur les agences, rapport n° 807 (2025), tome I","url":SEN807T1},
              {"label":"Ligne 9 du plan","value":"« Suppression de l'Agence de l'environnement et de la maîtrise de l'énergie (Ademe), hors dispositifs de soutien aux renouvelables déjà comptabilisés à la ligne 6. » 3,4 Md€","source":"Plan budget2027.fr","url":B27}],
    "note":"Fonds chaleur (800 M€ en 2026, réduit de 300 M€ au projet de loi de finances pour 2027) : exclu par la ligne 9 du plan ; la fiche « Fin du soutien aux renouvelables » ne compte que le soutien à l'électricité (charges de service public de l'énergie) : il n'est compté dans aucune des deux fiches, sans double compte. Les aides déjà accordées restent à payer (2,9 Md€ d'engagements fin 2023) : aucune économie sur elles. Les « autres politiques » de l'agence (131 M€) sont comptées en entier : la part qui relèverait d'obligations de l'État n'est pas isolée. Le chiffre du camp (3,4 Md€) n'est pas compté au-delà du budget officiel : la subvention de l'État à l'agence est de 2,09 Md€ en autorisations d'engagement en 2026, dont 856 M€ pour payer des engagements passés, et de 1,06 Md€ en crédits de paiement."}})
t=C['zemmour']['claude_total']
a0="audiovisuel 4, Ademe 3,4, fraude"; assert t['missing'].count(a0)==1; t['missing']=t['missing'].replace(a0,"audiovisuel 4, fraude")
a0="associations 1 à 2, ARS 1 et autres agences nommées 1 : agences nommées, hors valeur commune des agences, qui vise la suppression ou la fusion de la plupart d'entre elles ; économies sans chiffrage indépendant, comme les ARS de Lisnard, sans économie propre)"
assert t['missing'].count(a0)==1
t['missing']=t['missing'].replace(a0,"associations 1 à 2), ARS 1 et autres agences nommées 1 du même plan (Arcom, Conseil national du bruit, Haut Conseil à l'égalité, Observatoire de la laïcité, Haut Comité pour le logement…) : agences nommées, hors valeur commune des agences, qui vise la suppression ou la fusion de la plupart d'entre elles ; missions reprises, valeur propre 0, comme les ARS, DREAL et DDTM de Lisnard et l'Office français de la biodiversité de Retailleau (ARS : missions de santé que le plan ne supprime pas ; Arcom : missions imposées par le droit de l'UE ; autres instances : budgets non isolés, liste ouverte)")
a0="ARS, DREAL et DDTM, nommées par le candidat, y sont comprises : missions reprises, sans économie propre publiée ni chiffrage indépendant, comme les ARS du plan de Zemmour, non comptées"
REP('lisnard','fonction','formula',a0,"ARS, DREAL et DDTM, nommées par le candidat, y sont comprises : missions reprises, valeur propre 0 (règle des agences nommées), comme les ARS du plan de Zemmour")
a0="La mesure entre dans la valeur commune des agences (suppression de la quasi-totalité des agences)."
REP('retailleau','etat','formula',a0,"La mesure entre dans la valeur commune des agences (suppression de la quasi-totalité des agences) ; l'Office français de la biodiversité, nommé par le candidat, est supprimé « à effectifs transférés » : missions reprises, valeur propre 0 (règle des agences nommées).")
M('retailleau','etat')['claude']['inputs'].append({"label":"Agence nommée","value":"Supprimer l'Office français de la biodiversité : « Le retour à l'organisation antérieure se fait à effectifs transférés, sans création de structure. »",
    "source":"Site de Bruno Retailleau, « Supprimer l'OFB »","url":"https://www.avecretailleau.fr/projet/mesure/supprimer-l-ofb-et-accelerer-les-autorisations-sanitaires"})
# (4) S178 : mêmes effectifs pour toutes les allocations par enfant
IN_MIN26={"label":"Mineurs au 1er janvier 2026","value":"13 855 milliers (0 à 17 ans, France, données provisoires ; somme de la pyramide des âges)","source":"Insee Première n° 2087, Bilan démographique 2025, figure 6a","url":"https://www.insee.fr/fr/statistiques/fichier/8719824/ip2087.xlsx"}
IN_FAM23={"label":"Familles selon le nombre d'enfants mineurs (2023)","value":"1 enfant : 3 578,3 ; 2 enfants : 3 039,0 ; 3 enfants : 956,2 ; 4 enfants ou plus : 308,4 (milliers ; France hors Mayotte, recensement)","source":"Insee, « Familles selon le nombre d'enfants mineurs » (25/06/2026)","url":"https://www.insee.fr/fr/statistiques/2381506"}
k=M('retailleau','revenu_familial')['claude']; assert k.get('nc') and k['note'].startswith("Indicatif : de 0 à +1,5 Md€")
NOTE('retailleau','revenu_familial',"Indicatif : de −2,8 à +1,5 Md€. Le coût annoncé (40,3 Md€) correspond à 240 € × 12 mois pour chaque mineur (13,9 millions au 1er janvier 2026, Insee : 39,9 Md€), sans le doublement au 3e enfant. Ce doublement coûte 3,6 Md€ (1,26 million de familles avec au moins 3 enfants mineurs, Insee, recensement de 2023), au moins 4,5 Md€ s'il vaut pour chaque enfant à partir du 3e. Avec les 41,6 à 41,8 Md€ d'économies annoncées par le camp (41 Md€ d'aides supprimées, 0,6 à 0,8 de gestion), le solde serait de −1,9 à −1,7 Md€ (de −2,8 à −2,6 dans le second cas), contre +1,3 à +1,5 selon le camp ; non vérifiable sans la liste des 12 aides remplacées. Même situation juridique que les aides réservées après cinq ans de la fiche immigration du candidat et que celles de Lisnard : « Exige une révision ».")
k['inputs']+=[IN_MIN26,IN_FAM23]
k=M('philippe','famille')['claude']; assert (k['central'],k['low'],k['high'])==(0,0,0) and k['note'].startswith("Indicatif : de 0 (coût constant annoncé par le camp) à environ −17,5 Md€")
AF=SQ['alloc_familiales']; assert (AF['2'],AF['3'],AF['par_enfant_sup'])==(152.25,347.32,195.07)
af=(3.039*AF['2']+0.9562*AF['3']+0.3084*(AF['3']+AF['par_enfant_sup']))*12/1e3; brut=13.855*350*12/1e3; assert round(af,1)==11.5 and round(brut,1)==58.2 and round((brut-af)/2,1)==23.3
NOTE('philippe','famille',"Indicatif : de 0 (coût constant annoncé par le camp) à environ −23,3 Md€ : 350 € × 12 mois pour chaque mineur (13,9 millions au 1er janvier 2026, Insee) = 58,2 Md€, moins les allocations familiales actuelles (montants de 2026 appliqués aux familles de 2 enfants mineurs ou plus du recensement de 2023, celles de 4 enfants ou plus comptées pour 4 : ≈ 11,5 Md€), divisé par 2 pour la dégressivité (hypothèse) ; autres aides fusionnées non comptées. Mêmes effectifs que le revenu familial de Retailleau.")
n0=len(k['inputs']); k['inputs']=[i for i in k['inputs'] if i['label'] not in ("Familles par nombre d'enfants","Allocations actuelles")]; assert len(k['inputs'])==n0-2
k['inputs']=[IN_MIN26,IN_FAM23,{"label":"Allocations familiales 2026","value":"2 enfants : 152,25 €/mois ; 3 enfants : 347,32 € ; par enfant en plus : 195,07 € (avant modulation selon les revenus)","source":"Service-public.gouv.fr","url":AF['url']}]+k['inputs']
# (5) S151 : le bois, visé par la ligne du contre-budget 2027
m=M('le-pen','tva'); assert m['proposal']=="TVA de 20 % à 5,5 % sur électricité, gaz, fioul et carburants."
m['proposal']="TVA à 5,5 % sur l'électricité, le gaz, le fioul et les carburants (au lieu de 20 %), ainsi que sur le bois."
m['claude']['note']+=" La ligne du contre-budget 2027 vise aussi le bois (« gaz, électricité, carburants, bois, fioul »), que les chiffrages de Bercy et de l'Institut Montaigne ne comptent pas : les ménages y consacrent 66 € par an en moyenne, contre 1 337 € pour l'électricité (SDES, 2024)."
m['claude']['inputs']+=[{"label":"Ligne du contre-budget 2027","value":"« Baisse de la TVA sur les énergies (gaz, électricité, carburants, bois, fioul) 12,200 »","source":"Groupe RN, contre-budget 2027 (annexe)","url":"https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf"},
    {"label":"Dépenses d'énergie des ménages (2024)","value":"2 071 € par ménage pour le logement, dont 1 337 € d'électricité, 442 € de gaz naturel, 170 € de produits pétroliers et 66 € de bois ; 52,8 Md€ de carburants","source":"SDES, Chiffres clés de l'énergie, édition 2026","url":"https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/chiffres-cles-energie/4-depenses-en-energie"}]
# (6) S155 et (7) : part imposable des gains de salaire dus à une baisse de prélèvement (le simulateur recalcule l'impôt pour tous les gains)
sa=C['attal']['sim']; assert sa['salaire_net'] is None and sa['salaire_note']=="Baisse des charges salariales annoncée, sans montant."
sa['salaire_net']={"points":[[2238,250]],"public":"salariés",
 "note":"Baisse des cotisations salariales (« droit au brut ») dès 2027 : 250 €/mois nets de plus au salaire médian (2 238 € net, Insee ; 2 200 € selon le candidat) ; en dessous, au prorata du salaire (notre calcul)",
 "au_dela":"Baisse des cotisations salariales au-delà du salaire médian (2 238 € net) : montant non publié, pas de gain calculé"}
sa['salaire_note']=None
for cid,imp in (('glucksmann',round(6.8/9.2,3)),('retailleau',1),('lisnard',1),('attal',1)):
    sn=C[cid]['sim']['salaire_net']; assert sn and 'imposable' not in sn, cid; sn['imposable']=imp
assert [c0['id'] for c0 in D['candidates'] if (c0['sim'].get('salaire_net') or {}).get('imposable') is None and c0['sim'].get('salaire_net')]==[]
t=C['attal']['claude_total']; a0="baisse des charges salariales, "; assert t['missing'].count(a0)==1
t['missing']=t['missing'].replace(a0,"baisse des cotisations salariales (« droit au brut » : 250 € nets de plus par mois au salaire médian dès 2027, financés par des économies sur l'assurance chômage et les indemnités journalières ; barème, coût et économies non publiés), ")
# (8) et (9) : veille
t=C['retailleau']['claude_total']; a0="intérêts d'emprunt déductibles, "; assert t['missing'].count(a0)==1 and 'taux zéro' not in t['missing']
t['missing']=t['missing'].replace(a0,a0+"prêt à taux zéro pour tous les primo-accédants (neuf et ancien, sans zonage), ")
t=C['le-pen']['claude_total']; a0="exonération des hausses de salaire jusqu'à 10 %, "; assert t['missing'].count(a0)==1
t['missing']=t['missing'].replace(a0,"exonération des hausses de salaire jusqu'à 10 % (salaires jusqu'à 3 fois le SMIC, porte-parole de campagne, 2/11/2026), ")
D['asof']='3 novembre 2026'

# --- review 41 : revue du 8/11 (08/11/2026) ; registre S001, S037, S207 (résolus), S002, S005, S012, S059, S106, S138, S159, S200, S202, S211 et suivants
# Décisions du porteur du 8/11, même règle pour les 8 ; chaque source ouverte le 8/11 (veille vérifiée ou ouverture directe).
# (1) Mélenchon : programme « L'Avenir en commun » publié le 6/11/2026 (texte en ligne sur melenchon2027.fr, domaine officiel du candidat).
#  (a) aide au développement à 0,7 % du RNB reconfirmée : la fiche entre dans le total (valeur inchangée) ; Glucksmann (même objectif, document de
#      2025 non repris) reste hors total.
#  (b) Règle commune nouvelle, « recrutements publics » : 61,6 k€ par poste (coût complet, même valeur que les suppressions), sans la moitié rendue
#      aux agents (qui ne vaut que pour les suppressions), 70 % du plan en 2030 si le plan est étalé sur le mandat ou sans date ; emplois du
#      médico-social : part publique de leur financement (DREES, comptes de la santé, édition 2026 : soins de longue durée 2025, 55,363 Md€ financés
#      par les administrations publiques sur 69,919, soit 79,2 %). Plan santé du 30/10 (modifié le 4/11) : 100 000 postes à l'hôpital, 300 000 dans
#      le médico-social et les EHPAD, 2 500 psychologues : −14,7 (bornes : plan entier en 2030, −20,9 ; enveloppe de 3 Md€ du camp, −3,0).
#      Même règle chez les 8 : 10 000 enseignants de LFI (0,4 Md€ en 2030) ; annulation des 1 588 suppressions de postes d'enseignants (Glucksmann,
#      Attal : 0,1) ; 1 000 médecins salariés de Zemmour (programme de 2022 : 0,06) ; tous sous 1 Md€ : listés « non comptés » avec le montant.
#  (c) « 100 % Sécu » : même règle que les soins dentaires de Le Pen (part des complémentaires reprise par l'Assurance maladie = dépense publique,
#      financement non précisé) : complémentaires dans la consommation de soins et de biens médicaux 2025, 33,464 Md€ (DREES, édition 2026), plus la
#      fin des franchises et participations forfaitaires (2,3 Md€ en 2025 pour le régime général, Cour des comptes, mai 2026) : −35,8.
#  (d) service citoyen de 9 mois au SMIC du programme : même calcul que Glucksmann et Attal : −12,8 ; AAH au SMIC du programme : calcul ascendant
#      sur la dépense d'AAH du PLF 2026 (14 681 M€ au montant maximal de 1 033,32 €) : −9,5 ; plans d'investissement publiés (BTP-logement 12,0 et
#      automobile 1,4 Md€ par an de l'État, ligne à ligne) : planification −13,2 (hébergement d'urgence retiré, compté dans la fiche du même nom) ;
#      plan d'un milliard contre le racisme : −1,0 (une enveloppe vaut son montant).
#  (e) Non comptés (coût non publié ou pas de source officielle ouverte) : suppression de la décote, arrêts maladie à 100 % et fin des jours de
#      carence, 35 h et 6e semaine de congés (fonction publique), cannabis légalisé, crédit d'impôt par enfant et fin du quotient conjugal, garantie
#      d'autonomie pour tous, 10 000 places d'EHPAD publics par an (coût public par place sans source officielle ouverte), exonération des
#      héritages sous 150 000 €.
# (2) Simulateur : Retailleau, gain publié en un point (≈ 500 € nets par an au salaire médian, site du candidat) : même forme que Glucksmann et
#     Attal (points) ; au-delà du point, au prorata, car le mécanisme publié (cotisations salariales en moins « dès le premier euro ») vaut pour
#     tous les salaires (au_dela_prorata) ; Lisnard : aucun gain nouveau (baisse des cotisations non chiffrée), note.
# (3) Veille des autres candidats : notes et sources (Le Pen, TVA sur l'électricité en 1re lecture ; Attal, chiffre du camp de l'assurance chômage ;
#     Retailleau, 36e heure ; Lisnard, capitalisation ; Zemmour, « un an » de chômage, S207).
LV='https://melenchon2027.fr/programme/livre/'
LV_SECU1=LV+'mettre-en-securite-sociale/chapitre1'; LV_SECU2=LV+'mettre-en-securite-sociale/chapitre2'; LV_SECU3=LV+'mettre-en-securite-sociale/chapitre3'; LV_SECU4=LV+'mettre-en-securite-sociale/chapitre4'
LV_ECO2=LV+'une-economie-au-service-des-besoins/chapitre2'; LV_ECO3=LV+'une-economie-au-service-des-besoins/chapitre3'
LV_FUT2=LV+'le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre2'; LV_FUT3=LV+'le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre3'
LV_6R1=LV+'fonder-la-6e-republique/chapitre1'; LV_6R3=LV+'fonder-la-6e-republique/chapitre3'; LV_MONDE3=LV+'un-monde-ordonne/chapitre3'
LV_BIF2=LV+'pour-une-bifurcation-ecologique-et-sociale/chapitre2'
PSANTE='https://melenchon2027.fr/programme/plans-thematiques/sante/'
PBTP='https://melenchon2027.fr/programme/plans-investissement/btp-logement/'; PAUTO='https://melenchon2027.fr/programme/plans-investissement/automobile/'
SRC_LV="La France insoumise, « L'Avenir en commun », programme publié le 6/11/2026"
def LVIN(label,cit,url): return {"label":label,"value":"« "+cit+" »","source":SRC_LV,"url":url}
def LVEST(cit,url,lo=None,hi=None): return {"source":SRC_LV,"year":2026,"value":"« "+cit+" »","low_md":lo,"high_md":hi,"url":url}
# (1a) aide au développement
m=M('melenchon','aide_developpement'); k=m['claude']; assert m.get('a_confirmer') and k['formula'].startswith("Indicatif, hors total : ") and (k['central'],k['low'],k['high'])==(-4.5,-6.3,-4.5)
m.pop('a_confirmer'); k['formula']=k['formula'][len("Indicatif, hors total : "):]
CIT_APD="Consacrer 0,7 % du revenu national brut à une aide publique au développement débarrassée du carcan néolibéral"
m['estimates'].append(LVEST(CIT_APD,LV_MONDE3)); k['inputs'].append(LVIN("Objectif reconfirmé (programme du 6/11/2026)",CIT_APD,LV_MONDE3))
a0="Non reconfirmé en 2026 : hors total, comme Glucksmann (même objectif, Acte I 2025). À revoir avec le programme du 6/11. "; assert k['note'].startswith(a0)
k['note']="Reconfirmé dans le programme publié le 6/11/2026 : compté. Glucksmann (même objectif, Acte I 2025, non repris en 2026) reste hors total. "+k['note'][len(a0):]
assert not M('glucksmann','aide_developpement').get('claude',{}).get('nc') and M('glucksmann','aide_developpement').get('a_confirmer')
# retraites : valeur inchangée ; source du programme ; décote
m=M('melenchon','retraites'); k=m['claude']
CIT_RET="Abroger la réforme Macron passant l’âge de départ à la retraite à 64 ans, puis abaisser l’âge de départ jusqu’à restaurer le droit à la retraite à 60 ans à taux plein pour 40 annuités de cotisations"
k['inputs'].append(LVIN("Programme du 6/11/2026",CIT_RET,LV_SECU1))
k['note']+=" Le programme du 6/11/2026 (« jusqu'à restaurer le droit à la retraite à 60 ans à taux plein pour 40 annuités ») ne donne pas de calendrier : la note du 14/10 (60 ans « dans la suite du mandat ») reste la précision qui fonde la moitié du surcoût en 2030. Suppression de la décote, ajoutée au programme : coût non publié, non comptée."
# (1b) hôpitaux et médico-social : règle commune des recrutements publics
REC="Règle commune des recrutements publics : 61,6 k€ par poste en coût complet (362,1 Md€ / 5,88 M d'agents, même valeur que les suppressions), sans la moitié rendue aux agents, qui ne vaut que pour les suppressions ; 70 % du plan en 2030 quand il est étalé sur le mandat ou sans date"
CNS='https://data.drees.solidarites-sante.gouv.fr/explore/dataset/cns_financement/'
APU,SLD=55.363,69.919; PUB=APU/SLD; assert round(PUB,3)==0.792
hop,ms,psy=100000*61.6e3/1e9,300000*61.6e3*PUB/1e9,2500*61.6e3/1e9
c0=round(-(hop+ms+psy)*0.7,1); l0=round(-(hop+ms+psy),1); assert (c0,l0)==(-14.7,-20.9),(c0,l0)
m=M('melenchon','hopitaux'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-3.0,-3.0,-3.0)
CIT_HOP="Engager un plan de recrutement pluriannuel pour avoir 100 000 soignant·es et médecins supplémentaires à l’hôpital, 300 000 dans le secteur médico-social et les EHPAD"
CIT_PSY="créer 2 500 postes de psychologues dans les centres médico-psychologiques"
m.update(title="Plan santé : 400 000 recrutements",proposal="Plan de recrutement pluriannuel : 100 000 soignants et médecins de plus à l'hôpital, 300 000 dans le médico-social et les EHPAD ; 2 500 psychologues dans les centres médico-psychologiques, au moins 360 lits de pédopsychiatrie ; ratios minimaux de soignants par patient ; hausse de 3 Md€ du budget des hôpitaux en 2027.",
         claimed="3 Md€ en 2027 (note LFI du 14/10/2026) ; plan de 400 000 postes sans coût publié",verdict='sous_conditions',
         obstacle="Par la loi de financement de la Sécurité sociale ; soignants et médecins à former en nombre (capacités de formation) ; financement non précisé dans la mesure.")
m['estimates'].append({"source":"La France insoumise, plan santé (30/10/2026, modifié le 4/11)","year":2026,"value":"« "+CIT_HOP+" »","low_md":None,"high_md":None,"url":PSANTE})
SET('melenchon','hopitaux',c0,l0,-3.0,REC+" ; hôpital : 100 000 × 61,6 k€ = 6,16 Md€ ; médico-social et EHPAD : 300 000 × 61,6 k€ × 79,2 % (part des administrations publiques dans le financement des soins de longue durée, DREES 2025 : 55,4 sur 69,9 Md€) = 14,63 ; 2 500 psychologues : 0,15 ; plan pluriannuel sans date → 70 % en 2030 : (6,16 + 14,63 + 0,15) × 0,7 ≈ −14,7 Md€ ; borne basse : plan entier en 2030 (−20,9, même règle que les plans de postes) ; borne haute : enveloppe de 3 Md€ de la note du 14/10 (première marche du plan, non ajoutée)",
    method='ascendant',note="Les 10 000 soignants et les 3 Md€ de la note du 14/10 sont la première marche du plan : ils ne s'ajoutent pas. Les 360 lits de pédopsychiatrie sont tenus par des soignants compris dans les 100 000 postes de l'hôpital : pas de coût à part. Coût complet d'un poste public appliqué au médico-social (même valeur pour tous) ; la part publique retenue est celle des soins de longue durée (soins et dépendance, hors hébergement payé par les résidents). Enveloppe d'urgence et ratios minimaux : sans montant publié.")
k['inputs']=[IN_POST,{"label":"Financement des soins de longue durée (2025)","value":"Tous financeurs 69,919 Md€ ; administrations publiques 55,363 (Sécurité sociale 37,718, autres administrations centrales et locales 17,646) ; ménages 14,271 ; organismes complémentaires 0,285",
    "source":"DREES, Les comptes de la santé, répartition par financeur (édition 2026, 1/10/2026)","url":CNS},
    {"label":"Plan santé du candidat","value":"« "+CIT_HOP+" » ; « "+CIT_PSY+" »","source":"La France insoumise, plan santé (30/10/2026, modifié le 4/11)","url":PSANTE}]+k['inputs']
# (1c) 100 % Sécu
CIT_100="Instaurer le « 100 % Sécu » en remboursant à 100 % les soins de santé prescrits et en intégrant les assurances maladie complémentaires dans la Sécurité sociale"
CIT_FR="Supprimer les franchises médicales et les participations forfaitaires sur les soins"
CC_RALFSS='https://www.ccomptes.fr/sites/default/files/2026-05/20260527-synthese-RALFSS-2026.pdf'
OC,FR=33.464,2.3; assert round(-(OC+FR),1)==-35.8 and round(-(OC+FR*1.4),1)==-36.7
ADD('melenchon',{"id":"secu100","theme":"social","title":"« 100 % Sécu »","proposal":"Rembourser à 100 % les soins prescrits en intégrant les complémentaires santé dans la Sécurité sociale ; fin des dépassements d'honoraires en secteur conventionné ; supprimer les franchises médicales et les participations forfaitaires.",
  "claimed":"Non chiffré (financement annoncé par les cotisations, transfert des primes des complémentaires)","claimed_md":None,
  "estimates":[LVEST(CIT_100,LV_SECU1),{"source":"La France insoumise, plan santé (30/10/2026, modifié le 4/11)","year":2026,"value":"« "+CIT_FR+" »","low_md":None,"high_md":None,"url":PSANTE}],
  "consensus":"isolé","verdict":"sous_conditions","obstacle":"Par la loi de financement de la Sécurité sociale ; reprise des contrats en cours des complémentaires santé ; financement non précisé dans la mesure (taux de cotisation non publié).",
  "claude":{"id":"secu100","central":round(-(OC+FR),1),"low":round(-(OC+FR*1.4),1),"high":round(-(OC+FR),1),"method":"ascendant",
    "formula":"Même règle que les soins dentaires de Le Pen : la part reprise aux complémentaires santé par l'Assurance maladie est une dépense publique. Complémentaires dans la consommation de soins et de biens médicaux en 2025 : 33,464 Md€ (DREES, édition 2026 ; euros de 2025, non projetés, comme les autres fiches) + fin des franchises et participations forfaitaires : 2,3 Md€ (régime général, 2025, Cour des comptes) ≈ −35,8 Md€ ; borne basse : rendement des franchises accru au plus de 40 % par le relèvement de leurs plafonds de 50 à 70 € au 1/10/2026 (2,3 × 1,4 = 3,2) → −36,7 ; borne haute : même valeur (la DREES ne sépare pas les soins non prescrits)",
    "inputs":[{"label":"Consommation de soins et de biens médicaux (2025)","value":"256,452 Md€, dont Sécurité sociale 201,638, organismes complémentaires 33,464, ménages 19,691","source":"DREES, Les comptes de la santé, répartition par financeur (édition 2026, 1/10/2026)","url":CNS},
      {"label":"Franchises et participations forfaitaires","value":"« Le rendement est ainsi passé de 1,5 Md€ en 2023 à 2,3 Md€ en 2025 pour le régime général. » (p. 19)","source":"Cour des comptes, La sécurité sociale 2026, synthèse (27/05/2026)","url":CC_RALFSS},
      {"label":"Plafonds annuels relevés","value":"franchises et participations forfaitaires : de 50 à 70 € chacun au 1/10/2026 (décret n° 2026-858 du 11/09/2026)","source":"Service-public.gouv.fr (16/09/2026)","url":"https://www.service-public.gouv.fr/particuliers/actualites/A17166"},
      LVIN("Programme du 6/11/2026",CIT_100,LV_SECU1)],
    "note":"Le camp annonce un financement par les cotisations (transfert des primes des complémentaires) et une économie de frais de gestion : taux non publié, non compté (même règle que les autres financements sans paramètre). Fin des dépassements d'honoraires en secteur conventionné : comprise dans la part des complémentaires et des ménages, non chiffrée à part. La part des ménages (19,7 Md€ en 2025) n'est pas comptée : la DREES ne sépare pas les soins prescrits des autres. Arrêts maladie payés à 100 % et fin des jours de carence : coût non publié, non comptés."}})
# (1d) service citoyen, AAH, planification, plan contre le racisme
CIT_SC="Nous proposons à la place un service citoyen obligatoire avant l’âge de 25 ans, rémunéré au SMIC revalorisé pendant neuf mois"
gs=M('glucksmann','service_civique')['claude']; assert (gs['central'],gs['low'],gs['high'])==(-4.8,-9.8,-4)
sc,sh=round(-790000*9*(1700+100)/1e9,1),round(-790000*9*(SQ['smic_net']+100)/1e9,1); assert (sc,sh)==(-12.8,-11.2),(sc,sh)
ADD('melenchon',{"id":"service_citoyen","theme":"social","title":"Service citoyen de 9 mois au SMIC","proposal":"Service citoyen obligatoire de neuf mois avant 25 ans, rémunéré au SMIC revalorisé (1 700 € net) ; service militaire volontaire abrogé.",
  "claimed":"Non chiffré","claimed_md":None,"estimates":[LVEST(CIT_SC,LV_FUT2)],"consensus":"isolé","verdict":"sous_conditions","obstacle":"Capacités d'accueil pour environ 800 000 jeunes par an.",
  "claude":{"id":"service_citoyen","central":sc,"low":round(sc-5,1),"high":sh,"method":"ascendant",
    "formula":"Même calcul que le service de Glucksmann et l'engagement civique d'Attal : 790 000 jeunes × 9 mois × (1 700 € de rémunération nette, SMIC du programme, + 100 € de tutorat) ≈ −12,8 Md€ ; cotisations versées par l'État à la Sécurité sociale neutres pour le solde public ; borne haute : SMIC net actuel (1 477,93 €) → −11,2 ; borne basse : + 5 Md€ d'accueil collectif (haut de la fourchette du SNU généralisé, Cour des comptes), comme pour Glucksmann → −17,8",
    "inputs":[LVIN("Programme du 6/11/2026",CIT_SC,LV_FUT2)]+[i for i in gs['inputs'] if 'Taille' in i['label'] or 'SNU' in i['label'] or 'tutorat' in i['label']],
    "note":"Logistique d'accueil de 800 000 jeunes en sus. Abrogation du service militaire volontaire : économie non chiffrée (petit montant)."}})
PAP26_SOL="https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1088038/file/PAP2026_BG_Solidarite_insertion_egalite_chances_SE.pdf"
CIT_AAH="Assurer l’autonomie financière des personnes en situation de handicap en revalorisant l’allocation aux adultes handicapés (AAH) à hauteur du SMIC"
AAH,AMAX=14.681,1033.32; ac,ah=round(-AAH*(1700/AMAX-1),1),round(-AAH*(SQ['smic_net']/AMAX-1),1); assert (ac,ah)==(-9.5,-6.3),(ac,ah)
ADD('melenchon',{"id":"aah","theme":"social","title":"AAH au niveau du SMIC","proposal":"Porter l'allocation aux adultes handicapés (AAH) au niveau du SMIC revalorisé (1 700 € net).",
  "claimed":"Non chiffré","claimed_md":None,"estimates":[LVEST(CIT_AAH,LV_SECU2)],"consensus":"isolé","verdict":"faisable","obstacle":"Par décret et la loi de finances ; financement non précisé dans la mesure.",
  "claude":{"id":"aah","central":ac,"low":ac,"high":ah,"method":"ascendant",
    "formula":"Dépense d'AAH (projet de loi de finances pour 2026) : 14 681 M€ au montant maximal de 1 033,32 € ; porté à 1 700 € (SMIC net du programme), +64,5 % : 14,681 × 0,645 ≈ −9,5 Md€ ; borne haute au SMIC net actuel (1 477,93 €, +43,0 %) : −6,3",
    "inputs":[{"label":"Dépense d'AAH et montant maximal","value":"« Allocation aux adultes handicapés (AAH) (14 681 M€) » ; « Le montant mensuel maximum de l’AAH en vigueur depuis le 1er avril 2025 s’élève à 1033,32 €. » (non revalorisé en 2026)","source":"Projet annuel de performances 2026, Solidarité, insertion et égalité des chances, programme 157","url":PAP26_SOL},
      LVIN("Programme du 6/11/2026",CIT_AAH,LV_SECU2)],
    "note":"Hausse proportionnelle de la dépense : sous-estimation probable (l'allocation différentielle augmente du même montant pour les allocataires à taux réduit, et de nouveaux allocataires entrent sous le plafond relevé) ; nombre d'allocataires et ressources non pris en compte faute de source officielle ouverte. Même lecture que la pension minimale au niveau du SMIC, non chiffrée : la répartition des pensions concernées n'est pas publiée."}})
m=M('melenchon','planification'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-10.0,-10.0,-10.0)
BTP=[("Nouveaux logements publics",3.1),("Rénovation des logements sociaux",0.25),("Isolation des logements",5.3),("Plan confort d'été",0.5),("Rénovation des bâtiments publics, associatifs et tertiaires privés",1.0),("Sortie des chaudières fioul et diminution des chaudières à gaz",1.0),("Formation de professionnels",0.06),("Réduction des déchets et réemploi",0.2),("Rénovation et entretien du patrimoine",0.6)]
AUTO=[("Nouvelles lignes de production",100),("Service public de la location abordable",300),("Aides à l'achat de véhicules électriques et locaux",200),("Fonds pour la sous-traitance et les équipementiers",200),("Filière des batteries",500),("Réparation, recyclage, réemploi",50),("R&D et déploiement de minibus autonomes",20)]
sb,sa=sum(v for _,v in BTP),sum(v for _,v in AUTO)/1e3; urg=3.1*10000/200000; assert (round(sb,2),round(sa,2),round(urg,3))==(12.01,1.37,0.155)
pc,pl=round(-(sb+sa-urg),1),round(-(sb+sa),1); assert (pc,pl)==(-13.2,-13.4)
m.update(title="Planification écologique : plans d'investissement",proposal="Plans d'investissement de l'État publiés ligne à ligne : BTP et logement (12 Md€ par an : 200 000 logements publics, 700 000 isolations, chaudières, bâtiments publics) et automobile (1,4 Md€ par an) ; le reste par un pôle public bancaire.",
         claimed="12 Md€ par an (BTP et logement) + 1,4 Md€ par an (automobile) de l'État ; 10 Md€ en 2027 (note LFI du 14/10/2026)",claimed_md=-13.4)
m['estimates']+=[{"source":"La France insoumise, plan d'investissement BTP et logement (24/09/2026, modifié le 10/10)","year":2026,"value":"« Total par an d’investissements supplémentaires de l’état 12 milliards d’euros »","low_md":-12,"high_md":-12,"url":PBTP},
                 {"source":"La France insoumise, plan d'investissement automobile (10/10/2026, modifié le 16/10)","year":2026,"value":"« Au total, l’effort s’élèvera à 1,4 milliard d’euros de dépenses de l’État »","low_md":-1.4,"high_md":-1.4,"url":PAUTO}]
SET('melenchon','planification',pc,pl,-10.0,"Règle des budgets publiés ligne à ligne (une enveloppe vaut son montant), année pleine en 2030 : colonne « État » des plans d'investissement publiés, BTP et logement 12,01 Md€ par an + automobile 1,37 Md€ par an = 13,38 ; moins la part de l'hébergement d'urgence, comptée dans la fiche « Logements d'urgence » (10 000 logements d'hébergement d'urgence par an sur 200 000 logements publics : 3,1 × 5 % ≈ 0,16) ≈ −13,2 Md€ ; borne basse : sans ce retrait (−13,4) ; borne haute : enveloppe de 10 Md€ de la note du 14/10 pour 2027",
    method='ascendant',note="Investissements du pôle public bancaire et des autres acteurs (hors administrations publiques) non comptés. Le plan d'urgence climat de la note du 14/10 (bâtiments publics, équipements anti-incendie, SDIS, adaptation agricole) n'a pas de montant par ligne : les parties absentes des plans d'investissement ne sont pas ajoutées. Seuls deux plans d'investissement sont publiés au 8/11/2026 (page « Les plans d'investissement productif »).")
k['inputs']=[{"label":"Plan BTP et logement, colonne « État » (Md€ par an)","value":" ; ".join(f"{a} {str(v).replace('.',',')}" for a,v in BTP)+" ; total 12","source":"La France insoumise, plan d'investissement BTP et logement (24/09/2026, modifié le 10/10)","url":PBTP},
             {"label":"Plan automobile, colonne « État » (M€ par an)","value":" ; ".join(f"{a} {v}" for a,v in AUTO)+" ; total 1,4 Md€","source":"La France insoumise, plan d'investissement automobile (10/10/2026, modifié le 16/10)","url":PAUTO},
             {"label":"Hébergement d'urgence dans le plan BTP","value":"« Nous prévoirons des logements adaptés aux séniors (40 000 par an), aux jeunes étudiant·es et jeunes actifs (30 000 par an) et des logements destinés à l’hébergement d’urgence (10 000 par an). »","source":"La France insoumise, plan d'investissement BTP et logement","url":PBTP}]+k['inputs']
CIT_RAC="Mettre en œuvre un plan d’action pour analyser, prévenir et lutter contre l’islamophobie, l’antisémitisme et toutes les formes de racisme et y allouer le milliard de budget nécessaire"
ADD('melenchon',{"id":"plan_racisme","theme":"social","title":"Plan d'un milliard contre le racisme","proposal":"Plan d'action contre l'islamophobie, l'antisémitisme et toutes les formes de racisme, doté d'un milliard d'euros.",
  "claimed":"1 Md€","claimed_md":-1.0,"estimates":[LVEST(CIT_RAC,LV_SECU4,-1.0,-1.0)],"consensus":"isolé","verdict":"faisable","obstacle":"Par la loi de finances ; financement non précisé dans la mesure.",
  "claude":{"id":"plan_racisme","central":-1.0,"low":-1.0,"high":-1.0,"method":"enveloppe (camp)","formula":"Enveloppe annoncée : 1 Md€ (une enveloppe vaut son montant), supposée annuelle",
    "inputs":[LVIN("Programme du 6/11/2026",CIT_RAC,LV_SECU4)],"note":"Rythme annuel non précisé dans le programme : compté comme une dépense annuelle, comme les autres enveloppes."}})
# (1e) notes, sources et mesures non comptées
m=M('melenchon','fiscalite'); k=m['claude']
k['inputs'].append(LVIN("Programme du 6/11/2026","Introduire une garantie d’impôt de 2 % sur le patrimoine des centimillionaires, dite « taxe Zucman », et rétablir une exit tax renforcée pour lutter contre l’évasion fiscale […] Exonérer de droits de succession les héritages inférieurs à 150 000 euros",LV_ECO2))
k['note']+=". Programme du 6/11/2026 : exonération des héritages inférieurs à 150 000 € (coût non publié, non comptée) et « exit tax renforcée » (paramètres non publiés)"
m=M('melenchon','niches'); k=m['claude']
m['proposal']="Supprimer le crédit d'impôt recherche au profit de dotations récurrentes aux universités et instituts de recherche ; passer au crible les autres niches fiscales (pacte Dutreil et crédit d'impôt emploi à domicile cités en octobre 2026)."
k['inputs'].append(LVIN("Programme du 6/11/2026","Supprimer le crédit impôt recherche au profit de dotations récurrentes à hauteur des besoins des universités et instituts de recherche",LV_FUT2))
k['note']+=" Programme du 6/11/2026 : le crédit d'impôt recherche est supprimé « au profit de dotations récurrentes » (effet net non publié) ; le pacte Dutreil et le crédit d'impôt emploi à domicile n'y sont pas cités : reste non chiffrable."
m=M('melenchon','jeunes'); k=m['claude']
k['inputs'].append(LVIN("Programme du 6/11/2026","Financer l’autonomie des jeunes détachés du foyer fiscal parental grâce à la garantie d’autonomie qui les portera au-dessus du seuil de pauvreté (1 337 euros pour une personne seule)",LV_SECU2))
k['note']=(k.get('note') or '')+". Programme du 6/11/2026 : la garantie d'autonomie vise aussi « chaque personne » (revenu porté au seuil de pauvreté, 1 337 € pour une personne seule) ; population et mécanisme non publiés : non comptée au-delà des jeunes"
m=M('melenchon','point_indice'); k=m['claude']
k['inputs'].append(LVIN("Programme du 6/11/2026","Revaloriser la valeur du point d’indice des fonctionnaires de 10 %, inscrire son dégel dans la loi et compenser intégralement cette augmentation pour les collectivités territoriales",LV_ECO2))
a0=" ; à revoir avec le programme du 6/11."; assert k['note'].endswith(a0)
k['note']=k['note'][:-len(a0)]+". Programme du 6/11/2026 : +10 % reconfirmé ; le chapitre sur l'éducation ajoute « Rattraper le gel du point d’indice depuis 2010 », sans paramètre : non compté au-delà de 10 %."
for mid,cit,u in [('smic',"Porter immédiatement le SMIC mensuel à 1 700 euros net",LV_ECO2),('vss',"allouer les 3 milliards de budget demandés par les associations",LV_SECU3),
                  ('cantine',"Assurer la gratuité réelle de l’éducation publique, y compris de la cantine, du transport, des activités périscolaires, des manuels et des fournitures",LV_FUT2),
                  ('chomage',"Annuler les réformes Macron sur l’éligibilité et les méthodes de calcul du montant et de la durée de l’allocation",LV_SECU1),
                  ('dette',"Exiger de l’Union européenne (UE) que la BCE soulage les États membres en annulant ou en transformant en dettes perpétuelles à taux nul la part de dette des États qu’elle possède",LV_ECO3),
                  ('constituante',"Convoquer un référendum (article 11) pour engager le processus constituant et décider des modalités de composition de l’Assemblée constituante",LV_6R1),
                  ('culture',"Porter la dépense publique consacrée à l’art, à la culture et à la création à 1 % du produit intérieur brut (PIB) par an",LV_FUT3),
                  ('ttf',"Instaurer une taxe réelle sur les transactions financières",LV_ECO3),
                  ('fraude',"Faire de la lutte contre la fraude et l’évasion fiscales une priorité en renforçant massivement les moyens humains et financiers du contrôle fiscal",LV_ECO2)]:
    M('melenchon',mid)['claude'].setdefault('inputs',[]).append(LVIN("Programme du 6/11/2026 (reconfirmation)",cit,u))
k=M('melenchon','culture')['claude']; a0=" À revoir avec le programme du 6/11."; assert k['note'].endswith(a0); k['note']=k['note'][:-len(a0)]+" Programme du 6/11/2026 : 1 % du PIB reconfirmé, sans échéance."
t=C['melenchon']['claude_total']; a0="10 000 enseignants (0,5 Md€)"; assert t['missing'].count(a0)==1
t['missing']=t['missing'].replace(a0,"10 000 enseignants (règle des recrutements publics : 10 000 × 61,6 k€ = 0,62 Md€, 70 % en 2030 : 0,4 Md€, sous 1 Md€)")
t['missing']+=(", programme du 6/11/2026, coût non publié : suppression de la décote des pensions, arrêts maladie payés à 100 % et fin des jours de carence, 35 heures et sixième semaine de congés payés"
  " (effet sur la fonction publique), cannabis légalisé sous monopole d'État (recette sans taux publié), crédit d'impôt par enfant et fin du quotient conjugal (paramètres non publiés),"
  " garantie d'autonomie pour chaque personne (paramètre clé non publié : population et mécanisme), exonération de droits de succession des héritages inférieurs à 150 000 €,"
  " 10 000 places d'EHPAD publics par an pendant cinq ans (coût public de fonctionnement par place : pas de source officielle ouverte)")
C['melenchon']['sim']['fonctionnaires']="Hausse du point d'indice de 10 % ; plan de recrutement de 100 000 soignants et médecins à l'hôpital et de 300 000 dans le médico-social et les EHPAD (sans date) ; 10 000 enseignants."
# même règle des recrutements chez les autres candidats (montants sous 1 Md€ : listés)
for cid in ('glucksmann','attal'):
    t=C[cid]['claude_total']; assert t['missing'].count(S118L)==1
    t['missing']=t['missing'].replace(S118L,"annulation des 1 588 suppressions nettes de postes d'enseignants du projet de budget 2027 (règle des recrutements publics : 1 588 × 61,6 k€ ≈ 0,1 Md€, sous 1 Md€)")
t=C['zemmour']['claude_total']; assert 'médecins salariés' not in t['missing']
t['missing']+=", 1 000 médecins salariés par l'État dans les déserts médicaux (programme de 2022, non reconfirmé ; règle des recrutements publics : 1 000 × 61,6 k€ ≈ 0,06 Md€)"
# (2) simulateur : Retailleau, un point publié, au prorata au-delà (mécanisme valable pour tous les salaires)
sr=C['retailleau']['sim']; assert sr['salaire_net']['gain_mensuel']==46.4 and sr['salaire_net']['prorata']
RET500='https://www.avecretailleau.fr/projet/mesure/rendre-30-milliards-d-euros-aux-salaries-et-aux-entreprises'
sr['salaire_net']={"points":[[2238,round(500/12,1)]],"au_dela_prorata":True,"public":"salariés","imposable":1,
 "note":"Cotisations salariales en moins « dès le premier euro » (15 Md€) : « environ 500 euros nets par an au salaire médian » (site du candidat), soit 41,7 €/mois au salaire médian (2 238 € net, Insee ; 2 115 € selon le site) ; au prorata du salaire en dessous comme au-dessus, le mécanisme valant pour tous les salaires (notre calcul)"}
k=M('retailleau','menages')['claude']
k['inputs'].append({"label":"Gain annoncé","value":"« La moitié revient directement aux salariés, soit environ 500 euros nets par an au salaire médian »","source":"Site de Bruno Retailleau, « Rendre 30 milliards d'euros aux salariés et aux entreprises » (mise à jour du 24/09/2026)","url":RET500})
# Lisnard : promesse du 3/11, sans gain calculé (baisse des cotisations non chiffrée)
CAP0411='https://www.capital.fr/votre-carriere/vous-gagnez-2-200-euros-net-david-lisnard-vous-promet-jusqua-400-euros-de-plus-par-mois-1531546'
NE0411='https://www.unenouvelleenergie.fr/toc-toc-on-arrive-david-lisnard-annonce-plus-de-100-000-adherents-a-nouvelle-energie-sur-bfmtv/'
sl=C['lisnard']['sim']; a0="Baisse des cotisations : 250 à 400 € net par mois promis selon les interventions ; au-delà de la baisse de CSG, aucun paramètre publié : non calculé ici."; assert sl['tous'].count(a0)==1
sl['tous']=[x.replace(a0,"Baisse des cotisations : « entre 200 et 400 euros par mois » nets de plus pour un salaire médian de 2 200 € net (BFMTV, 3/11/2026), 250 à 400 € selon d'autres interventions ; au-delà de la baisse de CSG, aucun paramètre publié : non calculé ici.") for x in sl['tous']]
k=M('lisnard','cotisations')['claude']
k['inputs'].append({"label":"Gain promis (3/11/2026)","value":"« de gagner net par mois en plus entre 200 et 400 euros par mois » pour un salaire médian de 2 200 € net ; « On va rendre immédiatement 60 % des économies aux Français. »","source":"Capital (4/11/2026), d'après BFMTV ; Nouvelle Énergie (4/11/2026)","url":CAP0411})
k['note']=(k.get('note') or '')+" Le 3/11/2026 (BFMTV), le candidat annonce « entre 200 et 400 euros par mois » nets de plus pour un salaire médian de 2 200 € net, « selon les modalités envisagées » : mécanisme non précisé, aucun gain calculé au simulateur (même règle que toute baisse non chiffrée)."
# (3) veille des autres candidats
AN0211='https://www.assemblee-nationale.fr/dyn/17/comptes-rendus/seance/session-ordinaire-de-2026-2027/premiere-seance-du-lundi-02-novembre-2026'
k=M('le-pen','tva')['claude']
k['note']+=" Projet de loi de finances pour 2027, 1re lecture (Assemblée, 2/11/2026) : TVA à 5,5 % sur l'abonnement et la consommation d'électricité adoptée (amendements n° 3692 et 3959, 43 voix contre 13) ; l'amendement n° 635 de la candidate (toutes les énergies) rejeté (28 contre 40). Rien n'est voté définitivement : situation de départ inchangée jusqu'au vote de la loi (registre)."
k['inputs'].append({"label":"Projet de loi de finances pour 2027, 1re lecture","value":"« Les amendements identiques n os 3692 et 3959 sont adoptés. » (TVA à 5,5 % sur l'électricité) ; « L'amendement n o 635 n'est pas adopté. » (toutes les énergies)","source":"Assemblée nationale, compte rendu de la 1re séance du 2/11/2026","url":AN0211})
m=M('attal','travail'); k=m['claude']; assert m['claimed']=="+100 000 emplois" and m['claimed_md'] is None
ATT5='https://attalpresident.fr/programme/mesures/reforme-assurance-chomage-cinq-milliards'
m['claimed']="5 Md€ d'économies et au moins 100 000 emplois (page de mesure du 3/07/2026)"; m['claimed_md']=5
a0="Le chiffre du gouvernement de mai 2024 (3,6), repris par le candidat dans la PPL n° 1791, est le chiffre du camp : hors médiane."; assert k['formula'].count(a0)==1
k['formula']=k['formula'].replace(a0,"Chiffres du camp, hors médiane : le chiffre du gouvernement de mai 2024 (3,6), repris par le candidat dans la PPL n° 1791, et les 5 Md€ d'économies de sa page de mesure (3/07/2026).")
m['estimates'].append({"source":"attalpresident.fr, « Réformer l'assurance chômage et réaliser cinq milliards d'économies » (3/07/2026)","year":2026,"value":"« dégager 5 milliards d'euros d'économies » ; « créer au moins 100 000 emplois »","low_md":5,"high_md":5,"url":ATT5})
BFM0311='https://www.bfmtv.com/economie/emploi/30-minutes-de-travail-en-plus-par-jour-pour-gagner-un-13e-voire-un-14e-mois-la-promesse-de-bruno-retailleau-qui-veut-enterrer-la-semaine-de-35-heures-s-il-est-elu-president_AV-202611031003.html'
k=M('retailleau','seuil_zero_cotisation')['claude']
k['note']+=" Le 3/11/2026 (BFMTV), le candidat présente l'exonération « à partir de la 36e heure de travail hebdomadaire » ; son site fixe le seuil à 1 623 heures par an (temps de travail annualisé) : paramètre du site retenu."
k.setdefault('inputs',[]).append({"label":"Seuil présenté le 3/11/2026","value":"« à partir de la 36e heure de travail hebdomadaire », « qu'il n'y [ait] plus de cotisations sociales ni pour le salarié, ni pour l'employeur »","source":"BFMTV (3/11/2026)","url":BFM0311})
k=M('lisnard','retraites')['claude']
k['note']+=" Capitalisation obligatoire : environ 40 % des cotisations transférées vers des comptes individuels selon Capital (6/11/2026, paraphrase du média, sans citation du candidat) : coût de transition non chiffré."
BFM1709='https://www.bfmtv.com/politique/reconquete/eric-zemmour-appelle-a-renvoyer-tous-les-chomeurs-etrangers-de-longue-duree-a-partir-d-un-an-de-chomage_AN-202609170915.html'
m=M('zemmour','remigration'); assert not any(e['url']==BFM1709 for e in m['estimates'])
m['estimates'].append({"source":"BFMTV, Face à BFM (17/09/2026)","year":2026,"value":"Le candidat « fixe la limite à \"un an de chômage\" et ce \"même si la personne est là depuis vingt ans\" »","low_md":None,"high_md":None,"url":BFM1709})
t=C['attal']['claude_total']; assert 'réseaux sociaux' not in t['missing']
t['missing']+=", prélèvement de 2 % des revenus des réseaux sociaux en France pour la santé mentale des jeunes (site de campagne, 5/11/2026 : assiette non publiée, aucune base officielle ni chiffrage indépendant, non compté)"
D['asof']='8 novembre 2026'

# --- review 42 : verdicts, voie juridique et pratique seulement (08/11/2026) ; registre S223
# Décision du porteur du 8/11, la même pour les 8 : le verdict juge la voie juridique et pratique, jamais le coût, l'écart avec le chiffre du
# camp, ni la précision du programme. « Sous conditions » = condition identifiée hors de la décision (accord de tiers : collectivités,
# partenaires sociaux, autre État ou institution ; contrats en cours ; obligation européenne ; capacités à bâtir ; rendement ou contenu d'une
# autre mesure ; risque de censure précis). Un paramètre, un contenu ou une échéance non publiés ne changent plus le verdict : l'obstacle le dit
# (« … non publié ») et la mesure est non chiffrable ou comptée selon la règle des objectifs. Revue des 58 « sous conditions » retenues.
# Règles communes écrites à cette occasion :
#  - assurance chômage : règles fixées par une convention des partenaires sociaux agréée par le Gouvernement, ou par décret faute d'accord
#    (code du travail, art. L. 5422-20 et suivants), ou par la loi : la décision reste au Gouvernement et au Parlement, « faisable » pour les 4 ;
#  - retraite par capitalisation créée par la loi : « faisable », le coût de la transition n'étant pas une condition (Lisnard, Retailleau,
#    Zemmour, Attal) ; Philippe garde « sous conditions » : la capitalisation est alimentée par les réserves de l'Agirc-Arrco, régime géré par
#    les partenaires sociaux (accord de tiers) ;
#  - services civiques ou nationaux obligatoires pour une classe d'âge : capacités d'accueil et d'encadrement à bâtir, même obstacle pour les 4 ;
#  - écoles des collectivités (cantine, bâtiments) : mise en œuvre par les collectivités, « sous conditions » pour les 2 ;
#  - RSA versé par les départements : le droit du RSA est fixé par la loi, les départements l'appliquent ; seul le droit à des moyens
#    convenables d'existence (alinéa 11 du Préambule de 1946) garde « sous conditions » au RSA limité dans le temps de Zemmour ;
#  - plans de postes, prisons, fraude (moyens de contrôle), renouvelables (contrats signés), certificats d'économies d'énergie (directive) :
#    conditions hors de la décision, inchangés.
# Obstacles nettoyés de toute raison de coût ou de chiffre du camp, verdict inchangé (voir S223).
def _n(s): return s.replace('\xa0',' ').replace(' ',' ')
def VB(cid,mid,old_v,new_v,old_ob,new_ob):
    m=M(cid,mid); assert m['verdict']==old_v and _n(m['obstacle'])==_n(old_ob),(cid,mid,m['verdict'],m['obstacle'])
    m['verdict']=new_v; m['obstacle']=new_ob
SC,FA='sous_conditions','faisable'
FNP="financement non précisé dans la mesure"
# (1) seule raison = paramètre, contenu ou échéance non publiés, coût, financement ou rendement : « faisable »
VB('le-pen','mesures-sectorielles',SC,FA,"Contenu non publié.","Par la loi de finances ; contenu non publié ; "+FNP+".")
VB('melenchon','retraites',SC,FA,"Par la loi ; échéance du passage à 60 ans non publiée ; "+FNP+".","Par la loi ; échéance du passage à 60 ans non publiée ; "+FNP+".")
VB('melenchon','niches',SC,FA,"Les trois niches pèsent ≈20 Md€ : 22 Md€ suppose de tout supprimer",
   "Par les lois de finances et de financement de la Sécurité sociale ; niches visées au-delà du crédit d'impôt recherche et ampleur du rabot non publiées.")
VB('melenchon','culture',SC,FA,"Par la loi de finances ; échéance non publiée.","Par la loi de finances ; échéance non publiée ; "+FNP+".")
VB('melenchon','aide_developpement',SC,FA,"Par la loi de finances ; échéance non publiée.","Par la loi de finances ; échéance non publiée ; "+FNP+".")
VB('philippe','production',SC,FA,"Aides supprimées non identifiées (liste non publiée) ; CVAE déjà supprimée d'ici 2030 par la loi.",
   "Par les lois de finances et de financement de la Sécurité sociale ; liste des aides supprimées non publiée ; CVAE déjà supprimée d'ici 2030 par la loi.")
VB('philippe','famille',SC,FA,"Seuils de dégressivité et aides remplacées non publiés.",
   "Par la loi de financement de la Sécurité sociale ; seuils de dégressivité et aides remplacées non publiés.")
VB('philippe','heures_sup',SC,FA,"Par la loi de financement de la Sécurité sociale ; heures concernées fixées par accord d'entreprise, volume non publié (mesure non chiffrable) ; recoupe l'exonération existante ; "+FNP+".",
   "Par la loi de financement de la Sécurité sociale ; volume d'heures concerné non publié (durée du travail fixée par accord d'entreprise) ; recoupe l'exonération existante ; "+FNP+".")
TREND="rendement dépendant des comportements (départs, optimisation)"
VB('glucksmann','heritages',SC,FA,"Seuil >2 M€ seul insuffisant : exige une réforme d'assiette (Dutreil, assurance-vie)",
   "Par les lois de finances et de financement de la Sécurité sociale ; taux et assiette de la taxe (pacte Dutreil, assurance-vie) non publiés ; "+TREND+".")
VB('glucksmann','leasing_social',SC,FA,"Par la loi de finances ; financement et échéance non publiés.","Par la loi de finances ; échéance non publiée ; "+FNP+".")
VB('lisnard','allocation',SC,FA,"Plafond non défini ; égalité devant la loi pour les étrangers",
   "Par la loi ; plafond (part du SMIC) et aides fusionnées non publiés.")
VB('lisnard','foncier',SC,FA,"Taux et rendement de la fiscalité foncière de remplacement non publiés ; droits de mutation perçus par les départements.",
   "Par la loi de finances ; compensation des départements pour les droits de mutation ; taux et rendement de la fiscalité foncière de remplacement non publiés.")
VB('attal','ia',SC,FA,"Part nouvelle des 100 Md€ publics non publiée (fonds européens et crédits existants cités).",
   "Par la loi de finances ; part nouvelle des 100 Md€ publics non publiée (fonds européens et crédits existants cités) ; "+FNP+".")
VB('retailleau','travail',SC,FA,"Par la loi ; RSA versé par les départements ; modalités du plafond à 70 % du SMIC non publiées.",
   "Par la loi ; RSA versé par les départements (compensation de leurs charges) ; modalités du plafond à 70 % du SMIC non publiées.")
# retraites : la capitalisation créée par la loi et son coût de transition ne sont pas des conditions hors de la décision
TCAP="financement de la transition vers la capitalisation (double cotisation) non précisé dans la mesure"
VB('lisnard','retraites',SC,FA,"Par la loi ; calendrier du recul et de la bascule vers la capitalisation non publié ; coût de la transition (double cotisation) non chiffré.",
   "Par la loi ; calendrier du recul et de la bascule vers la capitalisation non publié ; "+TCAP+".")
VB('retailleau','retraites',SC,FA,"Par la loi ; calendrier non publié ; coût de la transition vers la capitalisation non chiffré.","Par la loi ; calendrier non publié ; "+TCAP+".")
VB('zemmour','retraites',SC,FA,"Par la loi ; âge retenu (64 ou 65 ans) non tranché ; coût de la transition vers la capitalisation non chiffré.",
   "Par la loi ; âge retenu (64 ou 65 ans) non tranché ; "+TCAP+".")
VB('attal','retraites',SC,FA,"Par la loi ; décotes, surcotes et durée de cotisation non publiées.","Par la loi ; décotes, surcotes, durée de cotisation et part de capitalisation non publiées.")
VB('philippe','retraites',SC,SC,"Par la loi ; capitalisation alimentée par les excédents de l'Agirc-Arrco, régime géré par les partenaires sociaux ; exemptions non chiffrées.",
   "Par la loi ; capitalisation alimentée par les réserves de l'Agirc-Arrco, régime complémentaire géré par les partenaires sociaux : accord de ceux-ci.")
# assurance chômage : une seule règle pour les 4
TCHO="Par décret : convention des partenaires sociaux agréée par le Gouvernement, ou décret faute d'accord (code du travail, art. L. 5422-20 et suivants) ; ou par la loi"
VB('melenchon','chomage',SC,FA,"Convention d'assurance chômage et décret ; "+FNP+".",TCHO+" ; "+FNP+".")
VB('philippe','chomage',SC,FA,"Convention d'assurance chômage et décret ; jours de carence : par la loi.",TCHO+" ; jours de carence : par la loi.")
VB('attal','travail',SC,FA,"Convention d'assurance chômage et décret.",TCHO+" ; contingent d'heures supplémentaires : par la loi.")
VB('retailleau','chomage',SC,FA,"Convention d'assurance chômage et décret ; risque de report des ruptures conventionnelles vers les licenciements.",TCHO+".")
# (2) même type, même verdict et même formulation : services civiques ou nationaux obligatoires (capacités à bâtir)
TSERV="Par la loi ; capacités d'accueil et d'encadrement à bâtir pour environ 800 000 jeunes par an"
VB('melenchon','service_citoyen',SC,SC,"Capacités d'accueil pour environ 800 000 jeunes par an.",TSERV+".")
VB('glucksmann','service_civique',SC,SC,"Capacités d'accueil pour environ 800 000 jeunes par an",TSERV+".")
VB('attal','engagement_civique',SC,SC,"Forme et capacités d'accueil non publiées.",TSERV+" ; forme non publiée.")
VB('philippe','service_national',SC,SC,"Durée, forme et calendrier non publiés.",TSERV+" ; durée, forme et calendrier non publiés.")
# écoles des collectivités : mise en œuvre par elles (cantine de Mélenchon inchangée)
VB('attal','batiments_scolaires',SC,SC,"Périmètre, part de l'État et part déjà prévue non publiés ; bâtiments des collectivités.",
   "Par la loi de finances ; bâtiments scolaires des collectivités (communes, départements, régions) : travaux menés par elles ; périmètre, part de l'État et part déjà prévue non publiés.")
# prisons : même obstacle pour toutes les fiches, sans chiffre du camp
VB('le-pen','prisons',SC,SC,PRIS_OB+' 1,0 Md€ inscrit dès 2027 au contre-budget.',PRIS_OB)
# (3) obstacles des autres verdicts : sans raison de coût ni de chiffre du camp (niveau inchangé)
VB('melenchon','dette','bloque','bloque',"Chemin : modifier l'article 123 du traité européen, à l'unanimité des 27, ou sortir de l'euro. Même appliquée, l'effet net reste proche de zéro.",
   "Chemin : modifier l'article 123 du traité européen, à l'unanimité des 27, ou sortir de l'euro.")
for cid in ('melenchon','glucksmann'):
    VB(cid,'smic',FA,FA,"Un décret suffit ; coût des allègements de cotisations et effet sur l'emploi peu qualifié ; "+FNP+".","Un décret suffit ; effet sur l'emploi peu qualifié ; "+FNP+".")
VB('philippe','jeunes_parents',FA,FA,"Par la loi de finances ; "+FNP+" ; coût non vérifié indépendamment (impôt payé par les foyers ayant un enfant de moins de 3 ans non publié).","Par la loi de finances ; "+FNP+".")
VB('retailleau','ia',FA,FA,"Par la loi de finances ; "+FNP+" ; économies attendues de l'IA non chiffrées indépendamment.","Par la loi de finances ; "+FNP+".")
VB('retailleau','seuil_zero_cotisation',FA,FA,"Par la loi de financement de la Sécurité sociale ; autofinancement par des heures nouvelles non démontré.",
   "Par la loi de financement de la Sécurité sociale ; "+FNP+" (le camp l'attend des heures nouvelles travaillées).")
for cid in ('le-pen','retailleau','lisnard','zemmour'):
    VB(cid,'ame',FA,FA,"Une loi suffit ; report de dépenses vers l'hôpital (soins urgents).","Une loi suffit.")
# --- review 43 : simulateur, trous et asymétries (08/11/2026) ; registre S224, S225 et suivants
# Décisions du porteur du 8/11 (audit du simulateur), la même règle pour les 8 ; valeurs officielles ouvertes le 8/11.
# (0) Règle unique du simulateur (méthode, CLAUDE.md, DEVELOPPER.md) : un gain publié par le candidat et confirmé en 2026 compte, qu'il soit
#     compté ou non dans le total, au montant minimal d'une fourchette, sans les mesures de financement ; aucun gain pour une mesure non confirmée
#     ou sans montant publié. Branche « part financée » (promised_md) retirée du simulateur : plus aucun candidat ne l'utilisait.
SP_AAH='https://www.service-public.gouv.fr/particuliers/vosdroits/F12242'
SP_PENS='https://www.service-public.gouv.fr/particuliers/vosdroits/F415'
SP_CSG='https://www.service-public.gouv.fr/particuliers/vosdroits/F2971'
# (1) droit actuel : AAH au montant maximal (1 041,59 €, service-public.gouv.fr, page vérifiée le 14/09/2026) ; impôt des pensions : abattement de
#     10 %, au moins 454 € par pensionné et au plus 4 439 € par foyer (revenus 2025, F415, vérifiée le 15/04/2026) ; net imposable d'une pension au
#     taux normal de CSG (8,3 %, dont 5,9 déductibles ; CRDS 0,5 % ; Casa 0,3 % ; F2971, vérifiée le 1/06/2026) : (1 − 5,9 %) / (1 − 9,1 %) ≈ 1,035
SQ['aah']=1041.59; SQ['aah_url']=SP_AAH
SQ['ir'].update(net_imposable_pension=round((1-0.059)/(1-0.091),3),abat_pension_min=454,abat_pension_max=4439,url_pensions=SP_PENS,url_csg_pensions=SP_CSG)
assert SQ['ir']['net_imposable_pension']==1.035
k=M('melenchon','aah')['claude']; a0="(non revalorisé en 2026)"; i0=[i for i in k['inputs'] if a0 in i['value']]; assert len(i0)==1
i0[0]['value']=i0[0]['value'].replace(a0,"(1 041,59 € au maximum en 2026 selon service-public.gouv.fr, page vérifiée le 14/09/2026 ; chiffrage gardé sur le montant du même document que la dépense)")
# (2) SMIC et point d'indice : le traitement d'un agent public est le plus élevé des deux (salaire relevé par le point, nouveau SMIC), pas leur somme
#     (pipeline/template.html) ; seul Mélenchon propose les deux.
assert [c0['id'] for c0 in D['candidates'] if c0['sim'].get('smic_net') and c0['sim'].get('point_indice_pct')]==['melenchon']
# (3) Lisnard, même règle qu'Attal : point publié « entre 200 et 400 euros par mois » nets au salaire médian (BFMTV, 3/11 ; Capital, 4/11) →
#     montant minimal, 200 € à 2 238 € (Insee ; 2 200 € selon le candidat), au prorata en dessous. Ce gain comprend ou remplace la baisse de la CSG
#     (le candidat ne détaille pas) : jamais additionnés, le plus grand des deux jusqu'au salaire médian ; au-delà, la seule baisse de la CSG (comptée,
#     valable pour tous les revenus d'activité) au prorata, avec une note. Part imposable : 1 (CSG et CRDS déductibles chez Lisnard, cotisations).
sl=C['lisnard']['sim']; s0=sl['salaire_net']; assert s0['gain_mensuel']==91.6 and s0['prorata'] and s0['imposable']==1 and s0['independants']
sl['salaire_net']={"points":[[2238,200]],"public":"salariés","imposable":1,"independants":True,
 "note":"Baisse des cotisations : « entre 200 et 400 euros par mois » nets de plus au salaire médian (2 238 € net, Insee ; 2 200 € selon le candidat, BFMTV, 3/11/2026) : montant minimal retenu, 200 €/mois ; en dessous, au prorata du salaire (notre calcul)",
 "au_dela":"Baisse des cotisations au-delà du salaire médian (2 238 € net) : montant non publié ; seule la baisse de la CSG, valable pour tous les revenus d'activité, est calculée",
 "socle":{"gain_mensuel":s0['gain_mensuel'],"ref":s0['ref'],"imposable":1,"court":"CSG ramenée de 9,2 % à 6,6 %","note":s0['note']}}
a0="Baisse des cotisations : « entre 200 et 400 euros par mois » nets de plus pour un salaire médian de 2 200 € net (BFMTV, 3/11/2026), 250 à 400 € selon d'autres interventions ; au-delà de la baisse de CSG, aucun paramètre publié : non calculé ici."
assert sl['tous'].count(a0)==1; sl['tous']=[x for x in sl['tous'] if x!=a0]
k=M('lisnard','cotisations')['claude']; a0="mécanisme non précisé, aucun gain calculé au simulateur (même règle que toute baisse non chiffrée)."; assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"mécanisme non précisé. Au simulateur, même règle que le gain publié d'Attal : montant minimal de la fourchette, 200 €/mois au salaire médian, au prorata en dessous ; ce gain comprend ou remplace la baisse de la CSG, qui ne s'y ajoute pas (le plus grand des deux), et seule cette baisse de la CSG est calculée au-delà du salaire médian.")
# (4) services obligatoires des jeunes : même ligne pour les 17-25 ans, rémunération lue dans les données de chaque candidat ; sans montant publié, une note
sg=C['glucksmann']['sim']; t0=sg['service_jeunes']; assert t0.startswith("Service obligatoire de 10 mois")
sg['service_jeunes']={"note":t0,"montant":round(504.98+114.85,2),"mois":10,"approx":True}
C['melenchon']['sim']['service_jeunes']={"note":"Service citoyen obligatoire de 9 mois avant 25 ans, rémunéré au SMIC du programme (1 700 € net par mois)","montant":1700,"mois":9}
C['attal']['sim']['service_jeunes']={"note":"Un mois d'engagement civique obligatoire avant 25 ans : forme et indemnité non publiées, non calculé ici."}
C['philippe']['sim']['service_jeunes']={"note":"Service national obligatoire : durée, forme et indemnité non publiées, non calculé ici."}
# (5) AAH : profil ajouté. Mélenchon : AAH portée à 1 700 € (allocation différentielle : même hausse pour tout allocataire). Aides réservées : l'AAH
#     suit la condition des minima chez les 4 candidats concernés, leur mesure visant toutes les prestations non contributives (Lisnard, Zemmour,
#     Retailleau : « prestations sociales » après cinq ans) ou nommant l'AAH (Le Pen ; étude chiffrée de l'Institut Montaigne 2024, reprise pour
#     Retailleau : RSA, prime d'activité, AAH, aides au logement). Gel d'Attal : « toutes les prestations sociales », l'AAH comprise, comme les
#     minima, les allocations familiales et les APL. Plafond des aides de Retailleau : application à l'AAH non publiée, une note.
C['melenchon']['sim'].update(aah_max=1700,aah_note="AAH portée au niveau du SMIC du programme : 1 700 € net par mois au maximum")
sa=C['attal']['sim']; assert 'aah' not in sa['gel_status']; sa['gel_status'].append('aah')
C['retailleau']['sim']['aah_nc']="Total des aides non contributives plafonné à 70 % du SMIC net : application à l'AAH non publiée, non calculé ici."
# (6) impôt des retraités calculé comme celui des actifs (même barème, décote, abattement de 10 % sur les pensions) ; Lisnard : fin de l'abattement ;
#     réformes de l'impôt qui valent pour tous les contribuables (Le Pen : part entière dès le 2e enfant ; Lisnard : quotient sans plafond, CSG et
#     CRDS déductibles, net imposable d'une pension au taux normal (1 − 8,3 % − 0,5 %) / (1 − 9,1 %) ≈ 1,003) ; gel des pensions compté net d'impôt.
sl['ir_reforme']['ni_pension']=round((1-0.083-0.005)/(1-0.091),3); assert sl['ir_reforme']['ni_pension']==1.003
sl['abattement_pensions']="Abattement de 10 % sur les pensions supprimé : impôt sur le revenu en hausse"
a0="impôt en hausse pour les retraités imposables (non calculé ici)"; assert sl['retraites_actuels'].count(a0)==1
sl['retraites_actuels']=sl['retraites_actuels'].replace(a0,"impôt en hausse pour les retraités imposables (calculé ici)")
# (7) gains symétriques des pertes. Mélenchon, assurance chômage (fiche comptée) : la baisse de 25 % de la durée décidée en 2023 est annulée,
#     18 mois ÷ 0,75 = 24 mois avant 55 ans, même ligne que les baisses de durée de Philippe, Attal et Retailleau. Fin des jours de carence et
#     arrêts payés à 100 % : non comptés (coût non publié), une note sans montant.
C['melenchon']['sim']['chomage_duree']={"mois":round(18/0.75),"avant":55,"note":"baisse de 25 % de la durée décidée en 2023 annulée (18 mois ÷ 0,75)"}
C['melenchon']['sim']['carence_note']="Arrêts maladie payés à 100 % et fin des jours de carence (programme du 6/11/2026) : gain seulement en cas d'arrêt, coût non publié, non calculé ici."
# (8) notes sans montant, même forme pour tous, pour les mesures comptées que le simulateur ne sait pas calculer
SP_FR='https://www.service-public.gouv.fr/particuliers/actualites/A17166'
sm=C['melenchon']['sim']
sm['tous'].append("« 100 % Sécu » : soins prescrits remboursés à 100 % et mutuelle remplacée par la Sécurité sociale, financée par une cotisation dont le taux n'est pas publié : gain ou perte selon votre mutuelle, non calculé ici ; franchises médicales et participations forfaitaires supprimées (jusqu'à 140 € par an et par personne, 70 € pour chacune depuis le 1/10/2026).")
sm['logement']=(sm.get('logement') or [])+[{"when":["credit","proprio"],"t":"Aides à l'isolation des logements et au remplacement des chaudières au fioul et au gaz (plan d'investissement publié) : montant par ménage non publié, non calculé ici."}]
assert all(h['seuil']>=2000000 for h in sm['heritage'])
sm['heritage']=[{"seuil":100000,"effet":"Héritages inférieurs à 150 000 € exonérés de droits de succession (programme du 6/11/2026 ; coût non publié, hors de notre total)."}]+sm['heritage']
sp=C['le-pen']['sim']
sp['tous']=(sp.get('tous') or [])+["Soins dentaires remboursés à 100 % de la base de la Sécurité sociale : gain selon vos soins et votre mutuelle, non calculé ici.",
  "Congé de proche aidant mieux indemnisé, et 300 €/mois pour l'aidant qui vit avec la personne aidée (amendement du groupe RN au budget de la Sécurité sociale pour 2026) : public non défini, non calculé ici."]
sp['logement']=(sp.get('logement') or [])+[{"when":["loc","credit","proprio","heberge"],"t":"Prêt public à taux zéro pour les jeunes ménages français, effacé à la naissance du 3e enfant (si la révision de la Constitution passe) : montant et conditions non republiés, non calculé ici."}]
assert not any('Flat tax' in p['effet'] for p in sp['patrimoine'])
sp['patrimoine']=[{"seuil":300000,"effet":"Flat tax ramenée de 31,4 % à 30 % (hausse de la CSG sur l'épargne financière votée pour 2026 annulée)."}]+sp['patrimoine']
sz=C['zemmour']['sim']; MPR_N="Fin de MaPrimeRénov' : plus d'aide de l'État pour isoler un logement ou changer de chauffage."
assert MPR_N in C['retailleau']['sim']['tous'] and MPR_N not in sz['tous']; sz['tous'].append(MPR_N)
# (9) Philippe : la note de la fiche disait que le simulateur applique la carence « dans le public et le privé » ; le site vise les deux, mais
#     dans le privé le droit en vigueur compte déjà trois jours : rien ne change, le texte est aligné sur le calcul (public seulement).
k=M('philippe','chomage')['claude']; a0="Le simulateur applique trois jours de carence dans le public et le privé."; assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"Le simulateur applique les trois jours de carence aux seuls agents publics : dans le privé, la mesure ne change pas le droit en vigueur (trois jours déjà).")
# (10) baisses de cotisations salariales d'Attal et de Retailleau : les sources parlent des « salariés » (« tous les salariés » chez Retailleau)
#      sans exclure le public : appliquées aux agents publics et aux enseignants, hypothèse écrite dans la note, la même pour les deux.
for cid in ('attal','retailleau'):
    sn=C[cid]['sim']['salaire_net']; assert 'agents publics' not in sn['note']
    sn['note']+=" ; appliquée aussi aux agents publics et aux enseignants, le candidat parlant des salariés sans exclure le public (notre hypothèse)"
# (12) S224 : fin de MaPrimeRénov' (Retailleau) et de l'Anah (Zemmour) : même règle que la fin des certificats d'économies d'énergie des mêmes
#      candidats. Obligation européenne précise : directive (UE) 2024/1275, article 9 (consommation moyenne d'énergie primaire du parc résidentiel
#      en baisse d'au moins 16 % entre 2020 et 2030) et article 17 (financement approprié de la rénovation) : « sous conditions », même formulation.
EPBD='https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202401275'
TEPBD="l'objectif de rénovation du parc résidentiel de l'article 9 de la directive (UE) 2024/1275 (consommation moyenne d'énergie primaire en baisse d'au moins 16 % entre 2020 et 2030), avec un financement approprié (article 17), reste à atteindre par d'autres mesures ; dossiers déjà engagés à payer."
VB('retailleau','fin_maprimerenov',FA,SC,"Dossiers engagés à payer ; objectifs européens de rénovation","Par la loi de finances ; "+TEPBD)
VB('zemmour','anah',FA,SC,"Dossiers engagés à payer ; objectifs européens de rénovation","Par la loi ; "+TEPBD)
for cid,mid in (('retailleau','fin_maprimerenov'),('zemmour','anah')):
    M(cid,mid)['claude'].setdefault('inputs',[]).append({"label":"Obligation européenne","value":"« Les États membres veillent à ce que la consommation moyenne d’énergie primaire en kWh/(m2.an) pour l’ensemble du parc immobilier résidentiel: a) diminue d’au moins 16 % par rapport à 2020 d’ici à 2030 » (art. 9) ; « Les États membres prévoient un financement approprié, des mesures de soutien et d’autres instruments » (art. 17)","source":"Directive (UE) 2024/1275 sur la performance énergétique des bâtiments, Journal officiel de l'UE","url":EPBD})
# (13) S233 : fiche « Baisse des cotisations » de Lisnard (hors total, doublon des fiches CSG, hors de la revue des mesures retenues) : obstacle fondé sur
#      le coût ; même règle des verdicts que les autres (S223) : voie juridique seulement, financement dit dans l'obstacle
VB('lisnard','cotisations',SC,FA,"Coût certain ; financement par des économies non identifiées","Par la loi de financement de la Sécurité sociale ; barème de la baisse au-delà de la CSG non publié ; "+FNP+".")
D['asof']='8 novembre 2026'

# --- review 44 : arrêts maladie de Mélenchon, auto-déclaration (08/11/2026) ; registre S234
# Programme du 6/11 (« Mettre en sécurité sociale », chapitre 1) : « … l'auto-déclaration pour les arrêts de courte durée » (durée non publiée) :
# ajoutée à la ligne non comptée des arrêts maladie (coût non publié) ; proposition en Vie quotidienne (santé, life.py, bloc review 44) et au quiz.
t=C['melenchon']['claude_total']; a0="arrêts maladie payés à 100 % et fin des jours de carence"; assert t['missing'].count(a0)==1
t['missing']=t['missing'].replace(a0,"arrêts maladie payés à 100 %, fin des jours de carence et auto-déclaration des arrêts de courte durée (durée non publiée)")

# --- review 45 : manques des candidats, fiches et simulateur (08/11/2026) ; registre S235 et suivants
# Relevé des manques du 8/11 (sources ouvertes et citations relues le 8/11), décisions du porteur appliquées avec les règles communes, la même
# règle pour les 8 (chaque cas dit « même règle que … »). Valeurs officielles nouvelles ouvertes le 8/11 : Institut Montaigne (exonération des
# hausses de salaire, 2022 et 2024 ; gratuité de l'éducation, 2022) ; Banque de France (projections du 15/09/2026 : inflation 1,9 % en 2027, 1,6 %
# en 2028) ; Assemblée nationale (indemnités journalières de maternité et de paternité 2023) ; Insee (distribution des salaires du privé 2025,
# Insee Première n° 2132 ; effectifs de la fonction publique par versant fin 2024) ; Conseil constitutionnel (décision n° 2012-653 DC).
def _nb(s): return s.replace('\xa0',' ').replace(' ',' ')
def MISS(cid,old,new):
    t=C[cid]['claude_total']; assert _nb(t['missing']).count(old)==1,(cid,old); t['missing']=_nb(t['missing']).replace(old,new)
def MISS_ADD(cid,txt): t=C[cid]['claude_total']; t['missing']=(t.get('missing','')+', '+txt).strip(', ')
RNCB='https://back.deputes-rn.fr/wp-content/uploads/2026/10/GRN-CONTRE-BUDGET-2027-DOSSIER.pdf'
RNCB_S="Groupe RN, contre-budget 2027 (annexe « Postes d'économies et de dépenses »)"
# (1) Le Pen
# (a) exonération de cotisations patronales des hausses de salaire de 10 % (salaires jusqu'à 3 SMIC) : paramètres redits en 2026 (porte-parole
#     de campagne, 2/11 ; candidate, 5/11, AFP) ; dépense ou baisse de prélèvement = médiane des chiffrages indépendants : Institut Montaigne 2022
#     (manque à gagner médian 10,5 Md€, 9 à 12, brut) ; le chiffrage de 2024 du même institut (12 Md€ nets en 2029, 15 bruts) est incohérent avec son
#     propre tableau (4 Md€ en 2029) : en borne. Cotisations patronales : nettes de l'impôt sur les sociétés récupéré (règle commune, 20 %), comme
#     les cotisations patronales de Retailleau. Montants de la source, non convertis (masse salariale de 2020 projetée par la source).
MT22H='https://www.institutmontaigne.org/presidentielle-2022/marine-le-pen/exonerer-de-cotisations-patronales-les-hausses-de-10-des-salaires-inferieurs-a-3-smic/'
MT24H='https://www.institutmontaigne.org/legislatives-2024/rassemblement-national/exonerer-les-entreprises-des-cotisations-patronales-sur-les-hausses-de-10-des-grilles-de-salaires-pour-tous-les-salaries-sous-3-smic/'
AFP0511='https://marine-oceans.com/actualites/le-pen-refuse-dobliger-les-entreprises-a-augmenter-les-salaires-sinon-on-entre-dans-lurss/'
hc,hl,hh=round(-10.5*0.8,1),-12.0,round(-9*0.8,1); assert (hc,hl,hh)==(-8.4,-12.0,-7.2)
ADD('le-pen',{"id":"hausses_salaire","theme":"travail","title":"Hausses de salaire de 10 % sans cotisations patronales","proposal":"Exonérer de cotisations patronales les hausses de salaire de 10 % décidées par les entreprises, pour les salaires jusqu'à 3 fois le SMIC.",
  "claimed":"Non chiffré par le camp en 2026","claimed_md":None,
  "estimates":[{"source":"Institut Montaigne (2022)","year":2022,"value":"« Estimation médiane : manque à gagner de 10,5 Md€ » (9 à 12 Md€ en 2027 ; 6,8 à 9 Md€ nets d'un retour de 25 %)","low_md":-12,"high_md":-9,"url":MT22H},
    {"source":"Institut Montaigne (2024)","year":2024,"value":"0,8 Md€ en 2025, 4,8 Md€ en 2027 et 12 Md€ en 2029 (15 Md€ bruts, retour d'impôt sur les sociétés de 20 %) ; le tableau de la même page donne 4 Md€ en 2029","low_md":-12,"high_md":-4,"url":MT24H},
    {"source":"AFP, dépêche du 5/11/2026 reprise par Marine & Océans","year":2026,"value":"La candidate se dit « favorable à une incitation pour les entreprises qui augmentaient les salaires de 10% », « en les exonérant des charges afférentes »","low_md":None,"high_md":None,"url":AFP0511}],
  "consensus":"isolé","verdict":"faisable","obstacle":"Par la loi de financement de la Sécurité sociale ; durée de l'exonération non publiée en 2026 ; financement non précisé dans la mesure.",
  "claude":{"id":"hausses_salaire","central":hc,"low":hl,"high":hh,"method":"médiane",
    "formula":"Seul chiffrage indépendant cohérent : Institut Montaigne (2022), manque à gagner médian de 10,5 Md€ par an (9 à 12) ; cotisations patronales déductibles du bénéfice : nettes de l'impôt sur les sociétés récupéré (règle commune, 20 %, même règle que les cotisations patronales de Retailleau) : 10,5 × 0,8 ≈ −8,4 Md€ ; borne basse : chiffrage de 2024 du même institut, 12 Md€ nets en 2029 (cinquième année du dispositif) ; borne haute : estimation basse de 2022 (9), nette à 20 % (−7,2)",
    "inputs":[{"label":"Chiffrage de 2022","value":"« Estimation médiane : manque à gagner de 10,5 Md€ » ; basse 9, haute 12 (en 2027) ; dispositif de cinq ans ; salaires sous 3 SMIC estimés à 70 % de la masse salariale brute (450 Md€ en 2020)","source":"Institut Montaigne (2022)","url":MT22H},
      {"label":"Chiffrage de 2024","value":"« Cette mesure est estimée à un coût de 800 millions d'euros en 2025 », 4,8 Md€ en 2027 et 12 Md€ en 2029 ; 10 % des entreprises intéressées chaque année ; « retour IS » de 20 % ; le tableau cumulé de la même page donne 4 Md€ en 2029 : retenu en borne seulement","source":"Institut Montaigne (2024)","url":MT24H},
      {"label":"Proposition redite en 2026","value":"« favorable à une incitation pour les entreprises qui augmentaient les salaires de 10% », « en les exonérant des charges afférentes » (salon Euronaval, 5/11/2026) ; plafond de 3 SMIC redit par le porte-parole de campagne (BFMTV, 2/11/2026)","source":"AFP, dépêche du 5/11/2026 reprise par Marine & Océans","url":AFP0511}]+[IN_ISC],
    "note":"Durée de l'exonération non publiée en 2026 (cinq ans dans le programme de 2022) : le chiffrage retient le régime de croisière, comme les sources. Montants de la source, en euros courants de son scénario, non convertis. La hausse de salaire reste décidée par l'employeur : le simulateur ne compte aucun gain garanti (note)."}})
MISS('le-pen',"exonération des hausses de salaire jusqu'à 10 % (salaires jusqu'à 3 fois le SMIC, porte-parole de campagne, 2/11/2026), ","")
C['le-pen']['sim']['salaire_note']="Hausses de salaire de 10 % exonérées de cotisations patronales (jusqu'à 3 SMIC) : hausse décidée par l'employeur, aucun gain garanti, non calculé ici."
# (b) demi-part des veuves et veufs généralisée : ligne de 1,000 Md€ du contre-budget (budget publié ligne à ligne : toute ligne ≥ 1 Md€ non couverte
#     par une fiche est ajoutée ; baisse d'impôt sans chiffrage indépendant = chiffre du camp ±50 %, même règle que les jeunes parents de Philippe)
ADD('le-pen',{"id":"demi_part_veufs","theme":"fiscalite","title":"Demi-part des veuves et veufs généralisée","proposal":"Rendre à toutes les veuves et à tous les veufs la demi-part fiscale supplémentaire.",
  "claimed":"1,0 Md€ (contre-budget 2027)","claimed_md":-1.0,
  "estimates":[{"source":RNCB_S,"year":2026,"value":"« Généralisation de la demi-part pour les veuves et veufs 1,000 »","low_md":-1.0,"high_md":-1.0,"url":RNCB}],
  "consensus":"isolé","verdict":"faisable","obstacle":"Par la loi de finances ; financement non précisé dans la mesure.",
  "claude":{"id":"demi_part_veufs","central":-1.0,"low":-1.5,"high":-0.5,"method":"camp",
    "formula":"Ligne de 1,0 Md€ du contre-budget, aucun chiffrage indépendant : chiffre du camp, fourchette ±50 % (règle des budgets publiés ligne à ligne, même règle que les jeunes parents de Philippe)",
    "inputs":[{"label":"Ligne du contre-budget 2027","value":"« Généralisation de la demi-part pour les veuves et veufs 1,000 »","source":RNCB_S,"url":RNCB}],
    "note":"Ligne d'au moins 1 Md€ d'un budget publié : ajoutée en fiche (elle était comptée à tort parmi les dépenses de moins de 1 Md€)."}})
MISS('le-pen',", demi-part des veufs…",'…')
# (c) MaPrimeRénov' remplacée par un prêt à taux zéro « 100 % Rénov' » : même règle et même valeur que les suppressions comptées chez Retailleau
#     (fin de MaPrimeRénov') et Zemmour (Anah) : part publique de MaPrimeRénov' ; le prêt à taux zéro qui la remplace a des paramètres non publiés
#     (coût non chiffrable, dit dans la note et le registre) ; même verdict (obligation européenne de rénovation, S224)
mr=M('retailleau','fin_maprimerenov'); kr=mr['claude']; assert (kr['central'],kr['low'],kr['high'])==(2.0,1.2,2.1)
ADD('le-pen',{"id":"maprimerenov","theme":"depense","title":"MaPrimeRénov' remplacée par un prêt à taux zéro","proposal":"Remplacer MaPrimeRénov' par un prêt à taux zéro « 100 % Rénov' ».",
  "claimed":"+5,1 Md€ (contre-budget 2027)","claimed_md":5.1,
  "estimates":[{"source":RNCB_S,"year":2026,"value":"« Remplacement de MaPrimeRenov par le 100 % Renov' 5,100 »","low_md":5.1,"high_md":5.1,"url":RNCB}],
  "consensus":"isolé","verdict":"sous_conditions","obstacle":"Par la loi de finances ; "+TEPBD.replace("reste à atteindre par d'autres mesures","reste à atteindre, ici avec le prêt à taux zéro qui remplace l'aide"),
  "claude":{"id":"maprimerenov","central":kr['central'],"low":kr['low'],"high":kr['high'],"method":"ascendant",
    "formula":"Même règle et même valeur que la fin de MaPrimeRénov' de Retailleau et la suppression de l'Anah de Zemmour : part de MaPrimeRénov' payée par des fonds publics en 2026, dotation de l'État à l'Anah 1,45 Md€ + recettes des quotas carbone ≈ 0,6 ≈ +2,0 Md€ (la part financée par les certificats d'économies d'énergie, payée par les fournisseurs, est hors budget) ; bornes : dotation prévue au PLF 2027 seule (1,23) ; dotation 2026 et plafond des quotas carbone (2,05)",
    "inputs":[{"label":"Ligne du contre-budget 2027","value":"« Remplacement de MaPrimeRenov par le 100 % Renov' 5,100 »","source":RNCB_S,"url":RNCB}]+[i for i in kr['inputs'] if i['label']!='Chiffre du camp'],
    "note":"Le coût du prêt à taux zéro qui remplace l'aide n'est pas compté : montant, durée et conditions non publiés (même règle que les autres prêts à taux zéro, non comptés). Le chiffre du camp (5,1 Md€) n'est pas compté au-delà de la part publique de l'aide."}})
MISS('le-pen',"prêt à taux zéro à la place de MaPrimeRénov', ","coût du prêt à taux zéro « 100 % Rénov' » qui remplace MaPrimeRénov' (montant et conditions non publiés), ")
# (d) autres lignes ≥ 1 Md€ du contre-budget : économies et recettes sans chiffrage indépendant ni base officielle qui permette le calcul : « non
#     comptées » avec le paramètre publié (règle des budgets publiés ligne à ligne) ; transferts entre administrations : sans effet sur le solde public
#     (même règle que la fraction de TVA aux communes de Retailleau) ; « retour de TVA » : effet de bouclage, exclu par la méthode
MISS_ADD('le-pen',"lignes du contre-budget 2027 sans chiffrage indépendant ni base officielle permettant le calcul (chiffres du camp pour 2027) : aides au logement plafonnées à 90 % du loyer 1,0 (répartition officielle des allocataires selon la part du loyer couverte non publiée), chèques apprentissage réservés aux étudiants avant la licence 1,6 (dispositif non défini par le document), gestion des bons du Trésor à taux fixe 4,2, logement social, dont la fin de l'exonération de taxe foncière des bailleurs sociaux, 3,2, subventions aux associations « ne relevant pas de l'intérêt général » de l'État 2,0 et des collectivités 2,0, coût de la dette 1,3, parc immobilier de l'État 1,0 ; sans effet sur le solde public : écrêtement puis rebudgétisation de la TVA transférée aux collectivités 3,4 et hausse de la cotisation employeur de la fonction publique territoriale 1,0 (transferts entre administrations, même règle que la fraction de TVA aux communes de Retailleau), « retour de TVA lié à la baisse des dépenses contraintes » 2,6 (effet de bouclage, exclu par la méthode) ; plus-values immobilières exonérées après quinze ans de détention (lettre de la candidate aux professionnels de l'immobilier, 21/09/2026 : coût non publié, répartition officielle des plus-values par durée de détention non ouverte)")
# (e) simulateur : minimum vieillesse à 1 000 € (programme de 2022, non reconfirmé, absent du contre-budget 2027 ; même texte chez Lisnard) retiré ;
#     plus-values immobilières, demi-part des veufs et AAH « au-dessus du seuil de pauvreté » (seuil non publié : 50 ou 60 % du revenu médian) : notes
sp=C['le-pen']['sim']
for k0 in ('minima_sociaux','retraites_actuels'):
    a0=" minimum vieillesse à 1 000 €/mois (il est déjà de 1 043,59 € en 2026) ;" if k0=='minima_sociaux' else " Minimum vieillesse à 1 000 €/mois (il est déjà de 1 043,59 € en 2026)."
    assert _nb(sp[k0]).count(a0)==1,(k0,sp[k0]); sp[k0]=_nb(sp[k0]).replace(a0,"")
sp['retraites_actuels']+=" Demi-part fiscale des veuves et veufs généralisée (contre-budget 2027) : impôt en baisse pour les veufs imposables qui ne l'ont pas, non calculé ici."
sp['aah_nc']="AAH « toujours au-dessus du seuil de pauvreté » (contre-budget 2027) : seuil retenu non publié (50 ou 60 % du revenu médian), non calculé ici."
sp['logement']=(sp.get('logement') or [])+[{"when":["credit","proprio"],"t":"Plus-values immobilières exonérées après 15 ans de détention (aujourd'hui 22 ans pour l'impôt, 30 ans pour les prélèvements sociaux), hors résidence principale déjà exonérée (lettre de la candidate du 21/09/2026) : non calculé ici."}]
sl=C['lisnard']['sim']; a0=" Minimum vieillesse annoncé à 1 000 €/mois (il est déjà de 1 043,59 € en 2026)."; assert _nb(sl['retraites_actuels']).count(a0)==1
sl['retraites_actuels']=_nb(sl['retraites_actuels']).replace(a0,"")
# (2) Mélenchon
# (a) point d'indice : dégel inscrit dans la loi et salaires indexés sur l'inflation « dans la fonction publique » (programme du 6/11) : coût de
#     l'indexation en 2030 par rapport au droit en vigueur (point non indexé), prévision d'inflation officielle la plus récente ouverte (Banque de
#     France, 15/09/2026 : 1,9 % en 2027, 1,6 % en 2028 ; aucune prévision officielle ouverte pour 2029) : indexation de 2028 et 2029 sur l'inflation
#     de l'année précédente, celle de 2030 non comptée ; même règle dans l'autre sens que les gels comptés (Attal, Lisnard). Compensation aux
#     collectivités : transfert entre administrations, sans effet sur le solde.
BDF0926='https://www.banque-france.fr/system/files/2026-09/Projections_macroeconomiques_Septembre_2026.pdf'
m=M('melenchon','point_indice'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-24.0,-24.0,-17)
ind=round(2.4*1.1*((1.019*1.016)-1)*100,1); ind_h=round(2.4*1.1*1.9,1); assert (ind,ind_h)==(9.3,5.0),(ind,ind_h)
CIT_IND="Porter immédiatement le SMIC mensuel à 1 700 euros net et indexer les salaires sur l’inflation dans le privé comme dans la fonction publique"
m.update(title="Point d'indice : +10 % puis indexé sur l'inflation",proposal="Revaloriser de 10 % le point d'indice des fonctionnaires des trois versants, inscrire son dégel dans la loi et indexer les salaires de la fonction publique sur l'inflation.")
SET('melenchon','point_indice',round(-24.0-ind,1),round(-24.0-ind,1),round(-17-ind_h,1),k['formula'].replace("+10 % (publié, immédiat) ≈ −24,0 Md€ ; borne haute : chiffre du camp (17)",
    f"+10 % (publié, immédiat) ≈ −24,0 Md€ ; indexation sur l'inflation ensuite (programme du 6/11/2026), par rapport au droit en vigueur (point non indexé) : 2,4 × 1,1 par point d'inflation cumulée, prévisions de la Banque de France (15/09/2026 : 1,9 % en 2027, 1,6 % en 2028) appliquées en 2028 et 2029, soit +3,5 % : ≈ −9,3 ; l'indexation de 2030 n'est pas comptée (pas de prévision officielle ouverte pour 2029) ; total ≈ −33,3 Md€ ; borne haute : chiffre du camp pour les +10 % (17) et une seule année d'indexation (1,9 % : −5,0), soit −22,0"))
assert '−33,3' in k['formula']
k['inputs']+=[LVIN("Indexation (programme du 6/11/2026)",CIT_IND,LV_ECO2),{"label":"Prévisions d'inflation (IPCH)","value":"« l'inflation totale atteindrait 2,3 % en 2026, avant de refluer sous la cible de 2 %, pour s'établir à 1,9 % en 2027, puis à 1,6 % en 2028 »","source":"Banque de France, projections macroéconomiques intermédiaires (15/09/2026)","url":BDF0926}]
k['note']+=" Indexation : compensation aux collectivités territoriales = transfert entre administrations, sans effet sur le solde public ; même règle, dans l'autre sens, que les gels de pensions et de prestations comptés chez Attal et Lisnard."
# (b) congé d'accueil de l'enfant, 20 semaines par parent, identique et obligatoire (à la place des congés de maternité, 16 semaines, et de
#     paternité, 25 jours) : même méthode que le congé de naissance de Retailleau (dépense de la Sécurité sociale, indemnisation du droit en vigueur) ;
#     aucun chiffre du camp : calcul ascendant sur les dépenses officielles (Assemblée nationale, rapporteur général de la commission des affaires
#     sociales, 15/10/2025 : 3,2 Md€ d'indemnités de maternité et 0,7 Md€ de paternité et d'accueil du jeune enfant en 2023)
LV_SECU3=LV+'mettre-en-securite-sociale/chapitre3'
AN_IJ='https://questions.assemblee-nationale.fr/dyn/opendata/CRCANR5L17S2026PO420120N002.html'
CIT_CONGE="Remplacer le congé paternité et le congé maternité actuels par un congé d’accueil de l’enfant, identique et obligatoire pour les deux parents, d’une durée de 20 semaines par parent"
cm,cp=round(3.2*4/16,2),round(0.7*(140/25-1),2); cc=round(-(cm+cp),1); assert (cm,cp,cc)==(0.8,3.22,-4.0),(cm,cp,cc)
ADD('melenchon',{"id":"conge_accueil","theme":"social","title":"Congé d'accueil de l'enfant : 20 semaines par parent","proposal":"Remplacer les congés de maternité (16 semaines) et de paternité (25 jours) par un congé d'accueil de l'enfant identique et obligatoire de 20 semaines pour chaque parent.",
  "claimed":"Non chiffré","claimed_md":None,"estimates":[LVEST(CIT_CONGE,LV_SECU3)],"consensus":"isolé","verdict":"faisable","obstacle":"Par la loi de financement de la Sécurité sociale ; indemnisation non précisée (celle du droit en vigueur retenue) ; financement non précisé dans la mesure.",
  "claude":{"id":"conge_accueil","central":cc,"low":cc,"high":cc,"method":"ascendant",
    "formula":"Même méthode que le congé de naissance de Retailleau (dépense de la Sécurité sociale, indemnisation du droit en vigueur), sans chiffre du camp : calcul ascendant sur les dépenses de 2023 (Assemblée nationale) ; maternité, 16 → 20 semaines : 3,2 Md€ × 4/16 = 0,8 ; paternité, 25 jours → 20 semaines (140 jours) : 0,7 Md€ × (140/25 − 1) = 3,22 ; total ≈ −4,0 Md€ (montants de 2023, non projetés, comme les autres fiches)",
    "inputs":[{"label":"Indemnités journalières de maternité et de paternité (2023)","value":"« 3,2 milliards d'euros d'indemnités journalières de maternité » ; « 700 millions d'euros d'indemnités journalières de paternité et d'accueil du jeune enfant »","source":"Assemblée nationale, commission des affaires sociales, compte rendu du 15/10/2025 (rapporteur général)","url":AN_IJ},
      LVIN("Programme du 6/11/2026",CIT_CONGE,LV_SECU3)],
    "note":"Hypothèses : même recours qu'aujourd'hui et même indemnité journalière moyenne ; un congé obligatoire pour les deux parents fait monter le recours des pères (sous-estimation), la maternité déjà plus longue à partir du 3e enfant (26 semaines) joue en sens contraire (surestimation). Congés des agents publics payés par leur employeur : non comptés à part. Aucun chiffrage indépendant publié."}})
# (c) 500 000 places de crèche publiques gratuites : coût public de fonctionnement par place et participation des familles des crèches publiques
#     sans source officielle ouverte le 8/11 (Cnaf, Cour des comptes) : non comptée (registre)
MISS_ADD('melenchon',"service public de la petite enfance : 500 000 places d'accueil ouvertes progressivement et crèches publiques gratuites (programme du 6/11/2026 ; coût public de fonctionnement par place et participation des familles : pas de source officielle ouverte)")
# (d) gratuité réelle de l'éducation publique (cantine, transport, périscolaire, manuels, fournitures), mesure du programme du 6/11 : remplace la fiche
#     « cantine » (la dizaine de milliards du groupe LFI comprend la cantine). Règle des dépenses : médiane des chiffrages indépendants, sinon chiffre du
#     camp ±50 % ; un chiffrage indépendant de la même mesure existe (Institut Montaigne 2022, déjà source de la fiche) : 7,2 Md€ (public), 8,7 avec le
#     privé sous contrat ; le chiffre du camp (« une dizaine de milliards », groupe LFI, 1/09/2026) hors médiane, en borne basse. Verdict de la cantine
#     (écoles des collectivités, S223).
MT22G='https://www.institutmontaigne.org/presidentielle-2022/jean-luc-melenchon/assurer-la-gratuite-de-leducation-publique-et-du-materiel-scolaire/'
LCP0109='https://lcp.fr/actualites/50-milliards-pour-renover-les-ecoles-salaires-en-hausse-de-20-le-plan-de-lfi-pour-l'
m=M('melenchon','cantine'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-3.9,-4.65,-3.6) and m['verdict']=='sous_conditions'
CIT_GRAT="Assurer la gratuité réelle de l’éducation publique, y compris de la cantine, du transport, des activités périscolaires, des manuels et des fournitures"
m.update(title="Gratuité réelle de l'école",proposal="Gratuité de l'éducation publique : cantine, transport scolaire, activités périscolaires, manuels et fournitures.",
         claimed="« Une dizaine de milliards » (groupe LFI, 1/09/2026, cantine comprise) ; cantine : 3,6 Md€ (note LFI du 14/10/2026)",claimed_md=-10.0,
         obstacle="Par la loi de finances ; cantine, transport scolaire et périscolaire organisés par les collectivités (communes, départements, régions) : mise en œuvre avec elles ; financement non précisé dans la mesure.")
m['estimates']+=[{"source":"Institut Montaigne (2022)","year":2022,"value":"Gratuité de l'éducation publique (cantine, transport, manuels, périscolaire, fournitures) : 7,2 Md€ (médiane), 8,7 avec le privé sous contrat ; chiffre de l'équipe de campagne de 2022 : 7,9","low_md":-8.7,"high_md":-6.9,"url":MT22G},
                 {"source":"LCP (1/09/2026), plan d'urgence du groupe LFI pour l'éducation","year":2026,"value":"Gratuité des fournitures et des manuels pour tous, de la cantine, des transports et du périscolaire « prioritairement pour les familles les plus pauvres » : « une dizaine de milliards d'euros », « en cours de chiffrage »","low_md":-10.0,"high_md":-10.0,"url":LCP0109}]
SET('melenchon','cantine',-7.2,-10.0,-6.9,"Règle des dépenses : médiane des chiffrages indépendants de la même mesure, Institut Montaigne (2022, programme de 2022 du candidat) : 7,2 Md€ pour l'enseignement public (fournitures 0,67 ; manuels 0,07 ; cantine 3,86 ; transport 0,33 ; périscolaire 2,24) ; borne haute : 6,9 (estimation du texte pour le seul public) ; chiffre du camp hors médiane, en borne basse : « une dizaine de milliards » (groupe LFI, 1/09/2026, cantine comprise) ; 8,7 avec le privé sous contrat",
    method='médiane',note="Remplace la fiche « cantine » : la gratuité de la cantine (3,6 Md€ selon la note LFI du 14/10) est comprise dans la mesure du programme. Base 2022, non projetée. Écoles, transport scolaire et périscolaire des collectivités : mise en œuvre avec elles (même verdict que les bâtiments scolaires d'Attal).")
k['inputs']=[{"label":"Gratuité de l'éducation publique, par poste (Md€ par an)","value":"Public : fournitures 0,67 ; manuels 0,07 ; cantine 3,86 ; transport 0,33 ; périscolaire 2,24 ; total 7,17 (8,67 avec le privé sous contrat) ; estimation médiane 7,2, haute 8,7","source":"Institut Montaigne (2022)","url":MT22G},
             {"label":"Chiffre du camp","value":"« une dizaine de milliards d'euros » (plan d'urgence du groupe LFI, cantine comprise)","source":"LCP (1/09/2026)","url":LCP0109}]+[i for i in k['inputs'] if i['label']!="Gratuité de la cantine (public)"]
MISS('melenchon',"plan d'urgence du groupe LFI pour l'éducation (1/09/2026) : fournitures et manuels gratuits pour tous, transports et périscolaire gratuits en priorité pour les plus modestes (« une dizaine de milliards » selon le groupe, cantine comprise, chiffrage en cours), AESH","plan d'urgence du groupe LFI pour l'éducation (1/09/2026) : AESH")
# (e) « 100 % Sécu » : frais de gestion publiés par le plan santé (17 c€ par euro cotisé aux complémentaires, 2 c€ à la Sécurité sociale, « près de
#     10 milliards ») : économie sur les primes payées par les ménages aux complémentaires, pas sur la dépense publique : non comptée sur le solde ;
#     frais de gestion de l'Assurance maladie sur les prestations reprises : non ajoutés, comme les soins dentaires de Le Pen (même règle de transfert)
k=M('melenchon','secu100')['claude']; a0="Le camp annonce un financement par les cotisations (transfert des primes des complémentaires) et une économie de frais de gestion : taux non publié, non compté (même règle que les autres financements sans paramètre)."
assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"Le camp annonce un financement par les cotisations (transfert des primes des complémentaires ; taux non publié, non compté, même règle que les autres financements sans paramètre) et une économie de frais de gestion (« sur 1€ cotisé à la complémentaire, 17 centimes partent en frais de gestion », contre 2 centimes à la Sécurité sociale : « près de 10 milliards d'euros », plan santé) : elle porte sur les primes payées par les ménages aux complémentaires, pas sur la dépense publique, et n'est pas comptée sur le solde ; les frais de gestion de l'Assurance maladie sur les prestations reprises ne sont pas ajoutés, comme pour les soins dentaires de Le Pen.")
k['inputs'].append({"label":"Frais de gestion (plan santé)","value":"« sur 1€ cotisé à la complémentaire, 17 centimes partent en frais de gestion et de concurrence […] sur 1€ cotisé à la Sécurité sociale, seuls 2 centimes sont consacrés aux frais de gestion » ; « économiser près de 10 milliards d'euros de frais de gestion »","source":"La France insoumise, plan santé (30/10/2026, modifié le 4/11)","url":PSANTE})
# (f) non comptés, paramètre publié mais sans base officielle ouverte ou opération financière ; DGF : transfert entre administrations
MISS_ADD('melenchon',"garantie d'emploi au SMIC revalorisé pour les chômeurs de longue durée volontaires (nombre de bénéficiaires et employeur non publiés), nationalisations et retours sur privatisations (autoroutes « en revenant sur les hausses de prix passées », aéroports, Française des jeux, ArcelorMittal France, Engie… : rachats = opérations financières ; baisse des péages et indemnités de fin de concession sans paramètre publié), dotation globale de fonctionnement des communes indexée sur l'inflation (transfert entre administrations, sans effet sur le solde public, même règle que la fraction de TVA aux communes de Retailleau), contrats d'études au SMIC dans toutes les formations paramédicales et garantie d'autonomie de 1 337 € pour les étudiants en médecine (plan santé : effectifs concernés et rémunérations déjà versées sans source officielle ouverte), niches nommées par le programme sans coût officiel isolé à ce jour (avantages fiscaux de l'épargne retraite par capitalisation, du mécénat culturel, des LBO, des meublés touristiques et du kérosène : à chiffrer sur les dépenses fiscales officielles), assurance chômage dès le premier jour de travail et indemnisation dès la fin du contrat, abrogation de la loi « France Travail » (coût non publié), permis de conduire gratuit dans le service citoyen (coût moyen officiel d'un permis non ouvert), Sécurité sociale funéraire, statut d'aidant familial rémunéré, maintien à domicile pris en charge par la Sécurité sociale, allocation de soutien familial déconjugalisée et revalorisée, pensions alimentaires défiscalisées, emploi jeune de cinq ans, titularisation des contractuels (montants non publiés), taxe d'habitation progressive (80 % des ménages exonérés), taxe foncière progressive, contribution audiovisuelle progressive et cotisation sociale universelle (barèmes non publiés)")
# (g) simulateur : notes sans montant, même forme que les autres
sm=C['melenchon']['sim']
sm['tous']+=["Taxe d'habitation rétablie selon un barème progressif (revenus et valeur du logement), 80 % des ménages exonérés : barème non publié, non calculé ici.",
             "Première tranche gratuite d'électricité, de chaleur, d'eau et de gaz, abonnement à l'eau supprimé : volumes gratuits non publiés, non calculé ici."]
sm['logement']=(sm.get('logement') or [])+[{"when":["loc"],"t":"Loyers gelés, puis encadrés partout (à la baisse dans les grandes villes) : effet sur votre loyer non chiffré."}]
sm['chomeurs']=_nb(sm['chomeurs']).rstrip('.')+" ; indemnisation dès le premier jour de travail et dès la fin du contrat (programme du 6/11/2026 : règles non publiées, non calculé ici)."
# (3) Glucksmann
# (a) « CSG progressive » : barème publié par le simulateur officiel de la campagne (paramètres du 4/11/2026, au 1/09/2027) : sur le salaire brut annuel,
#     4,9 % jusqu'à 22 404 €, 6,25 % jusqu'à 35 847 €, 8,5 % jusqu'à 44 808 €, 9,2 % au-delà (taux marginaux), la part non déductible restant à 2,8 % :
#     la baisse porte sur la CSG déductible (part imposable 1). Un barème publié par écrit prime sur des points donnés à l'oral (2/11) ; le gain plafonne
#     au-delà du dernier seuil, pour tous les salaires au-dessus. Fiche « héritages » (qui porte la baisse de la CSG) : coût recalculé avec ce barème sur
#     la distribution officielle des salaires du privé en 2025 (Insee Première n° 2132, figure 3 : effectifs en EQTP par tranche de 100 € de salaire net ;
#     brut = net / (1 − 20,84 %), taux de cotisations du simulateur de la campagne) : 23,0 Md€ pour 18,5 millions d'EQTP (le camp annonçait 15 Md€).
GSIM='https://monsalaire.glucks2027.fr/'; GSIM_S="Campagne de R. Glucksmann, simulateur « Mon salaire avec Glucksmann » (paramètres du 4/11/2026)"
IP2132='https://www.insee.fr/fr/statistiques/9087193'
FIG3=[(None,1300,787),(1300,1400,165),(1400,1500,738),(1500,1600,932),(1600,1700,1055),(1700,1800,1168),(1800,1900,1141),(1900,2000,1068),(2000,2100,986),(2100,2200,896),(2200,2300,808),(2300,2400,726),(2400,2500,653),(2500,2600,590),(2600,2700,534),(2700,2800,483),(2800,2900,436),(2900,3000,397),(3000,3100,367),(3100,3200,335),(3200,3300,301),(3300,3400,274),(3400,3500,250),(3500,3600,230),(3600,3700,212),(3700,3800,194),(3800,3900,178),(3900,4000,165),(4000,4100,152),(4100,4200,140),(4200,4300,129),(4300,4400,119),(4400,4500,110),(4500,4600,102),(4600,4700,95),(4700,4800,89),(4800,4900,81),(4900,5000,76),(5000,5100,71),(5100,5200,66),(5200,5300,61),(5300,5400,57),(5400,5500,53),(5500,5600,50),(5600,5700,47),(5700,5800,43),(5800,5900,40),(5900,6000,38),(6000,6100,36),(6100,6200,34),(6200,6300,32),(6300,6400,30),(6400,6500,28),(6500,6600,26),(6600,6700,25),(6700,6800,23),(6800,6900,22),(6900,7000,21),(7000,7100,20),(7100,7200,19),(7200,7300,18),(7300,7400,17),(7400,7500,16),(7500,7600,15),(7600,7700,14),(7700,7800,14),(7800,7900,13),(7900,8000,13),(8000,8100,12),(8100,8200,12),(8200,8300,11),(8300,8400,11),(8400,8500,10),(8500,8600,10),(8600,8700,9),(8700,8800,9),(8800,8900,9),(8900,9000,8),(9000,None,279)]
GBAR={"tranches":[[22404,0.049],[35847,0.0625],[44808,0.085]],"taux":0.092,"cotis":0.2084}
def _gcsg(B):
    t,p=0,0
    for s,r in GBAR['tranches']: t+=max(0,min(B,s)-p)*r; p=s
    return B*GBAR['taux']-(t+max(0,B-p)*GBAR['taux'])
assert round(_gcsg(1e9)/12,1)==118.6
def _mid(a,b): return 1250 if a is None else 9500 if b is None else (a+b)/2  # au-delà de 2 956 € nets (dernier seuil), le gain est plafonné : le centre retenu n'y change rien
gtot=sum(n*1e3*_gcsg(12*_mid(a,b)/(1-GBAR['cotis'])) for a,b,n in FIG3); geq=sum(n for *_,n in FIG3)
gbas=gtot-787e3*_gcsg(12*1250/(1-GBAR['cotis']))
assert geq==18504 and round(gtot/1e9,1)==23.0 and round(gbas/1e9,1)==22.4,(geq,gtot,gbas)
gall=gtot/1e9*SQ['salaries']/(geq*1e3); assert round(gall,1)==33.6
HC=round(11.4-gtot/1e9+0.11*gtot/1e9,1); HL=round(7-gall+0.11*gall,1); HH=round(19-gbas/1e9+0.171*gbas/1e9,1); assert (HC,HL,HH)==(-9.1,-22.9,0.4),(HC,HL,HH)
m=M('glucksmann','heritages'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-2.4,-8.0,2.6)
m['proposal']="Taxer davantage les héritages de plus de 2 M€ pour financer une « CSG progressive » sur les salaires (barème publié le 4/11/2026)."
SET('glucksmann','heritages',HC,HL,HH,"Recette : médiane des chiffrages indépendants 7 ; 9 ; 13,8 ; 19 = 11,4 Md€ (le chiffre du camp n'entre pas dans la médiane). Baisse de la CSG au barème publié par la campagne (4/11/2026 ; sur le salaire brut annuel, 4,9 % jusqu'à 22 404 €, 6,25 % jusqu'à 35 847 €, 8,5 % jusqu'à 44 808 €, 9,2 % au-delà, au lieu de 9,2 %), appliqué à la distribution officielle des salaires du privé en 2025 (Insee : 18,5 millions d'EQTP par tranche de 100 € de salaire net, centre de chaque tranche, 1 250 € pour la tranche sous 1 300 €, gain plafonné pour les salaires au-delà du dernier seuil ; brut = net / (1 − 20,84 %), taux du simulateur de la campagne) : 23,0 Md€ par an, contre 15 annoncés ; moins l'impôt sur le revenu récupéré (règle commune des prélèvements déductibles du revenu imposable : 11,0 % de la part déductible ; la part non déductible restant à 2,8 % dans toutes les tranches, toute la baisse porte sur la CSG déductible) : 23,0 × 11,0 % = 2,5 → 11,4 − 23,0 + 2,5 ≈ −9,1 Md€ ; borne basse −22,9 (recette de 7 Md€ ; même gain moyen par poste appliqué aux 26,97 millions de salariés du privé et du public, Insee : 33,6 Md€, impôt récupéré à 11,0 %) ; borne haute +0,4 (recette de 19 Md€ ; sans la tranche sous 1 300 €, alternants et stagiaires en partie exonérés : 22,4 Md€ ; impôt récupéré au taux de 17,1 %)",
    note="Barème publié par écrit le 4/11/2026 (simulateur de la campagne) : il remplace les deux points donnés le 2/11 (83 € au SMIC, 100 € au salaire médian). La baisse plafonne à environ 119 € par mois pour tous les salaires au-delà de 44 808 € bruts par an : 23,0 Md€ pour les seuls salariés du privé, au-delà des 15 Md€ annoncés, que la recette des héritages ne couvre pas. Agents publics : distribution de leurs salaires non ouverte, comptés seulement dans la borne basse. Financement publié par la campagne (même page) : taux marginaux plus élevés sur les héritages de plus de 2 M€, pacte Dutreil rendu dégressif, imposition des plus-values latentes transmises au décès ; taux non publiés. La taxe Zucman n'y figure pas (toujours hors total). Entrée en vigueur au 1/09/2027 : entière en 2030.")
k['inputs']+=[{"label":"Barème de la « CSG progressive » (au 1/09/2027)","value":"tranches annuelles de salaire brut : jusqu'à 22 404 € : 4,9 % (2,1 % déductible) ; de 22 404 à 35 847 € : 6,25 % (3,45 %) ; de 35 847 à 44 808 € : 8,5 % (5,7 %) ; au-delà : 9,2 % (6,4 %) ; « La baisse de CSG plafonne autour de 119 € par mois »","source":GSIM_S,"url":GSIM},
              {"label":"Financement (même page)","value":"taux marginaux plus élevés sur les héritages de plus de 2 M€ ; « Réforme du pacte Dutreil pour abolir son usage comme instrument d'optimisation fiscale et le rendre dégressif » ; « Imposition des plus-values latentes transmises par héritage, aujourd'hui effacées au décès »","source":GSIM_S,"url":GSIM},
              {"label":"Distribution des salaires du privé (2025)","value":"18,5 millions d'EQTP ; salaire net médian 2 238 €, D1 1 519 €, D9 4 441 € ; effectifs par tranche de 100 € (figure 3)","source":"Insee Première n° 2132, « Les salaires dans le secteur privé en 2025 » (22/10/2026)","url":IP2132}]
# (b) SMIC à 1 700 € net « CSG réformée comprise » (même page) : SMIC brut d'environ 2 040 € (2 039,7 € avec la formule de la campagne), +9,25 % au lieu
#     de +15,0 % ; même calcul que la fiche et que Mélenchon (proportionnalité au chiffrage de l'Institut Montaigne, mêmes écarts relatifs pour les bornes)
m=M('glucksmann','smic'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(-21.6,-23.9,-19.4)
sb=round((2039.7/1867.02-1)*100,2); sc=round(-19*sb/13.2,1); assert (sb,sc)==(9.25,-13.3),(sb,sc)
m['proposal']="Porter le SMIC à 1 700 € net par mois au 1/09/2027, baisse de la CSG comprise (SMIC brut d'environ 2 040 €) ; conférence salariale."
m['claimed']="Non chiffré par le camp ; SMIC brut d'environ 2 040 € (simulateur de la campagne, 4/11/2026)"
SET('glucksmann','smic',sc,round(sc*23.9/21.6,1),round(sc*19.4/21.6,1),"Base SMIC juin 2026 : 1 867,02 € brut (1 477,93 € net) ; 1 700 € net « CSG réformée comprise » = 2 039,7 € brut (formule de la campagne), soit +9,25 % de salaire brut ; Montaigne ≈ 19 Md€ pour +13,2 % → 19 × 9,25/13,2 ≈ −13,3 Md€ (même calcul que Mélenchon, 1 700 € net sans baisse de CSG : +15,0 %) ; bornes dans les mêmes proportions que Mélenchon",
    note="La part de la hausse du SMIC net qui vient de la baisse de la CSG est comptée dans la fiche « héritages » (barème de la CSG progressive) : elle n'est pas comptée deux fois. Entrée en vigueur au 1/09/2027 : entière en 2030.")
k['inputs'].append({"label":"SMIC visé","value":"« Pour un emploi à temps plein non-cadre, cela correspond à un SMIC brut d'environ 2 040 € par mois […] La cible de 1 700 € comprend déjà le bénéfice de la CSG réformée : il ne faut pas l'y ajouter une seconde fois. »","source":GSIM_S,"url":GSIM})
# (c) simulateur : barème appliqué (gain = CSG actuelle − CSG du barème sur le brut annuel), plafonné au-delà du dernier seuil ; part imposable 1 ;
#     SMIC à 1 700 € « CSG comprise » : la hausse du SMIC et la baisse de la CSG ne s'additionnent pas (le plus grand des deux, même règle que le socle de Lisnard)
sg=C['glucksmann']['sim']; assert sg['salaire_net']['points']==[[1477.93,83],[2238,100]]
sg['salaire_net']={"bareme":GBAR,"public":"salariés","imposable":1,
  "note":"« CSG progressive » au 1/09/2027 (barème publié par la campagne le 4/11/2026, sur le salaire brut annuel : 4,9 % jusqu'à 22 404 €, 6,25 % jusqu'à 35 847 €, 8,5 % jusqu'à 44 808 €, 9,2 % au-delà) ; salaire brut déduit du net avec le taux de cotisations du simulateur de la campagne (20,84 %) ; gain plafonné à environ 119 €/mois au-delà du dernier seuil (notre calcul)"}
sg['smic_csg_comprise']="le SMIC à 1 700 € net comprend la baisse de la CSG (campagne, 4/11/2026)"
# (4) Philippe : droits d'inscription des étudiants extra-européens « appliqués réellement » : montant non publié, « non comptée », comme Le Pen et
#     Zemmour (Retailleau garde sa fiche existante ; écart au registre) ; plan munitions de 700 000 obus par an : aucun coût unitaire officiel ouvert,
#     reste non compté avec le paramètre ; simulateur : note « retraités actuels » sans source remplacée par la phrase du site
PHSUR='https://www.edouardphilippe.fr/priorites/pour-une-france-plus-sure'
MISS('philippe',"défense hors réservistes et volontaires, ","défense hors réservistes et volontaires (dont un plan munitions pour passer de 100 000 à 700 000 obus par an : aucun coût unitaire officiel ouvert, objectif de production sans part de l'État publiée), ")
MISS_ADD('philippe',"hausse des droits d'inscription des étudiants extra-européens « appliquée réellement » et preuve de ressources obligatoire (montant des droits non publié ; même lecture que Le Pen et Zemmour)")
sph=C['philippe']['sim']; assert sph['retraites_actuels'].startswith("Économies sur les retraités")
sph['retraites_actuels']="« Sans hausse des cotisations ni baisse générale des pensions » (site du candidat) : aucune mesure publiée sur les pensions en cours ; âge de départ porté progressivement à 65 ans."
# (5) Lisnard
# (a) « flat tax universelle à 25 % » (Le Figaro, 7/11) : taux écrit par le journal, absent de la citation de Nouvelle Énergie et d'un document du parti
#     ouvert le 8/11 : reste « non comptée » avec le paramètre (registre) ; (b) « 2 à 3 Md€ dès la première année » : objectif de la baisse des prestations
#     non contributives des étrangers (compte rendu du parti, 28/10), pas du gel des pensions ; (c) suspension des certificats d'économies d'énergie pendant
#     six mois : demande au Gouvernement en place (règle S134), pas une proposition de programme ; (d) règle d'or sur le fonctionnement : même traitement
#     que les quatre fiches « règle d'or » (S166) ; page de programme du parti, vers laquelle renvoie le site du candidat (S197) ; forme juridique non publiée :
#     une règle d'équilibre peut être fixée par une loi organique (Conseil constitutionnel, 2012-653 DC) : « faisable » ; (e) France 2 privatisée : cession
#     (opération financière), effet annuel non publié : non comptée, comme l'audiovisuel de Retailleau et de Zemmour
MISS('lisnard',"revenus fonciers au régime du prélèvement forfaitaire unique (taux et niches supprimées en contrepartie non publiés), ","« flat tax universelle » sur tous les revenus du capital, revenus fonciers compris (taux de 25 % rapporté par Le Figaro le 7/11/2026, sans citation du candidat ni document du parti qui le donne ; niches supprimées en contrepartie non publiées), ")
MISS_ADD('lisnard',"privatisation de France 2 et réorganisation de l'audiovisuel public (cession : opération financière ; effet annuel non publié, même lecture que l'audiovisuel de Retailleau et de Zemmour), projets d'énergies renouvelables ramenés au droit commun (effet sur les charges de service public de l'énergie non publié)")
NE2810='https://www.unenouvelleenergie.fr/david-lisnard-sur-cnews-et-europe-1-je-ne-suis-pas-candidat-pour-un-poste-je-viens-pour-redresser-le-pays/'
m=M('lisnard','gel_pensions'); assert _nb(m['claimed']).startswith("2 à 3 Md€ la première année avec d'autres prestations")
m['claimed']="Non chiffré (« Ne pas revaloriser, à titre d'exemple, les pensions de retraite supérieures à 2 200 euros », compte rendu du parti, 28/10/2026)"
m['claude']['inputs'].append({"label":"Compte rendu du 27/10/2026","value":"« Ne pas revaloriser, à titre d'exemple, les pensions de retraite supérieures à 2 200 euros » (sans montant)","source":"Nouvelle Énergie (28/10/2026)","url":NE2810})
m=M('lisnard','aides5'); assert _nb(m['claimed'])=="8 Md€/an (discours de La Gagne, 29/08/2026)"
m['claimed']="8 Md€/an (discours de La Gagne, 29/08/2026) ; « 2 à 3 milliards d'euros d'économies dès la première année » (27/10/2026)"
m['estimates'].append({"source":"Nouvelle Énergie, compte rendu d'« Objectif Élysée 2027 » (28/10/2026)","year":2026,"value":"« Réduire les prestations non contributives versées à des ressortissants étrangers », « pour un objectif annoncé de 2 à 3 milliards d'euros d'économies dès la première année »","low_md":2,"high_md":3,"url":NE2810})
NEDEST='https://www.unenouvelleenergie.fr/notre-programme/etre-maitre-de-notre-destin/'
CC653='https://www.conseil-constitutionnel.fr/decision/2012/2012653DC.htm'
ADD('lisnard',{"id":"regle_or","theme":"institutions","title":"Règle d'or sur le fonctionnement","proposal":"Règle institutionnelle de limitation des déficits publics, appliquée aux dépenses de fonctionnement de l'État mais pas à l'investissement.",
  "claimed":"Non chiffré","claimed_md":None,
  "estimates":[],
  "consensus":"isolé","verdict":"faisable","obstacle":"Par une loi organique (forme juridique non publiée) : une règle d'équilibre des finances publiques peut être fixée par des dispositions organiques, sans révision de la Constitution (Conseil constitutionnel, décision n° 2012-653 DC).",
  "claude":{"id":"regle_or","central":0,"low":0,"high":0,"method":"ascendant","formula":"Règle de procédure, sans effet direct sur le solde (même formule que les règles d'or de Le Pen, Philippe, Retailleau et Attal)",
    "inputs":[{"label":"Règle proposée","value":"« une règle institutionnelle de limitation des déficits publics » ; elle « s'appliquerait aux dépenses de fonctionnement mais pas à l'investissement » (page de programme sans date, vers laquelle renvoie le site du candidat)","source":"Nouvelle Énergie, programme","url":NEDEST},
      {"label":"Voie juridique","value":"le législateur organique peut encadrer les lois de finances et de financement de la Sécurité sociale pour donner effet à une règle d'équilibre ; dans ce cas, « l'autorisation de ratifier le traité ne devra pas être précédée d'une révision de la Constitution » (cons. 24 et 28)","source":"Conseil constitutionnel, décision n° 2012-653 DC du 9/08/2012","url":CC653}],
    "note":"L'effet dépend des mesures prises pour la respecter. Les règles d'or de Le Pen, Philippe, Retailleau et Attal sont inscrites dans la Constitution par leurs auteurs (« Exige une révision ») ; celle-ci n'a pas de forme publiée.","nc":True}})
# (6) Attal : 100 000 postes « dans l'État et les collectivités » (page de mesure du 3/07/2026) : proposition et borne basse corrigées (sorties des deux
#     versants : ≈ 800 000 agents de l'État hors ministères épargnés + 2 039 400 agents territoriaux, Insee, fin 2024), valeur centrale inchangée ;
#     borne basse plafonnée à la valeur centrale (règle commune des plans de postes)
ATT100='https://attalpresident.fr/programme/mesures/cent-mille-postes-en-moins'
INS_FP='https://www.insee.fr/fr/statistiques/2493501'
m=M('attal','fonctionnaires'); k=m['claude']; assert (k['central'],k['low'],k['high'])==(2.2,0.7,3.1)
vis=(800000+2039400)/5878200; lo=min(2.2,round(168000*vis*30.8e3/1e9,1)); assert round(vis,3)==0.483 and lo==2.2
m['proposal']="Supprimer 100 000 postes dans l'État et les collectivités par départs volontaires avec prime et non-remplacements, hors Éducation nationale, Armées, Justice et Intérieur ; supprimer un échelon de collectivité."
m['obstacle']="Non-remplacement de départs et départs volontaires indemnisés, sans licenciement possible : 100 000 postes sur ≈ 2,8 millions d'agents de l'État hors ministères épargnés et des collectivités ; "+COLL+"."
SET('attal','fonctionnaires',2.2,lo,3.1,POST+" ; 100 000 postes × 70 % × 30,8 k€ ≈ +2,2 Md€. "+BPOST+", rapporté aux agents visés (≈ 800 000 agents de l'État hors ministères épargnés et 2 039 400 agents territoriaux, sur 5 878 200 : 48,3 %) : 168 000 × 48,3 % ≈ 81 200 postes × 30,8 k€ ≈ +2,5, plafonné à la valeur centrale : +2,2 ; haute, plan entièrement réalisé en 2030 : 100 000 × 30,8 k€ ≈ +3,1")
k['inputs']+=[{"label":"Champ de la mesure","value":"« supprimer 100 000 postes dans l'État et les collectivités, sans aucun licenciement : la baisse passe par un plan de départs volontaires accompagné d'une prime de départ, combiné au non-remplacement d'une partie des fonctionnaires qui partent à la retraite »","source":"attalpresident.fr (3/07/2026)","url":ATT100},
              {"label":"Effectifs par versant (31/12/2024)","value":"État 2 589,0 ; territoriale 2 039,4 ; hospitalière 1 249,9 ; ensemble 5 878,2 milliers","source":"Insee, effectifs de la fonction publique par versant (10/02/2026)","url":INS_FP}]
MISS_ADD('attal',"pensions alimentaires reçues pour les enfants sorties du revenu imposable (coût non publié), 3 000 magistrats et greffiers de plus (règle des recrutements publics : 3 000 × 61,6 k€ × 70 % ≈ 0,13 Md€, sous 1 Md€), suppression d'un échelon de collectivité territoriale (échelon et économie non publiés ; comptée par le camp avec les 100 000 postes)")
k=M('attal','ia')['claude']; a0="Indicatif : de −1,7 à −7,1 Md€ en 2030 (100 Md€ publics d'ici 2040 : montée en charge linéaire sur 14 ans ≈ −3,3, flux moyen −7,1)"; assert k['note'].startswith(a0)
k['note']=k['note'].replace(a0,"Indicatif : de −1,7 à −10,0 Md€ en 2030 (100 Md€ publics d'ici 2040 selon l'AFP du 28/10/2026 : montée en charge linéaire sur 14 ans ≈ −3,3, flux moyen −7,1 ; « d'ici dix ans » selon la page de mesure du site, 19/06/2026 : ≈ −6,4 et −10,0)")
k['inputs'].append({"label":"Horizon (page de mesure)","value":"« Deux cents milliards d'euros pour l'intelligence artificielle et l'innovation d'ici dix ans, à parts égales entre financement public et privé. »","source":"attalpresident.fr (19/06/2026)","url":"https://attalpresident.fr/programme/mesures/plan-france-2040"})
# (7) Retailleau
# (a) revenu familial : dispositifs supprimés nommés (allocations familiales, majoration pour âge, complément familial, quotient familial : 41 Md€
#     selon le camp) ; doublement au 3e enfant ≈ 1,5 Md€ selon le camp ; fiche complétée, toujours non chiffrable (calcul sur les lignes officielles au
#     registre) ; verdict inchangé (aides réservées)
RF='https://www.avecretailleau.fr/projet/mesure/verser-240-euros-par-mois-par-enfant-mineur'
m=M('retailleau','revenu_familial'); k=m['claude']
m['proposal']="Revenu familial de 240 €/mois par enfant mineur dès le premier, doublé au troisième, versé par l'administration fiscale, à la place des allocations familiales, de leur majoration pour âge, du complément familial et du quotient familial ; 5 ans de résidence et de travail exigés des familles étrangères."
m['claimed']="Coût 40,3 Md€ hors doublement au 3e enfant (≈ 1,5 Md€), dispositifs supprimés 41 Md€ (site du candidat)"
REP('retailleau','revenu_familial','formula',"Non chiffrable : liste des 12 aides remplacées non publiée (seules les allocations familiales sont citées ; PAJE, ASF, APL et AEEH conservées)",
    "Non chiffrable à ce jour : dispositifs supprimés nommés par le site (allocations familiales, majoration pour âge, complément familial, quotient familial : 41 Md€ selon le camp), sans coût officiel ouvert pour chacun le 8/11 (aides des moins de 3 ans, parents seuls, logement et handicap conservées)")
a0="non vérifiable sans la liste des 12 aides remplacées."; assert k['note'].count(a0)==1
k['note']=k['note'].replace(a0,"le site chiffre lui-même le doublement à environ 1,5 Md€, sans dire s'il vaut pour le seul 3e enfant ; dispositifs supprimés nommés (allocations familiales, majoration pour âge, complément familial, quotient familial), dont la somme officielle reste à établir.")
k['inputs'].append({"label":"Dispositifs supprimés (site du candidat, 11/09/2026)","value":"« Les dispositifs supprimés, allocations familiales, majoration pour âge, complément familial et quotient familial, représentent 41 milliards d'euros, pour un coût du Revenu familial de 40,3 milliards hors bonification du troisième enfant. »","source":"avecretailleau.fr, mesure 07.01","url":RF})
srt=C['retailleau']['sim']; srt['famille']=_nb(srt['famille']); assert srt['famille'].startswith("« Revenu familial » de 240 € par enfant dès le 1er enfant, qui remplace 12 aides familiales")
srt['famille']=srt['famille'].replace("qui remplace 12 aides familiales","qui remplace les allocations familiales, leur majoration pour âge, le complément familial et le quotient familial (impôt sur le revenu)")
# (b) RIA : barème publié (300 € sans activité, 550 € dès 15 heures de formation ou de recherche d'emploi, 550 € − 30 % du salaire en emploi, nul à
#     1 833 €) : appliqué au profil « minima » (15 heures d'activité supposées, condition du programme) à la place de la baisse uniforme de 30 %
RIA='https://www.avecretailleau.fr/projet/mesure/faire-gagner-plus-a-ceux-qui-reprennent-un-emploi'
assert srt['baisse_minima']['pct']==30
srt.pop('baisse_minima')
srt['ria']={"sans":300,"activite":550,"taux":0.3,"fin":1833,
  "note":"RSA, prime d'activité et ASS remplacés par le revenu d'incitation à l'activité (RIA) : 300 €/mois sans activité, 550 € dès 15 heures de formation ou de recherche d'emploi (retenu ici), quelle que soit la famille (site du candidat)",
  "bas":"Revenu d'incitation à l'activité : en emploi, 550 € moins 30 % du salaire, nul à 1 833 € de revenus d'activité ; votre allocation actuelle est sous 550 € : le montant dépend de vos revenus d'activité, non calculé ici."}
srt['minima_sociaux']="RSA, prime d'activité et ASS remplacés par le revenu d'incitation à l'activité : 300 € sans activité, 550 € avec 15 h de formation ou de recherche d'emploi, 550 € moins 30 % du salaire en emploi (nul à 1 833 €) ; total des aides non contributives plafonné à 70 % du SMIC net par adulte, hors handicap, dépendance et vieillesse."
m=M('retailleau','travail'); m['claude'].setdefault('inputs',[]).append({"label":"Barème du revenu d'incitation à l'activité","value":"« Sans activité ni revenu : 300 euros par mois, complétés par 250 euros dès quinze heures de formation ou de recherche d'emploi. Dès la reprise d'un emploi, l'allocation devient un complément diminué de 30 % du salaire. […] L'allocation s'annule au-delà de 1 833 euros de revenus d'activité mensuels. »","source":"avecretailleau.fr, mesure 03.03 (11/09/2026)","url":RIA})
# (c) plafond de 70 % du SMIC : handicap, dépendance et vieillesse exclus (site) : l'AAH n'est pas concernée ; coquille de l'exemple (1 865 €)
PLAF70='https://www.avecretailleau.fr/projet/mesure/plafonner-les-aides-sociales-a-70-du-smic'
srt['aah_nc']="Total des aides non contributives plafonné à 70 % du SMIC net « hors handicap, dépendance et vieillesse » (site du candidat) : l'AAH n'est pas concernée."
srt['plafond_aides']['famille']=_nb(srt['plafond_aides']['famille']); a0="de 2 375 à 1 685 €"; assert srt['plafond_aides']['famille'].count(a0)==1; srt['plafond_aides']['famille']=srt['plafond_aides']['famille'].replace(a0,"de 2 375 à 1 865 €")
# (d) intérêts d'emprunt : réduction d'impôt de 50 % (1 enfant mineur), 75 % (2), 100 % (3 et plus) des intérêts de la résidence principale, plafonnée à
#     400 € + 400 € par enfant mineur : simulateur (plafond selon l'impôt du foyer, montant selon les intérêts : non ajouté au total) ; fiche : nombre de
#     ménages accédants avec enfants et intérêts versés sans source officielle ouverte : « non comptée » avec le paramètre
INT='https://www.avecretailleau.fr/projet/mesure/baisser-le-cout-du-credit-immobilier-des-familles'
n0=len(srt['logement']); srt['logement']=[x for x in srt['logement'] if 'Intérêts d' not in x['t']]; assert len(srt['logement'])==n0-1
srt['interets_emprunt']={"base":400,"par_enfant":400,"taux":{"1":50,"2":75,"3":100},"note":"Intérêts d'emprunt de la résidence principale : réduction d'impôt de 50 % (un enfant mineur), 75 % (deux) ou 100 % (trois et plus) des intérêts, plafonnée à 400 € plus 400 € par enfant mineur et par an (site du candidat)"}
MISS('retailleau',"intérêts d'emprunt déductibles, ","réduction d'impôt sur les intérêts d'emprunt de la résidence principale (50 à 100 % des intérêts selon le nombre d'enfants, plafonnée à 400 € plus 400 € par enfant ; nombre de ménages accédants concernés et intérêts versés : pas de source officielle ouverte), ")
# (e) gain de salaire : second point publié (1 560 € net → +42,50 €/mois), interpolation, au-delà au prorata (« dès le premier euro »)
RET14='https://www.avecretailleau.fr/projet/mesure/donner-a-chaque-francais-un-capital-pour-sa-retraite'
sn=srt['salaire_net']; assert sn['points']==[[2238,41.7]] and sn['au_dela_prorata']
sn['points']=[[1560,42.5],[2238,41.7]]
a0="soit 41,7 €/mois au salaire médian (2 238 € net, Insee ; 2 115 € selon le site) ; au prorata du salaire en dessous comme au-dessus"; assert sn['note'].count(a0)==1
sn['note']=sn['note'].replace(a0,"soit 41,7 €/mois au salaire médian (2 238 € net, Insee ; 2 115 € selon le site) ; 42,50 €/mois à 1 560 € net (exemple du site, après 10 € versés sur le compte retraite du salarié) ; entre les deux, interpolation ; au prorata du salaire en dessous de 1 560 € comme au-dessus de 2 238 €")
M('retailleau','menages')['claude']['inputs'].append({"label":"Second exemple publié","value":"« Son salaire net passe de 1 560 à 1 602,50 euros. Sur l'année, il gagne 630 euros, dont 510 euros de salaire net et 120 euros d'épargne retraite. »","source":"avecretailleau.fr, mesure 14.06 (15/10/2026)","url":RET14})
# (f) pré-apprentissage obligatoire pour les décrocheurs : coût publié (≈ 2,2 Md€ au plus), sans chiffrage indépendant : chiffre du camp ±50 % (même règle
#     que la demi-part des veufs de Le Pen) ; financement annoncé (recentrage des aides aux moins de 25 ans, 5 Md€) : économie sans chiffrage indépendant,
#     non comptée ; capacités d'accueil (internats d'insertion) à bâtir : « sous conditions », comme les services obligatoires des jeunes
PREAP='https://www.avecretailleau.fr/projet/mesure/ne-laisser-aucun-jeune-hors-radar'
CIT_PREAP="Le revenu d'engagement coûte au plus 0,8 milliard d'euros, le sas de pré-apprentissage 0,6, la prime à l'embauche de 7 000 euros versée à la sortie du parcours 0,8 au maximum."
ADD('retailleau',{"id":"pre_apprentissage","theme":"social","title":"Pré-apprentissage obligatoire des décrocheurs","proposal":"Pré-apprentissage obligatoire de 6 à 12 mois pour les jeunes décrocheurs, avec un revenu d'engagement et de formation de 500 € conditionné à l'assiduité, des internats d'insertion et une prime à l'embauche de 7 000 € à la sortie.",
  "claimed":"2,2 Md€ au plus (0,8 + 0,6 + 0,8), financés par le recentrage des aides aux moins de 25 ans (5 Md€)","claimed_md":-2.2,
  "estimates":[{"source":"avecretailleau.fr, mesure 04.08 (24/09/2026)","year":2026,"value":"« "+CIT_PREAP+" »","low_md":-2.2,"high_md":-2.2,"url":PREAP}],
  "consensus":"isolé","verdict":"sous_conditions","obstacle":"Par la loi ; places de pré-apprentissage et internats d'insertion à bâtir pour les jeunes décrocheurs ; financement annoncé par d'autres économies (aides aux moins de 25 ans), non chiffré indépendamment.",
  "claude":{"id":"pre_apprentissage","central":-2.2,"low":-3.3,"high":-1.1,"method":"camp",
    "formula":"Coût publié par le camp : revenu d'engagement 0,8 + sas de pré-apprentissage 0,6 + prime à l'embauche 0,8 = 2,2 Md€ au plus ; aucun chiffrage indépendant : chiffre du camp, fourchette ±50 % (même règle que la demi-part des veufs de Le Pen)",
    "inputs":[{"label":"Coût publié","value":"« "+CIT_PREAP+" »","source":"avecretailleau.fr, mesure 04.08 (24/09/2026)","url":PREAP}],
    "note":"Financement annoncé : « le recentrage des aides versées aux moins de 25 ans, 5 milliards d'euros » : économie sans chiffrage indépendant ni paramètre suffisant, non comptée (liste des mesures non comptées)."}})
MISS_ADD('retailleau',"recentrage des aides versées aux moins de 25 ans (5 Md€ selon le camp, financement du pré-apprentissage), apprentissage : fin des aides et des prises en charge dans le supérieur tertiaire (4 Md€ dont 2,6 réaffectés) et financement selon les résultats (2 à 3 Md€), capitalisation (cotisation de 1 % du salaire sous le plafond de la Sécurité sociale, 6 Md€ en 2032 selon le camp, gérée par les partenaires sociaux ; cotisation additionnelle de la fonction publique sur les primes doublée), épargne retraite (déduction portée à 50 000 € par an, crédit d'impôt de 30 % pour les non-imposables, rente défiscalisée à 25 %), lignes de moins de 1 Md€ du logement social (exonération d'impôt sur les sociétés des bailleurs sociaux supprimée, 350 M€ redistribués ; APL des étudiants étrangers hors UE non boursiers 200 M€ et des étudiants des familles aisées 200 à 300 M€), garde d'enfants (plafond du crédit d'impôt famille supprimé, exonération de l'aide de l'employeur portée à 7 000 € : 0,8 Md€ selon le camp, sous 1 Md€)")
srt['jeunes']=_nb(srt['jeunes']).rstrip('.')+" ; pré-apprentissage obligatoire de 6 à 12 mois pour les décrocheurs, avec 500 € de revenu d'engagement conditionné à l'assiduité."
k=M('retailleau','retraites')['claude']
k['note']+=" Volet retraites du 14-15/10/2026 : carrières longues remplacées par une enveloppe confiée aux branches, taux plein dès 63 ans et plus de cotisations retraite ni chômage pour une carrière complète (43 ans) avant 63 ans, surcote de 5 % par année après 65 ans, écart avec l'ancien calcul plafonné à 3 % en 2028, 6 % en 2029 et 12 % en 2030 : sans chiffrage, la valeur commune s'applique."
# (8) Zemmour : référendum sur l'immigration redemandé en 2026 (BFMTV, 3/09) : mention « non reconfirmé » retirée, voie selon la règle (même chemin que
#     les référendums sur l'immigration de Le Pen et de Retailleau) ; verdict inchangé ; plan de 140 Md€ : lignes CESE et Ceser, presse, syndicats (S148)
BFM0309='https://www.bfmtv.com/politique/video-en-visite-a-la-foire-agricole-de-chalons-en-champagne-eric-zemmour-president-du-parti-reconquete-souhaite-un-referendum-sur-l-immigration_VN-202609030636.html'
m=M('zemmour','cedh'); assert m['proposal']=="Supprimer le regroupement familial ; référendum sur l'immigration (2022, non reconfirmé)." and m['verdict']=='bloque'
m['proposal']="Supprimer le regroupement familial ; référendum sur l'immigration (redemandé en 2026)."
m['obstacle']=m['obstacle'].rstrip('.')+" ; référendum sur l'immigration : hors du champ de l'article 11 en l'état, révision de la Constitution par l'article 89 (même chemin que Le Pen et Retailleau)."
m['estimates'].append({"source":"BFMTV (3/09/2026)","year":2026,"value":"« En visite à la foire agricole de Châlons-en-Champagne, Éric Zemmour, Président du parti Reconquête, souhaite un référendum sur l'immigration »","low_md":None,"high_md":None,"url":BFM0309})
MISS('zemmour',"associations 1 à 2), ","associations 1 à 2, presse 0,2, syndicats 0,1, CESE et Ceser 0,07), ")
D['asof']='8 novembre 2026'

# --- review 46 : revue du 11/11 (11/11/2026) ; registre S003, S006, S007, S074, S207, S211 (résolus ou mis à jour), S005, S063, S118, S138, S202, S205, S208, S251, S274 et suivants
# Décisions du 11/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 8 au 11/11, chaque source ouverte le 11/11).
# (1) Zemmour, candidat déclaré au 20 h de TF1 le 10/11. Son site de campagne (ericzemmour.fr, « Nos priorités pour les Français ») porte
#     « 10 % de hausse de revenus pour tous les actifs avec la suppression de la CSG, 40 centimes de baisse de taxes sur les carburants, la fin
#     des droits de succession et de l'impôt sur la fortune ». Page sans date ; règle de reconfirmation (une page sans date du site de campagne,
#     ouvert pour cette élection, reconfirme) ; de plus son contenu diffère du programme de 2022 (CSG baissée jusqu'à 2 000 € net, pas supprimée) :
#     elle est de 2026. CSG et successions quittent « à confirmer » et entrent dans le total ; impôts de production et quotient familial, absents
#     de la page, restent « à confirmer ». Fin de l'IFI : fiche, même base que les droits de succession (Voies et moyens, recettes exécutées en
#     2024), baisse d'impôt sans calendrier entière en 2030. Carburants : le paramètre le plus récent (40 c, lus par litre et TVA comprise,
#     l'unité n'étant pas écrite) remplace la baisse d'un tiers, même base de calcul que la fiche et que la TICPE de Le Pen. Chômeurs étrangers :
#     « les chômeurs étrangers de plus de six mois » (citation du JT de TF1 du 10/11 dans la dépêche de l'AFP), source la plus récente, à la place
#     d'« un an » (BFMTV, 17/09) : chiffrage indépendant de cette version (Institut Montaigne, six mois : +1,8 Md€, 0,9 à 2,4) ; l'Insee ne publie
#     pas de série des chômeurs étrangers par ancienneté du chômage (registre).
# (2) Glucksmann, livret « Révolution écologique, les premiers 100 jours » (glucks2027.fr, 9/11/2026, lu en entier) : 200 Md€ d'argent public sur
#     le quinquennat, règle des montants cumulés sur cinq ans (flux 2030 = 3,5/15), parts qui ont leur propre fiche retirées ; dépense sans
#     chiffrage indépendant = chiffre du camp ±50 %. Sécurité civile : 1 Md€ (une enveloppe vaut son montant, supposée annuelle, même règle que le
#     plan d'un milliard de Mélenchon). Chèque énergie « exceptionnel » : versement ponctuel, aucun effet en 2030. Contribution exceptionnelle
#     (5 % des patrimoines de plus de 100 M€, une seule année) : recette ponctuelle, non comptée en 2030. Leasing social : « 1 million de voitures
#     électriques sur 5 ans » : l'échéance supposée est désormais publiée (coût unitaire toujours non publié : chiffre du camp).
# (3) Mélenchon, « état d'urgence sociale » : notes ; voie juridique inchangée (l'âge légal est fixé par la loi). (4) Le Pen et Lisnard : première
#     partie du PLF 2027 rejetée par l'Assemblée le 4/11 (scrutin n° 9759), le Sénat examine le projet initial : notes. (5) Simulateur : même
#     paramètre que les fiches (CSG et carburants de Zemmour ; chèque énergie et leasing de Glucksmann).
PRIO = 'https://www.ericzemmour.fr/priorites'; PRIO_S = "Site de campagne d'Éric Zemmour, « Nos priorités pour les Français »"
CIT_PRIO = "10 % de hausse de revenus pour tous les actifs avec la suppression de la CSG, 40 centimes de baisse de taxes sur les carburants, la fin des droits de succession et de l’impôt sur la fortune."
def PRIO_E(val, lo=None, hi=None): return {"source": PRIO_S, "year": 2026, "value": val, "low_md": lo, "high_md": hi, "url": PRIO}
PRIO_IN = {"label": "Priorité n° 4 du site de campagne (« Dépenser moins pour taxer moins »), page sans date lue le 11/11/2026, après la déclaration de candidature du 10/11", "value": "« " + CIT_PRIO + " »", "source": PRIO_S, "url": PRIO}
REPRISE = "Reprise par le candidat sur son site de campagne (page « Nos priorités pour les Français », sans date, lue le 11/11/2026, après sa déclaration de candidature du 10/11 ; contenu différent de son programme de 2022) : comptée."
# (1a) CSG : reprise par le candidat, comptée ; chiffrage inchangé (−101,4)
m = M('zemmour', 'csg'); k = m['claude']; assert m.get('a_confirmer') and (k['central'], k['low'], k['high']) == (-101.4, -110.4, -76.4)
m.pop('a_confirmer')
m.update(proposal="Supprimer la CSG sur les revenus d'activité (9,2 %) des salariés, des fonctionnaires et des indépendants : « 10 % de hausse de revenus pour tous les actifs » (site du candidat) ; proposée aussi par Sarah Knafo (livre, 2026). En 2022, le candidat proposait 9,2 % → 2,5 % jusqu'à 2 000 € net.",
         claimed="Non chiffré par le candidat ; 87,5 Md€ de recettes sociales selon le livre de S. Knafo (Le Diplomate), financés par le plan de 140 Md€ d'économies selon elle", claimed_md=None)
m['estimates'].append(PRIO_E("« 10 % de hausse de revenus pour tous les actifs avec la suppression de la CSG »"))
k['inputs'].append(PRIO_IN)
a0 = "Hors total : proposée en 2026 par Sarah Knafo, non reprise par le candidat."; assert k['note'].startswith(a0)
k['note'] = REPRISE + " Assiette : les revenus d'activité (« tous les actifs »), comme le plan de S. Knafo (« CSG d'activité »)." + k['note'][len(a0):]
# (1b) droits de succession : repris, comptés ; base inchangée (16,0 Md€ exécutés en 2024)
m = M('zemmour', 'succession'); k = m['claude']; assert m.get('a_confirmer') and (k['central'], k['low'], k['high']) == (-16.0, -20.9, -16.0)
m.pop('a_confirmer')
m['proposal'] = "Abolir les droits de succession (« la fin des droits de succession », site du candidat) ; proposée aussi par Sarah Knafo (livre, 2026) ; en 2022, abattements de 200 000 € et exonération des entreprises familiales."
m['estimates'].append(PRIO_E("« la fin des droits de succession »"))
k['inputs'].append(PRIO_IN)
a0 = "Hors total : non reprise par le candidat. "; a1 = " Reprise par le candidat recherchée (registre)."; assert k['note'].startswith(a0) and k['note'].endswith(a1)
k['note'] = REPRISE + " " + k['note'][len(a0):-len(a1)] + " Donations (4,9 Md€) : non visées par la page, en borne basse seulement."
# (1c) fin de l'impôt sur la fortune (IFI) : même base que les droits de succession (recettes exécutées en 2024, Voies et moyens)
VM26 = 'https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1087930/file/PLF%202026%20-%20V%26M%20TI%20-%20Evaluations%20des%20recettes.pdf'
IFI24, IFI26 = 2739, 3095; assert (round(-IFI24 / 1e3, 1), round(-IFI26 / 1e3, 1)) == (-2.7, -3.1)
IN_IFI = {"label": "Impôt sur la fortune immobilière (ligne 1406)", "value": "« Les recettes se sont élevées à 2 739 M€ en 2024 » ; prévision révisée 2025 : 2 965 M€ ; « En 2026, la prévision est attendue à 3 095 M€ »",
          "source": "Évaluation des voies et moyens, tome I, PLF 2026 (p. 23)", "url": VM26}
ADD('zemmour', {"id": "ifi", "theme": "fiscalite", "title": "Fin de l'impôt sur la fortune immobilière", "proposal": "Supprimer « l'impôt sur la fortune » (depuis 2018, l'impôt sur la fortune immobilière, IFI).",
  "claimed": "Non chiffré", "claimed_md": None, "estimates": [PRIO_E("« la fin des droits de succession et de l’impôt sur la fortune »")],
  "consensus": "isolé", "verdict": "faisable", "obstacle": "Par la loi de finances ; financement non précisé dans la mesure.",
  "claude": {"id": "ifi", "central": round(-IFI24 / 1e3, 1), "low": round(-IFI26 / 1e3, 1), "high": round(-IFI24 / 1e3, 1), "method": "ascendant",
    "formula": "Même base que les droits de succession (recettes exécutées en 2024, Voies et moyens) : IFI 2 739 M€ en 2024 ≈ −2,7 Md€ (baisse d'impôt sans calendrier : entière en 2030) ; borne basse : prévision pour 2026 (3 095 M€) → −3,1",
    "inputs": [IN_IFI, PRIO_IN],
    "note": "Le site écrit « l'impôt sur la fortune » : le seul impôt sur la fortune en vigueur depuis 2018 est l'IFI. Base 2024 non projetée en 2030, comme les droits de succession. Impôt des ménages : pas d'impôt sur les sociétés récupéré. Lisnard (IFI remplacé par une fiscalité foncière) : même base, fiche non chiffrable faute de rendement publié du remplacement."}})
k = M('lisnard', 'foncier')['claude']; a0 = "(IFI 2,2 + DMTO des départements ≈ 13 en 2025)"; assert k['note'].count(a0) == 1 and "environ −15 Md€" in k['note']
k['note'] = k['note'].replace("environ −15 Md€", "environ −16 Md€").replace(a0, "(IFI 2,7, recettes exécutées en 2024, Voies et moyens, même base que la fin de l'IFI de Zemmour, + DMTO des départements ≈ 13 en 2025)")
k['inputs'].append(IN_IFI)
# (1d) carburants : 40 c par litre, TVA comprise (« taxes »), à la place de la baisse d'un tiers ; même base que la fiche et que la TICPE de Le Pen
m = M('zemmour', 'accise'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-8.6, -11.2, -7.6)
CUT = 40 / 1.2  # c€ (= €/hl) d'accise hors TVA ; sous les tarifs 2026 du gazole (60,75) et des essences (67,02 à 69,02) : pas de plafonnement
assert CUT < 60.75 < 67.02
gz, pl, ac, es = 23.6 * CUT / 100, 7.57 * (45.19 - (60.75 - CUT)) / 100, 0.8 * (39.19 - (60.75 - CUT)) / 100, 15.6 * CUT / 100
tot = gz + pl + ac + es; cal = tot * 0.948; tva, isr = cal * 0.63 * 0.2, cal * 0.37 * 0.2
ac_c, ac_h, ac_l = round(-(cal + tva - isr), 1), round(-(cal - isr), 1), round(-(tot + tot * 0.63 * 0.2 - tot * 0.37 * 0.175), 1)
assert (round(gz, 2), round(pl, 2), round(ac, 2), round(es, 2), round(tot, 2), round(cal, 2), round(tva, 2), round(isr, 2)) == (7.87, 1.35, 0.09, 5.2, 14.51, 13.75, 1.73, 1.02)
assert (ac_c, ac_h, ac_l) == (-14.5, -12.7, -15.4), (ac_c, ac_h, ac_l)
m.update(title="Taxes sur les carburants −40 c/l", proposal="Baisser de 40 centimes les taxes sur les carburants (site du candidat ; lu par litre, TVA comprise), financé selon le candidat par des économies ; en mai 2026, baisse d'un tiers de l'accise.",
         claimed="Non chiffré pour 40 centimes ; 12 Md€/an pour la baisse d'un tiers (combienjegagne.fr, mai 2026)", claimed_md=None)
m['estimates'].append(PRIO_E("« 40 centimes de baisse de taxes sur les carburants »"))
SET('zemmour', 'accise', ac_c, ac_l, ac_h,
    "Paramètre le plus récent publié par le candidat (site de campagne, 2026) : 40 c€ par litre de « taxes », lus TVA comprise, soit 33,3 c€ d'accise hors TVA (40 / 1,2), sous le tarif 2026 du gazole (60,75 €/hl) et des essences (67,02 à 69,02) : pas de plafonnement. Même base que la fiche précédente et que la TICPE de Le Pen : volumes 2025 (gazole 32 Mm³, dont 7,6 Mm³ remboursés aux poids lourds et 0,8 Mm³ aux autocars ; essences 15,6 Mm³). Gazole non remboursé 23,6 Mm³ × 33,33 €/hl = 7,87 ; poids lourds : le tarif national (27,42) passe sous leur tarif net (45,19), perte 17,77 €/hl × 7,57 Mm³ = 1,35 ; autocars : tarif net 39,19, perte 11,77 €/hl × 0,8 Mm³ = 0,09 ; essences 15,6 Mm³ × 33,33 €/hl = 5,20 ; total 14,51 aux tarifs normaux. Calage sur les recettes 2025 publiées (CPO 27,2 / 28,7 aux tarifs normaux = 0,948 ; tarifs réduits E85, B100, Corse, taxis) : 13,75 ; + TVA sur la part qui n'est pas payée par les entreprises (63 %), à 20 % : 1,73 ; moins l'impôt sur les sociétés récupéré sur la part payée par les entreprises (37 %, SDES ; 20 %, règle commune) : 1,02 → ≈ −14,5. Borne haute : accise seule, nette de l'impôt sur les sociétés (−12,7) ; borne basse : sans calage, impôt sur les sociétés au taux de 17,5 % (−15,4)")
k['inputs'].insert(0, PRIO_IN)
for i in k['inputs']:
    if i['label'] == 'Coût annoncé' and 'combienjegagne' in i['url']: i['label'] = "Coût annoncé (baisse d'un tiers, mai 2026)"
k['note'] = ("Le site du candidat (2026) écrit « 40 centimes de baisse de taxes sur les carburants », à la place de la baisse d'un tiers de l'accise (Europe 1, 19/05/2026 : −27 c€ par litre d'essence, −24 c€ de gazole, TVA comprise) : l'unité n'est pas écrite, lue par litre et TVA comprise (« taxes ») ; le chiffre du camp (12 Md€) portait sur la baisse d'un tiers et n'est plus repris. "
             + k['note'])
s = C['zemmour']['sim']; assert s['accise_carburant']['essence'] == 0.2301
s['accise_carburant'] = {"essence": round(CUT / 100, 4), "gazole": round(CUT / 100, 4), "note": "Taxe sur les carburants baissée de 40 c€ par litre (site du candidat ; unité non écrite, lue par litre et TVA comprise) : −33,3 c€ par litre hors TVA"}
# (1e) chômeurs étrangers : six mois (TF1, 10/11, citation dans la dépêche de l'AFP), chiffrage indépendant de cette version (Institut Montaigne)
AFP1011 = 'https://fr.news.yahoo.com/%C3%A9ric-zemmour-annonce-candidature-%C3%A0-214019669.html'
MT_REM = 'https://www.institutmontaigne.org/presidentielle-2022/eric-zemmour/renvoyer-les-etrangers-venus-travailler-au-bout-de-6-mois-sans-emploi'
m = M('zemmour', 'remigration'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (1.0, 0.5, 1.3)
m['proposal'] = "Expulser les étrangers en situation régulière au chômage depuis plus de six mois (un an en septembre 2026), ainsi que les délinquants étrangers et les clandestins ; ministère de la Remigration."
m['estimates'].append({"source": "AFP (F. Fontemaggi), dépêche du 10/11/2026 reprise par Yahoo Actualités : JT de 20 h de TF1", "year": 2026,
    "value": "Le candidat « entend expulser les délinquants étrangers qui sont en prison, mais aussi \"les chômeurs étrangers de plus de six mois\", même s'ils sont en situation régulière »", "low_md": None, "high_md": None, "url": AFP1011})
SET('zemmour', 'remigration', 1.8, 0.9, 2.4, "Chiffrage indépendant de la même version (six mois de chômage) : Institut Montaigne (2022), environ 200 000 chômeurs étrangers depuis plus de six mois × 12 200 € d'allocation annuelle (estimation médiane) = 2,4 Md€, moins 0,6 Md€ de frais d'éloignement ≈ +1,8 Md€ ; bornes de la source : +0,9 (allocation de 7 500 €) et +2,4 (15 000 €)",
    method='médiane', note="Version la plus récente : « les chômeurs étrangers de plus de six mois » (JT de TF1, 10/11/2026, citation dans la dépêche de l'AFP), à la place d'« un an de chômage » (BFMTV, 17/09/2026). L'Insee ne publie pas de série des chômeurs étrangers par ancienneté du chômage : l'Institut Montaigne estime ceux de plus de six mois « de l'ordre du double » des 109 000 chômeurs étrangers de longue durée (plus d'un an). Données 2019-2020 non revalorisées. Objectif annoncé le même jour, « deux millions d'immigrés en moins à la fin du quinquennat » : non chiffré.",
    inputs=[{"label": "Chômeurs étrangers depuis plus de six mois", "value": "« le nombre chômeurs étrangers de plus de 6 mois est de l'ordre du double, soit 200 000 personnes » (109 000 depuis plus d'un an ; données 2020)", "source": "Institut Montaigne (2022)", "url": MT_REM},
            {"label": "Allocation annuelle ; frais d'éloignement", "value": "estimation médiane « indemnisation annuelle de 12 200€ » (basse 7 500, haute 15 000) ; éloignements « de l'ordre de 0,6 Md€ » ; économie nette « de l'ordre de 1,8 Md€ par an » (0,9 à 2,4)", "source": "Institut Montaigne (2022)", "url": MT_REM},
            {"label": "Durée publiée (10/11/2026)", "value": "« les chômeurs étrangers de plus de six mois », même en situation régulière (JT de 20 h de TF1)", "source": "AFP, dépêche du 10/11/2026 (Yahoo Actualités)", "url": AFP1011}])
s = C['zemmour']['sim']
a0 = "un étranger au chômage depuis un an serait expulsé."; assert s['chomeurs'].endswith(a0); s['chomeurs'] = s['chomeurs'][:-len(a0)] + "un étranger au chômage depuis plus de six mois serait expulsé."
a0 = "expulsion après un an de chômage"; assert s['etrangers'].count(a0) == 1; s['etrangers'] = s['etrangers'].replace(a0, "expulsion après six mois de chômage")
# (1f) simulateur : gain publié pour la CSG (« 10 % de hausse de revenus pour tous les actifs ») : 10 % du revenu net d'activité, salariés, agents
#      publics et indépendants, au prorata, sans plafond (mécanisme valable pour tous les revenus d'activité) ; part imposable = part déductible
#      d'une CSG supprimée (6,8/9,2, règle commune) ; successions et IFI : notes
assert s['salaire_net'] is None and 'non reprise' in s['salaire_note']
s.pop('salaire_note')
s['salaire_net'] = {"gain_mensuel": round(0.1 * SQ['salaire_moyen'], 1), "ref": SQ['salaire_moyen'], "prorata": True, "sans_plafond": True, "independants": True,
    "public": "salariés, agents publics et indépendants", "imposable": round(6.8 / 9.2, 3),
    "note": "Suppression de la CSG : « 10 % de hausse de revenus pour tous les actifs » (site du candidat), soit 10 % du revenu net d'activité, sans plafond, le mécanisme valant pour tous les revenus d'activité (notre calcul)"}
s['independants'] = "Concernés par la suppression de la CSG sur les revenus d'activité (calculée ci-dessus) ; pas d'autre mesure spécifique publiée."
s['heritage'] = [{"seuil": 100000, "effet": "Abolition des droits de succession (site du candidat) ; la plupart des héritages en ligne directe sous 100 000 € par enfant ne sont déjà pas taxés."}]
s['patrimoine'] = [{"seuil": 1300000, "effet": "Impôt sur la fortune immobilière (IFI) supprimé (site du candidat)."}]
C['zemmour']['total']['claimed'] = "140 Md€ d'économies par an (plan de Sarah Knafo publié sur budget2027.fr, repris par le candidat le 17/09/2026) ; selon son autrice, ce plan doit financer la suppression de la CSG sur les revenus d'activité, reprise par le candidat sur son site de campagne (2026)"
MISS('zemmour', "ministère de la Remigration, ", "ministère de la Remigration, objectif de « deux millions d'immigrés en moins à la fin du quinquennat » (10/11/2026, non chiffré), ")
# (2) Glucksmann : livret du 9/11/2026
LIVRET = 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf'
LIVRET_S = "R. Glucksmann et Y. Jadot, livret « Révolution écologique, les premiers 100 jours pour sortir des énergies fossiles », première partie (glucks2027.fr, 9/11/2026)"
PS0911 = 'https://www.publicsenat.fr/actualites/politique/presidentielle-2027-raphael-glucksmann-met-200-milliards-sur-la-table-et-invite-le-senat-a-voter-en-faveur-dune-future-republique-ecologique'
PS0911_S = "Public Sénat (S. Barbarit, 9/11/2026)"
def LIN(label, cit): return {"label": label, "value": "« " + cit + " »", "source": LIVRET_S, "url": LIVRET}
def LEST(cit, lo=None, hi=None): return {"source": LIVRET_S, "year": 2026, "value": "« " + cit + " »", "low_md": lo, "high_md": hi, "url": LIVRET}
CIT_200 = "Nous investirons, sur la durée du quinquennat, 200 milliards d’euros d’argent public."
CIT_SC = "nous préparerons notre pays à mieux faire face aux risques de canicules et d’incendies, en allouant 1 Md € d’investissement, dès juin 2027, à la sécurité civile"
CIT_CH = "Chèque énergie : sans attendre, face à l’explosion des prix de l’énergie, nous verserons un chèque énergie de 500 euros pour six millions de familles, de 200 euros pour dix millions de familles des classes moyennes."
CIT_LS = "Leasing social : 1 million de voitures électriques sur 5 ans, à 100€ par mois et sans apport, dont 100 000 mises tout de suite à la disposition des auxiliaires de vie et professionnels du soin en zone rurale."
CIT_CEPIC = "Cette contribution concernera une infime minorité de foyers, tout en haut de l’échelle des patrimoines, et rapportera 50 milliards d’euros. […] que nous financerons par une recette exceptionnelle, une seule année"
# (2a) chèque énergie « exceptionnel » : versé une fois dans les cent premiers jours, aucun effet sur le solde de 2030
m = M('glucksmann', 'cheque_energie'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-4.2, -5.0, -1.9)
m.update(title="Chèque énergie exceptionnel", proposal="Chèque énergie « exceptionnel », versé dès les cent premiers jours : 500 € pour six millions de familles, 200 € pour dix millions de familles des classes moyennes ; financement annoncé jusqu'ici par une taxe sur les superprofits, non chiffrée (portée au niveau européen dans le livret du 9/11/2026).")
m['estimates'] += [LEST(CIT_CH), {"source": PS0911_S, "year": 2026, "value": "« un chèque énergie exceptionnel de 500 euros pour 6 millions de familles », « élargi à 200 euros pour 10 millions de familles supplémentaires des classes moyennes »", "low_md": None, "high_md": None, "url": PS0911}]
SET('glucksmann', 'cheque_energie', 0.0, -4.2, 0.0, "Versement « exceptionnel » (livret du 9/11/2026 ; propos du candidat cités par Public Sénat), parmi les mesures des cent premiers jours : versé une fois en 2027 (6 M × 500 € + 10 M × 200 € = 5,0 Md€), aucun effet sur le solde de 2030, le livret ne disant pas qu'il est reconduit ; borne basse : lecture annuelle comptée jusqu'au 8/11 (5,0 − 0,8 de chèque actuel remplacé ≈ −4,2)")
k['inputs'] = [LIN("Livret du 9/11/2026", CIT_CH), {"label": "Versement exceptionnel", "value": "« un chèque énergie exceptionnel de 500 euros pour 6 millions de familles »", "source": PS0911_S, "url": PS0911}] + k['inputs']
k['note'] = "Versement ponctuel : non compté en 2030 (s'il était reconduit chaque année, environ −4,2 Md€, borne basse). Compris dans le plan de 200 Md€ du livret et retiré de son assiette (pas de double compte). Seuils de revenu non publiés. Le même plan du 22/10 propose d'encadrer les marges de raffinage et de distribution des carburants (« réduire immédiatement de 20 centimes les prix à la pompe ») : sans coût public direct, en « Vie quotidienne ». Simulateur : seuils non publiés, non calculé (note)."
# (2b) leasing social : « 1 million de voitures électriques sur 5 ans » (échéance désormais publiée) ; coût unitaire non publié : chiffre du camp ±50 %
m = M('glucksmann', 'leasing_social'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-1.4, -6.0, -0.7)
m.update(proposal="Leasing social : un million de voitures électriques sur cinq ans, à 100 € par mois sans apport, dont 100 000 tout de suite pour les auxiliaires de vie et les soignants en zone rurale.",
         obstacle="Par la loi de finances ; financement non précisé dans la mesure.")
m['estimates'].append(LEST(CIT_LS))
SET('glucksmann', 'leasing_social', -1.4, -2.1, -0.7, "Coût annoncé : 6 Md€ pour un million de véhicules (2/10/2026), sur cinq ans (livret du 9/11/2026) : montant cumulé → flux 2030 = 3,5/15 × 6 ≈ −1,4 (règle commune) ; coût unitaire non publié, aucun chiffrage indépendant : chiffre du camp ±50 % (−2,1 et −0,7)")
k['inputs'].append(LIN("Livret du 9/11/2026", CIT_LS))
k['note'] = "Seul chiffrage : celui du candidat (aucun chiffrage indépendant ; coût par véhicule non publié). Compris dans le plan de 200 Md€ du livret et retiré de son assiette (pas de double compte). Financement non publié. Conditions d'accès non publiées dans le livret."
# (2c) sécurité civile : enveloppe de 1 Md€ (ligne d'au moins 1 Md€ du livret), même règle que le plan d'un milliard de Mélenchon
ADD('glucksmann', {"id": "securite_civile", "theme": "depense", "title": "Sécurité civile : 1 Md€", "proposal": "Allouer 1 Md€ d'investissement à la sécurité civile dès juin 2027 (canicules, incendies) ; fonds d'indemnisation qui avance le paiement des dommages aux sinistrés.",
  "claimed": "1 Md€", "claimed_md": -1.0, "estimates": [LEST(CIT_SC, -1.0, -1.0)], "consensus": "isolé", "verdict": "faisable", "obstacle": "Par la loi de finances ; financement non précisé dans la mesure.",
  "claude": {"id": "securite_civile", "central": -1.0, "low": -1.0, "high": -1.0, "method": "enveloppe (camp)", "formula": "Enveloppe annoncée : 1 Md€ (une enveloppe vaut son montant), supposée annuelle, même règle que le plan d'un milliard de Mélenchon",
    "inputs": [LIN("Livret du 9/11/2026", CIT_SC)],
    "note": "Rythme non précisé (« dès juin 2027 ») : compté comme une dépense annuelle, comme les autres enveloppes ; retiré de l'assiette du plan de 200 Md€ (pas de double compte). Fonds d'indemnisation des sinistrés : avance de paiement, montant non publié, non compté."}})
# (2d) plan de 200 Md€ : montant cumulé sur cinq ans (3,5/15), parts qui ont leur propre fiche retirées ; chiffre du camp ±50 %
BASE200 = 200 - 6 - 5 - 5; p0 = -BASE200 * 3.5 / 15; pc, pl, ph = round(p0, 1), round(p0 * 1.5, 1), round(p0 * 0.5, 1); assert (BASE200, pc, pl, ph) == (184, -42.9, -64.4, -21.5), (pc, pl, ph)
ADD('glucksmann', {"id": "plan_ecologique", "theme": "energie", "title": "Révolution écologique : 200 Md€ sur le quinquennat",
  "proposal": "Investir 200 Md€ d'argent public (État, collectivités, Sécurité sociale) sur le quinquennat pour sortir des énergies fossiles : chèque énergie, leasing social, un million de pompes à chaleur à 1 € par jour, transports du quotidien, rénovation de 4 000 écoles primaires par an, plan « droit à la fraîcheur », sécurité civile ; loi de programmation écologique.",
  "claimed": "200 Md€ sur le quinquennat (livret du 9/11/2026)", "claimed_md": None,
  "estimates": [LEST(CIT_200), {"source": PS0911_S, "year": 2026, "value": "« 200 milliards d’euros d’investissements qui seront engagés par l’ensemble des administrations publiques »", "low_md": None, "high_md": None, "url": PS0911}],
  "consensus": "isolé", "verdict": "sous_conditions", "obstacle": "Par les lois de finances et une loi de programmation écologique ; une partie engagée par les collectivités (contrat avec les régions, plan « droit à la fraîcheur ») : mise en œuvre avec elles ; ventilation par poste et par année non publiée.",
  "claude": {"id": "plan_ecologique", "central": pc, "low": pl, "high": ph, "method": "camp",
    "formula": "Règle commune des montants cumulés sur cinq ans (flux 2030 = 3,5/15) : 200 Md€ d'argent public sur le quinquennat, moins les parts qui ont leur propre fiche (leasing social 6, un million de voitures sur cinq ans ; chèque énergie exceptionnel 5, versé une fois en 2027 ; sécurité civile 5, 1 Md€ par an) = 184 Md€ → 3,5/15 × 184 ≈ −42,9 Md€ ; aucun chiffrage indépendant : chiffre du camp ±50 % (−64,4 et −21,5)",
    "inputs": [LIN("Montant (livret, p. 8)", CIT_200), {"label": "Qui dépense", "value": "« 200 milliards d’euros d’investissements qui seront engagés par l’ensemble des administrations publiques »", "source": PS0911_S, "url": PS0911},
               LIN("Mesures financées (livret, p. 12-13)", "À quoi serviront ces 200 milliards ? […] Chèque énergie […] Leasing social […] Pompes à chaleur : 1 million de pompes à chaleur à 1 € par jour […] Transports du quotidien"),
               LIN("Contribution exceptionnelle (livret, p. 9)", CIT_CEPIC)],
    "note": "Le livret présente les 200 Md€ comme l'investissement public du programme (« Nous investirons ») sans en séparer une part déjà prévue ni publier de ventilation par poste ou par année : comptés comme dépense du programme (une enveloppe vaut son montant) ; une part déjà prévue, si elle était publiée, serait retirée (même règle que le plan IA de Retailleau, compté pour sa seule part nouvelle). Pompes à chaleur, Pass Mobilité Durable Jeunes, 5 000 lignes de covoiturage, rénovation des écoles, droit à la fraîcheur : compris dans le plan, sans coût à part. Financement annoncé : contribution exceptionnelle de 5 % des patrimoines de plus de 100 M€ (taux et seuil rapportés par Public Sénat et l'AFP ; 50 Md€ selon le camp), levée une seule année : recette ponctuelle, aucun effet sur le solde de 2030, non comptée ; taxe sur les superprofits et grand emprunt au niveau européen : non comptés. Objectif de stabilisation de la dette à l'horizon 2032 : sans ratio publié, non compté. D'autres mesures « pour la durée du quinquennat » et une seconde partie (biodiversité, eau, agriculture, santé) sont annoncées."}})
k = M('glucksmann', 'zucman')['claude']; a0 = "Reprise dans le programme 2027 non confirmée"; assert k['note'] == a0
k['note'] = a0 + ". Livret du 9/11/2026 : contribution exceptionnelle de 5 % des patrimoines de plus de 100 M€, levée une seule année (taux et seuil rapportés par Public Sénat et l'AFP ; 50 Md€ selon le camp), autre mesure, ponctuelle, non comptée en 2030 (fiche « Révolution écologique ») ; l'impôt plancher annuel de 2 % n'est pas repris : toujours hors total."
MISS('glucksmann', "transition écologique, ", "")
MISS_ADD('glucksmann', "livret « Révolution écologique » (9/11/2026) : contribution exceptionnelle pour l'investissement climatique (5 % des patrimoines de plus de 100 M€ selon Public Sénat et l'AFP, 50 Md€ selon le camp, une seule année : recette ponctuelle levée avant 2030, sans effet sur le solde de 2030), fin des exonérations sur le carburant des vols intérieurs et hausse de la taxe sur les billets d'avion (taux non publiés), Livret A au plafond doublé, fusionné avec le LDDS et rémunéré à 2,5 % (effet sur les finances publiques : aucune base officielle ouverte), moratoire sur les hausses de taxes sur l'électricité et prix garanti sous l'inflation (mécanisme non publié), taxe sur les superprofits pétroliers et gaziers et grand emprunt au niveau européen (accord d'autres États)")
sg = C['glucksmann']['sim']
a0 = "Chèque énergie : 500 € par an pour six millions de familles et 200 € pour dix millions d'autres ménages (plan du 22/10/2026) ; seuils de revenu non publiés, non calculé ici."
a1 = "Leasing social : une voiture électrique à environ 100 €/mois pour un million de ménages modestes (conditions non publiées), non calculé ici."
assert sg['tous'].count(a0) == 1 and sg['tous'].count(a1) == 1
sg['tous'] = [{a0: "Chèque énergie exceptionnel, versé une fois dès les cent premiers jours : 500 € pour six millions de familles et 200 € pour dix millions de familles des classes moyennes (livret du 9/11/2026) ; seuils de revenu non publiés, non calculé ici.",
               a1: "Leasing social : une voiture électrique à 100 €/mois sans apport, un million sur cinq ans (conditions non publiées dans le livret), non calculé ici."}.get(x, x) for x in sg['tous']]
assert len(sg['patrimoine']) == 1 and sg['patrimoine'][0]['seuil'] == 100000000
sg['patrimoine'] = [{"seuil": 100000000, "effet": "Contribution exceptionnelle de 5 % des patrimoines de plus de 100 M€, une seule année (taux rapporté par Public Sénat et l'AFP) ; taxe Zucman annuelle (2 %) soutenue en 2025, non reconfirmée."}]
# (3) Mélenchon : « état d'urgence sociale » (décrets dès l'arrivée au pouvoir, puis loi de validation) ; voie juridique inchangée
CN0811 = 'https://www.cnews.fr/france/2026-11-08/presidentielle-2027-en-cas-delection-de-jean-luc-melenchon-lfi-appliquerait-des'
IN_EUS = {"label": "« État d'urgence sociale » (8/11/2026)", "value": "décrets « quelques jours après notre arrivée au pouvoir » pour « bloquer les prix des carburants » ou abroger la dernière réforme des retraites (M. Bompard, BFMTV), « augmenter tout de suite le Smic à 1.700 euros net » (C. Guetté, LCI) ; validation ensuite par une loi", "source": "CNews (8/11/2026, dépêche AFP)", "url": CN0811}
EUS = " « État d'urgence sociale » annoncé (le candidat au Bourget, 7/11/2026 ; M. Bompard et C. Guetté, 8/11) : mesure appliquée par décret dès l'arrivée au pouvoir, puis validée par une loi."
for mid in ('retraites', 'smic', 'prix'):
    k = M('melenchon', mid)['claude']; k['note'] = (k.get('note') or '').replace("à son état prévu en 2030 Le programme", "à son état prévu en 2030. Le programme").rstrip('.') + '.' + EUS; k.setdefault('inputs', []).append(IN_EUS)
m = M('melenchon', 'retraites'); a0 = "Par la loi ; "; assert m['obstacle'].startswith(a0)
m['obstacle'] = "Par la loi : l'âge légal de départ étant fixé par la loi, un décret ne suffit pas ; " + m['obstacle'][len(a0):]
# (4) PLF 2027 : première partie rejetée par l'Assemblée le 4/11 (scrutin n° 9759) ; le Sénat examine le projet initial du Gouvernement
SCR9759 = 'https://www.assemblee-nationale.fr/dyn/17/scrutins/9759'
k = M('le-pen', 'tva')['claude']; a0 = " Rien n'est voté définitivement : situation de départ inchangée jusqu'au vote de la loi (registre)."; assert k['note'].endswith(a0)
k['note'] = k['note'][:-len(a0)] + " Le 4/11/2026, l'Assemblée a rejeté la première partie du projet (scrutin n° 9759) : le texte est considéré comme rejeté en première lecture et le Sénat examine le projet initial du Gouvernement, sans cette TVA à 5,5 % sur l'électricité. Rien n'est voté définitivement : situation de départ inchangée jusqu'au vote de la loi (registre)."
k['inputs'].append({"label": "Projet de loi de finances pour 2027, première partie", "value": "rejetée par l'Assemblée le 4/11/2026 (0 pour, 458 contre, 2 abstentions) ; texte considéré comme rejeté en première lecture", "source": "Assemblée nationale, scrutin n° 9759", "url": SCR9759})
k = M('lisnard', 'abattement_pensions')['claude']; a0 = "Le plafond à 3 000 € du PLF 2027 a été supprimé par l'Assemblée en première lecture : s'il était rétabli, la situation de départ changerait pour tous."; assert k['note'].endswith(a0)
k['note'] = k['note'][:-len(a0)] + "Le plafond à 3 000 € du PLF 2027 a été supprimé par l'Assemblée en première lecture (15/10), mais la première partie du projet a été rejetée le 4/11/2026 (scrutin n° 9759) : le Sénat examine le projet initial du Gouvernement, qui le contient ; s'il était voté, la situation de départ changerait pour tous."
k['inputs'].append({"label": "Projet de loi de finances pour 2027, première partie", "value": "rejetée par l'Assemblée le 4/11/2026 (0 pour, 458 contre, 2 abstentions) ; texte considéré comme rejeté en première lecture", "source": "Assemblée nationale, scrutin n° 9759", "url": SCR9759})
D['asof'] = '11 novembre 2026'
# --- review 47 : suites du 11/11, fiches et simulateur (11/11/2026) ; registre S228 à S231, S242, S249 (résolus), S284 et suivants
# (1) Droits d'inscription des étudiants étrangers (S249). Règle écrite : une ligne d'au moins 1 Md€ d'un budget publié ligne à ligne est ajoutée
#     en fiche ; rien n'impose de retirer une fiche sous 1 Md€ (AME 0,9 chez quatre candidats, prisons 0,6, sécurité 0,45…). Même règle pour les
#     quatre, dans le sens qui garde les fiches : une fiche par candidat, même méthode que la fiche de Retailleau (droit en vigueur en 2030 :
#     exonérations plafonnées à 20 % des étudiants concernés, décret du 19 mai 2026 ; la mesure les supprime).
#     - Philippe (« appliquer réellement la hausse des droits d'inscription des étudiants extra-européens », site) : même champ (hors UE), mêmes
#       droits (ceux en vigueur), même calcul : +0,07 (0 à 0,09), compté.
#     - Le Pen (« Hausse des frais de scolarité des étudiants étrangers (sauf conventions interétatiques) 1,100 », contre-budget 2027) et Zemmour
#       (« Fin de la gratuité des études pour les étudiants étrangers », 4 Md€, budget2027.fr) : montant des droits non publié = paramètre clé non
#       publié → fiche non chiffrable (règle « paramètre clé non publié »), fourchette indicative en note, même base de calcul ; une recette sans
#       chiffrage indépendant ni paramètre publié n'est pas comptée (règle des budgets ligne à ligne). Verdict : même voie que Retailleau.
KR = M('retailleau', 'etudiants_etrangers'); kr = KR['claude']; assert (kr['central'], kr['low'], kr['high']) == (0.07, 0.0, 0.09)
IN_ETU = [i for i in kr['inputs'] if i['label'] != 'Ligne du plan']; assert len(IN_ETU) == 3
CIT_PH_ETU = "appliquer réellement la hausse des droits d'inscription des étudiants extra-européens"
ADD('philippe', {'id': 'etudiants_etrangers', 'theme': 'immigration', 'title': "Droits d'inscription différenciés appliqués aux étudiants extra-européens",
  'proposal': "Appliquer réellement la hausse des droits d'inscription des étudiants extra-européens et vérifier qu'ils ont les moyens de leurs études.",
  'claimed': 'Non chiffré', 'claimed_md': None,
  'estimates': [{'source': 'edouardphilippe.fr, « Pour une France plus sûre »', 'year': 2026, 'value': '« ' + CIT_PH_ETU + ' »', 'low_md': None, 'high_md': None, 'url': PHSUR}],
  'consensus': 'isolé', 'verdict': KR['verdict'], 'obstacle': KR['obstacle'],
  'claude': {'id': 'etudiants_etrangers', 'central': 0.07, 'low': 0.0, 'high': 0.09, 'method': 'ascendant',
    'formula': "Même mesure et même calcul que Retailleau (droits différenciés en vigueur appliqués à tous les étudiants hors UE) : droit en vigueur en 2030, exonérations individuelles plafonnées à 20 % des étudiants concernés (décret du 19 mai 2026) ; la mesure les supprime : 20 % × 111 400 étudiants dans le périmètre (2024-2025) ≈ 22 300 × écart moyen 3 184 € (licence 2 902 − 178 = 2 724 € ; master 3 950 − 255 = 3 695 € ; pondéré par 57 800 / 51 400 / 2 300 inscrits) ≈ 71 M€ ≈ +0,07 Md€, en entier en 2030 ; borne haute 0,09 (plafond rapporté aux 139 200 étudiants potentiellement concernés) ; borne basse 0 (le décret appliqué tel quel, exonérations seulement partielles ou départs). Vérification des ressources : non comptée (aucun effet sans hypothèse de départs), comme chez Retailleau",
    'inputs': [{'label': 'Mesure', 'value': '« ' + CIT_PH_ETU + ' » ; « vérifier que les étudiants étrangers ont les moyens de leurs études »', 'source': 'edouardphilippe.fr, « Pour une France plus sûre »', 'url': PHSUR}] + IN_ETU,
    'note': "Même fiche et même valeur que Retailleau (règle : même mesure, même montant). Le Pen et Zemmour : montant des droits non publié, fiches non chiffrables."}})
OB_ETU = "Par décret et arrêté, comme les droits différenciés en vigueur (étudiants hors Union européenne) ; montant des droits et champ non publiés."
IND_ETU = ("Indicatif, même base que Retailleau et Philippe : les droits différenciés en vigueur appliqués à tous les étudiants hors UE ≈ +0,07 Md€ ; "
           "chaque 1 000 € de droits en plus par an pour les 111 400 étudiants du périmètre ≈ +0,11 Md€, sans départs ; ")
ADD('le-pen', {'id': 'etudiants_etrangers', 'theme': 'immigration', 'title': "Hausse des frais de scolarité des étudiants étrangers",
  'proposal': "Augmenter les frais de scolarité des étudiants étrangers, sauf conventions entre États (contre-budget 2027 ; montant des droits non publié).",
  'claimed': '1,1 Md€ (contre-budget 2027 du groupe RN)', 'claimed_md': 1.1,
  'estimates': [{'source': RNCB_S, 'year': 2026, 'value': "« Hausse des frais de scolarité des étudiants étrangers (sauf conventions interétatiques) 1,100 »", 'low_md': 1.1, 'high_md': 1.1, 'url': RNCB}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': OB_ETU,
  'claude': {'id': 'etudiants_etrangers', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'nc': True,
    'formula': "Non chiffrable : montant des droits non publié (paramètre clé) ; une recette sans chiffrage indépendant ni paramètre publié n'est pas comptée (règle des budgets publiés ligne à ligne)",
    'inputs': [{'label': 'Ligne du contre-budget 2027', 'value': "« Hausse des frais de scolarité des étudiants étrangers (sauf conventions interétatiques) 1,100 »", 'source': RNCB_S, 'url': RNCB}] + IN_ETU,
    'note': IND_ETU + "chiffre du camp 1,1."}})
CIT_Z_ETU = "Fin de la gratuité des études pour les étudiants étrangers."
ADD('zemmour', {'id': 'etudiants_etrangers', 'theme': 'immigration', 'title': "Fin de la gratuité des études pour les étudiants étrangers",
  'proposal': "Mettre fin à la gratuité des études pour les étudiants étrangers (plan de 140 Md€ repris en 2026 ; montant des droits non publié).",
  'claimed': '4 Md€ (budget2027.fr)', 'claimed_md': 4.0,
  'estimates': [{'source': 'budget2027.fr (plan de S. Knafo, repris le 17/09)', 'year': 2026, 'value': '« ' + CIT_Z_ETU + ' » 4 Md€', 'low_md': 4.0, 'high_md': 4.0, 'url': 'https://www.budget2027.fr/'}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': OB_ETU,
  'claude': {'id': 'etudiants_etrangers', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'nc': True,
    'formula': "Non chiffrable : montant des droits non publié (paramètre clé) ; une recette sans chiffrage indépendant ni paramètre publié n'est pas comptée (règle des budgets publiés ligne à ligne)",
    'inputs': [{'label': 'Ligne du plan de 140 Md€', 'value': '« ' + CIT_Z_ETU + ' » 4 Md€', 'source': 'budget2027.fr', 'url': 'https://www.budget2027.fr/'}] + IN_ETU,
    'note': IND_ETU + "chiffre du camp 4."}})
kr['note'] = kr['note'] + " Même calcul pour Philippe ; Le Pen et Zemmour : montant des droits non publié, fiches non chiffrables (11/11/2026)."
MISS('le-pen', "hausse des frais de scolarité des étudiants étrangers 1,1 (montant des droits non publié), ", "")
MISS('zemmour', "fin de la gratuité des études pour les étudiants étrangers 4 (montant des droits non publié), ", "")
MISS('philippe', ", hausse des droits d'inscription des étudiants extra-européens « appliquée réellement » et preuve de ressources obligatoire (montant des droits non publié ; même lecture que Le Pen et Zemmour)", "")
# (2) Mélenchon, service public de la petite enfance (S242) : valeurs officielles ouvertes le 11/11 (Cour des comptes, décembre 2024 ; Cnaf, Onape
#     2025). Calcul ascendant, même forme que les plans de places de prison (fonctionnement compté, construction en borne) : 500 000 places
#     (crèches publiques, associatives, assistantes maternelles, jardins d'enfants : répartition non publiée) × coût public annuel moyen d'une place
#     d'accueil formel (13 000 €, hors préscolarisation et investissement, Cour des comptes), plan progressif sans date → 70 % en 2030 ; gratuité
#     des crèches publiques = participations des familles aux crèches PSU (1,252 Md€ en 2022, Cour des comptes) × part des places gérées par les
#     collectivités (55 %, Onape 2025), en entier en 2030.
CC_AJE = 'https://www.vie-publique.fr/files/rapport/pdf/296579.pdf'
CC_AJE_S = "Cour des comptes, « La politique d'accueil du jeune enfant », rapport public thématique, décembre 2024 (vie-publique.fr)"
ONAPE25 = 'https://caf.fr/sites/default/files/medias/061/PARTENAIRES/NOS-PUBLICATIONS/CNAF_ONAPE_EDITION_2025.pdf'
ONAPE25_S = "Cnaf, rapport de l'Observatoire national de la petite enfance, édition 2025"
CIT_PE1 = "Planifier l’ouverture progressive de 500 000 places pour l’accueil des jeunes enfants (crèches publiques, associatives, assistantes maternelles, jardins d’enfants)"
CIT_PE2 = "Garantir la gratuité des crèches publiques"
pl_, gr_ = 500000 * 13000 / 1e9, 1.252 * 0.55
pe_c, pe_l, pe_h = -round(pl_ * 0.7 + gr_, 1), -round(pl_ * 0.7 + gr_ + 500000 * 50000 / 5 / 1e9, 1), -round(pl_ * 0.5 + gr_, 1)
assert (pe_c, pe_l, pe_h) == (-5.2, -10.2, -3.9), (pe_c, pe_l, pe_h)
ADD('melenchon', {'id': 'petite_enfance', 'theme': 'social', 'title': "Petite enfance : 500 000 places, crèches publiques gratuites",
  'proposal': "Service public de la petite enfance : ouverture progressive de 500 000 places d'accueil (crèches publiques, associatives, assistantes maternelles, jardins d'enfants) et gratuité des crèches publiques.",
  'claimed': 'Non chiffré', 'claimed_md': None, 'estimates': [LVEST(CIT_PE1, LV_SECU3), LVEST(CIT_PE2, LV_SECU3)],
  'consensus': 'isolé', 'verdict': 'sous_conditions',
  'obstacle': "Par la loi de finances et la loi de financement de la Sécurité sociale ; crèches publiques gérées par les collectivités : ouverture des places et gratuité mises en œuvre avec elles ; professionnels à former et à recruter ; financement non précisé dans la mesure.",
  'claude': {'id': 'petite_enfance', 'central': pe_c, 'low': pe_l, 'high': pe_h, 'method': 'ascendant',
    'formula': "Calcul ascendant sur les valeurs officielles, même forme que les places de prison (fonctionnement compté, construction en borne) : (1) 500 000 places × 13 000 € de coût public annuel moyen d'une place d'accueil formel (hors préscolarisation et investissement, Cour des comptes 2024 ; répartition des places entre crèches et assistantes maternelles non publiée) = 6,5 Md€ à terme, plan progressif sans date → 70 % en 2030 : 4,55 ; (2) gratuité des crèches publiques : participations des familles aux crèches financées par la prestation de service unique 1,252 Md€ (2022) × 55 % des places gérées par les collectivités (2024) ≈ 0,69, en entier en 2030 ; total ≈ −5,2 Md€ (montants non projetés). Borne basse avec la construction : 50 000 € d'investissement par place dans le secteur public (Cour des comptes) × 500 000 sur 5 ans ≈ 5,0 de plus → −10,2 ; borne haute : moitié des places ouvertes en 2030 → −3,9",
    'inputs': [LVIN("Programme du 6/11/2026", CIT_PE1, LV_SECU3), LVIN("Programme du 6/11/2026", CIT_PE2, LV_SECU3),
      {'label': "Coût public annuel de l'accueil formel", 'value': "« Le coût annuel public de l’accueil formel (hors préscolarisation et investissement), évalué à 13 000 € par place » (p. 170)", 'source': CC_AJE_S, 'url': CC_AJE},
      {'label': 'Participations des familles (crèches PSU)', 'value': "« Le montant des participations familiales, qui représentaient au total 1,252 Md€ en 2022 » (p. 101) ; 17 % du fonctionnement des crèches PSU en 2022", 'source': CC_AJE_S, 'url': CC_AJE},
      {'label': "Coût d'investissement par place", 'value': "« un coût d’investissement plus faible (30 000 € par place contre 50 000 €) » pour le secteur marchand, par rapport au secteur public", 'source': CC_AJE_S, 'url': CC_AJE},
      {'label': 'Places en crèche PSU (2024)', 'value': "419 800 places ; collectivités locales : « 55 % de l’offre de places » ; coût de revient d'une place gérée par une collectivité : 19 050 € (2024)", 'source': ONAPE25_S, 'url': ONAPE25}],
    'note': "Non compté, faute de paramètre publié : hausse des salaires des professionnelles, norme d'encadrement de 5 enfants par adulte, gratuité des nouvelles places en crèche publique (part des 500 000 places non publiée ; à 19 050 € par place, la participation des familles pèse environ 17 % du fonctionnement). Ouvertures du secteur privé lucratif gelées et aides publiques à ces crèches interdites : effet non chiffré. Aucun chiffrage indépendant publié."}})
MISS('melenchon', ", service public de la petite enfance : 500 000 places d'accueil ouvertes progressivement et crèches publiques gratuites (programme du 6/11/2026 ; coût public de fonctionnement par place et participation des familles : pas de source officielle ouverte)", "")
# (3) Simulateur, profils manquants (S228 à S231), mêmes règles pour les 8 :
#   - foyer « en couple » (marié ou pacsé) : deux parts, revenu du conjoint (de même nature que le vôtre), même barème, décote des couples
#     (1 483 €, service-public.gouv.fr) ; les réformes du quotient de chaque candidat s'appliquent (Le Pen, part entière dès le 2e enfant ;
#     Lisnard, quotient sans plafond ; Philippe, impôt des jeunes parents ; Mélenchon, fin du quotient conjugal : chacun imposé sur son revenu,
#     même barème, calculé pour un couple sans enfant ; avec enfants, répartition et crédit d'impôt par enfant non publiés, une note) ;
#   - étudiant étranger : droits d'inscription (S249), « jusqu'à » l'écart publié pour un étudiant aujourd'hui exonéré (Retailleau, Philippe),
#     note sans montant (Le Pen, Zemmour) ; non ajouté au total ;
#   - cantine : frais saisis par la famille, gain = ces frais chez le candidat qui propose la gratuité (Mélenchon) ;
#   - minimum vieillesse (ASPA, 1 043,59 € par mois pour une personne seule, 1 620,18 € pour un couple, service-public.gouv.fr) : allocation
#     différentielle ; perte selon la même condition que les minima chez les candidats qui réservent les aides (Le Pen, Lisnard, Retailleau,
#     Zemmour) ; hausse publiée (Mélenchon, seuil de pauvreté à 1 337 € pour une personne seule, montant du programme) ; gel d'Attal
#     (« toutes les prestations sociales », sauf les petites retraites : même seuil supposé que pour les pensions).
SQ['ir']['decote_couple'] = 1483
SQ['aspa'] = 1043.59; SQ['aspa_couple'] = 1620.18; SQ['aspa_url'] = 'https://www.service-public.gouv.fr/particuliers/vosdroits/F16871'
for cid in ('retailleau', 'philippe'):
    C[cid]['sim']['droits_inscription'] = {'cond': 'hors', 'licence': 2724, 'master': 3695,
      'note': {'retailleau': "Droits d'inscription différenciés appliqués à tous les étudiants hors Union européenne (exonérations supprimées)",
               'philippe': "« Appliquer réellement » la hausse des droits d'inscription des étudiants extra-européens (exonérations supprimées, même lecture que Retailleau)"}[cid]}
C['le-pen']['sim']['droits_inscription'] = {'cond': 'nonfr', 'note': "Hausse des frais de scolarité des étudiants étrangers, sauf conventions entre États (contre-budget 2027) : montant non publié, non calculé ici."}
C['zemmour']['sim']['droits_inscription'] = {'cond': 'nonfr', 'note': "Fin de la gratuité des études pour les étudiants étrangers (plan de 140 Md€ repris en 2026) : montant non publié, non calculé ici."}
sm = C['melenchon']['sim']; a0 = "Cantine scolaire gratuite (note LFI d'octobre 2026, 3,6 Md€) : gain selon vos frais de cantine, non calculé ici ; comptée dans notre total."; assert sm['famille'] == a0
sm['famille'] = "Fournitures, manuels, transport scolaire et périscolaire gratuits à l'école publique ; crèches publiques gratuites et 500 000 places d'accueil (programme du 6/11/2026) : gain selon vos dépenses, non calculé ici."
sm['cantine'] = {'note': "Cantine gratuite à l'école publique (programme du 6/11/2026, gratuité réelle de l'école)"}
sm['aspa_hausse'] = {'montant': 1337, 'note': "Minimum vieillesse porté au seuil de pauvreté, 1 337 € pour une personne seule (programme du 6/11/2026)",
                     'couple': "Minimum vieillesse porté au seuil de pauvreté (programme du 6/11/2026) : montant pour un couple non publié, non calculé ici."}
sm['quotient_conjugal'] = {'note': "Fin du quotient conjugal (programme du 6/11/2026) : chacun imposé sur son revenu, même barème",
                           'enfants': "Fin du quotient conjugal et crédit d'impôt par enfant (programme du 6/11/2026) : répartition des enfants entre les parents et montant du crédit non publiés, non calculé ici."}
sa = C['attal']['sim']; assert 'aspa' not in sa['gel_status']; sa['gel_status'].append('aspa')
# --- review 48 : revue du 12/11 (12/11/2026) ; registre S207, S276 (résolus), S106, S208, S275, S280, S284 (mis à jour), S294 et suivants
# Décisions du 12/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 11 au 12/11, sources ouvertes le 12/11).
# (1) Zemmour, entretien au JT de 20 h de TF1 (10/11) : transcription publiée par TF1 Info sur la page vidéo, direct de TF1 Info, et vérification
#     de TF1 Info du 11/11 (« VÉRIF' »), qui cite directement le candidat : « Je renvoie également les chômeurs étrangers de plus de six mois ».
#     Fiche « remigration » : la durée publiée (six mois, comptée depuis le 11/11) est désormais citée directement par un média reconnu (source
#     ajoutée ; chiffrage inchangé). Fiche « cedh » : « le blocage du regroupement familial » par « un référendum sur la politique migratoire »
#     (transcription) : source ajoutée, rien d'autre. Plan de « 280 milliards » (direct de TF1 Info) : la transcription de l'entretien ne
#     contient aucun montant (« un grand plan de redressement des finances publiques et de baisse des dépenses publiques et des impôts ») : rien
#     de compté (registre). Vie quotidienne : life.py.
# (2) Attal, entretien franceinfo du 12/11 (« Nos services publics ») : « Dès 2028, il y aura une augmentation du salaire des enseignants ».
#     2028 est l'année de la première loi de finances du mandat (élection en mai 2027) : c'est le départ que suppose la règle commune pour toutes
#     les hausses des enseignants (plan étalé sur le mandat ou sans date de fin : 70 % en 2030, comme Philippe, Lisnard, Glucksmann et
#     Retailleau) ; aucune date de fin ni étape publiée : part comptée en 2030 inchangée (70 %), source et note ajoutées. Banque nationale
#     d'investissement qui prendrait « la moitié de l'emprunt » des jeunes : public, plafond, taux et coût non publiés → liste « non comptée ».
FI1211 = 'https://www.franceinfo.fr/elections/presidentielle/direct-presidentielle-2027-education-sante-transports-suivez-les-interviews-de-huit-candidats-dans-le-cadre-de-l-operation-nos-services-publics_8276135.html'
FI1211_S = "franceinfo, « Nos services publics », entretien du candidat (12/11/2026)"
TF1VID = 'https://www.tf1info.fr/politique/videos/video-presidentielle-2027-eric-zemmour-officialise-sa-candidature-au-20h-de-tf1-4341-2475122.html'
TF1VID_S = "TF1 Info, JT de 20 h du 10/11/2026, transcription de l'entretien"
TF1VER = 'https://www.tf1info.fr/international/verif-les-etats-unis-et-la-suisse-expulsent-ils-les-etrangers-depuis-plus-de-six-mois-au-chomage-comme-l-affirme-eric-zemmour-2475294.html'
TF1VER_S = "TF1 Info, « VÉRIF' » (T. Deszpot, 11/11/2026)"
CIT_Z6 = "Je renvoie également les chômeurs étrangers de plus de six mois."
CIT_ZRF = "nous ferons un référendum sur la politique migratoire globalement. […] Il y a la suppression du droit du sol, il y a le blocage du regroupement familial, il y a la réduction à quelques milliers seulement d'étudiants étrangers."
# (1a) remigration : citation directe du candidat (TF1 Info), chiffrage inchangé (+1,8)
m = M('zemmour', 'remigration'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (1.8, 0.9, 2.4)
m['estimates'].append({"source": TF1VER_S + " : JT de 20 h de TF1 du 10/11", "year": 2026, "value": "« " + CIT_Z6 + " », a affirmé le candidat", "low_md": None, "high_md": None, "url": TF1VER})
a0 = "« les chômeurs étrangers de plus de six mois » (JT de TF1, 10/11/2026, citation dans la dépêche de l'AFP)"; assert k['note'].count(a0) == 1
k['note'] = k['note'].replace(a0, "« Je renvoie également les chômeurs étrangers de plus de six mois » (JT de TF1, 10/11/2026, cité par TF1 Info le 11/11 ; même durée dans la dépêche de l'AFP)")
k['inputs'].append({"label": "Durée publiée, citation directe (10/11/2026)", "value": "« " + CIT_Z6 + " »", "source": TF1VER_S, "url": TF1VER})
# (1b) cedh : regroupement familial « bloqué » par référendum sur la politique migratoire (transcription de TF1 Info) ; source seulement
M('zemmour', 'cedh')['estimates'].append({"source": TF1VID_S, "year": 2026, "value": "« " + CIT_ZRF + " »", "low_md": None, "high_md": None, "url": TF1VID})
# (2a) Attal, enseignants : « dès 2028 » = première loi de finances du mandat ; 70 % en 2030 inchangé
CIT_A28 = "Dès 2028, il y aura une augmentation du salaire des enseignants. C'est une priorité"
m = M('attal', 'profs'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-1.9, -2.8, -1.7)
m['estimates'].append({"source": FI1211_S, "year": 2026, "value": "« " + CIT_A28 + " » (montants non redits)", "low_md": None, "high_md": None, "url": FI1211})
k['inputs'].append({"label": "Calendrier (12/11/2026)", "value": "« " + CIT_A28 + " »", "source": FI1211_S, "url": FI1211})
a0 = "Même règle que les autres hausses des enseignants : borne haute = part explicite au barème commun, 70 % en 2030."; assert k['note'].endswith(a0)
k['note'] = k['note'] + " Début annoncé « dès 2028 » (franceinfo, 12/11/2026) : première loi de finances du mandat, départ que suppose la même règle pour toutes les hausses des enseignants ; date de fin et étapes non publiées : 70 % en 2030, inchangé."
# (2b) banque nationale d'investissement : paramètres non publiés
MISS_ADD('attal', "banque nationale d'investissement qui prendrait en charge la moitié de l'emprunt des jeunes pour se loger (franceinfo, 12/11/2026 ; public, plafond, taux et coût non publiés)")
D['asof'] = '12 novembre 2026'
# --- review 49 : revue du 13/11 (13/11/2026) ; registre S294, S296, S297 (résolus), S106, S268, S280, S298 (mis à jour), S300 et suivants
# Décisions du 13/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 12 au 13/11, sources ouvertes le 13/11).
# (1) Philippe : site de campagne refait le 12/11. Les pages /priorites/… renvoient (301) vers la page générale /programme ; chaque citation
#     est reprise de la page thématique /programme/<thème> datée du 12/11 qui contient le même engagement, avec son texte exact (même contenu ;
#     une page mise à jour n'est pas une nouvelle annonce). Contrôle : plus aucune adresse /priorites/ dans les données.
#     - Famille : la page du 12/11 écrit « allocation familiale de 350 € par mois dès le premier enfant », qui « atteindra 350 € pour les plus
#       modestes et sera dégressive avec le revenu », sans redire « par enfant » ; la page du 8/10 (toujours en ligne) écrit « 350 euros par mois
#       et par enfant » : pas de paramètre contraire publié, fiche inchangée (non chiffrable), les deux sources citées.
#     - Jeunes parents : champ écrit en déciles le 12/11 (« du 4e au 6e décile et au début du 7e » ; 3 000 € de réduction pour « les familles
#       plus aisées qui travaillent ») ; le chiffrage compté est celui du camp (3 Md€, 8/10), qui ne repose sur aucun calcul de périmètre de
#       notre part : inchangé (−3).
#     - Retraites : la page du 12/11 ne mentionne plus les excédents de l'Agirc-Arrco ; mécanisme publié : capitalisation collective
#       généralisée à tous les salariés, « sans hausse des cotisations », gestion confiée aux partenaires sociaux « une fois les retraites
#       revenues à l'équilibre » (après la réforme, pas une condition de celle-ci). Plus aucun accord de tiers dont la mesure dépende : verdict
#       « faisable » (loi), financement de la capitalisation non précisé, même forme que Lisnard, Retailleau et Zemmour. Chiffrage inchangé.
#     - Durée du RSA limitée « pour inciter à la reprise du travail » (page Finances publiques) : durée non publiée → liste « non comptée »
#       (le RSA limité à trois ans de Zemmour, durée publiée, a sa fiche ; même base dès qu'une durée est publiée).
EPP = 'https://www.edouardphilippe.fr/programme/'
EP_T = {'justice': 'Justice', 'securite': 'Sécurité', 'immigration': 'Immigration', 'defense': 'Défense', 'travail': 'Travail et salaires',
        'entreprises': 'Entreprises et industrie', 'comptes-publics': 'Finances publiques', 'retraites': 'Retraites', 'ecole': 'École',
        'famille': 'Famille', 'adaptation-climatique': 'Adaptation climatique', 'energie': 'Énergie'}
def EPS(p): return "Site de campagne d'Édouard Philippe, programme « " + EP_T[p] + " » (12/11/2026)"
PH_OLD = 'https://www.edouardphilippe.fr/priorites/'
PHMAP = {('fonction', 'inputs'): ('comptes-publics', "« Ne pas remplacer 1 fonctionnaire sur 3, soit 250 000 postes en moins sur le quinquennat » ; « fusionner ou supprimer des dizaines d'opérateurs, d'agences et de comités publics, et regrouper ou privatiser ceux qui s'enchevêtrent »"),
         ('chomage', 'inputs'): ('travail', "Trois jours de carence pour tous, dans le privé comme dans le public."),
         ('heures_sup', 'inputs'): ('travail', "« au-delà de la 37e heure, l'entreprise ne paiera plus de cotisation patronale »"),
         ('fonds_climat', 'inputs'): ('adaptation-climatique', None),
         ('premier_contrat', 'inputs'): ('retraites', "premier versement de 500 € par l'État dès le premier emploi"),
         ('armees', 'estimates'): ('defense', "« faire passer le service militaire volontaire de 3 000 à 50 000 places par an et porter le nombre de réservistes à 250 000 » ; « porter le nombre de réservistes de 45 000 à 250 000 »"),
         ('ingenieurs', 'inputs'): ('ecole', "« faire passer le nombre d'ingénieurs formés chaque année de 40 000 à 100 000 en cinq ans »"),
         ('regle_or', 'inputs'): ('comptes-publics', "« Inscrire dans la Constitution une « règle d'or » budgétaire adoptée par référendum dès le début du quinquennat » ; « Ramener le déficit de plus de 5 % à 2 % de la richesse nationale à la fin du mandat »"),
         ('etudiants_etrangers', 'estimates'): ('immigration', "« appliquer vraiment la hausse des droits d'inscription prévue pour les étudiants venus hors d'Europe »"),
         ('etudiants_etrangers', 'inputs'): ('immigration', "« vérifier qu'ils ont réellement les moyens de financer leurs études et d'appliquer vraiment la hausse des droits d'inscription prévue pour les étudiants venus hors d'Europe »")}
_vus = set()
for m in C['philippe']['measures']:
    for kind, arr in (('estimates', m['estimates']), ('inputs', (m.get('claude') or {}).get('inputs', []))):
        for o in arr:
            if o['url'].startswith(PH_OLD):
                p, v = PHMAP[(m['id'], kind)]; _vus.add((m['id'], kind))
                o['url'] = EPP + p; o['source'] = EPS(p)
                if v: o['value'] = v
assert _vus == set(PHMAP), set(PHMAP) - _vus
assert PH_OLD not in json.dumps(D), "adresse /priorites/ restante (Philippe)"
C['philippe']['sim']['droits_inscription']['note'] = "« Appliquer vraiment » la hausse des droits d'inscription des étudiants venus hors d'Europe (exonérations supprimées, même lecture que Retailleau)"
# (1a) famille : « par enfant » non redit le 12/11, pas de paramètre contraire ; fiche inchangée
CIT_PH350 = "Verser une allocation familiale de 350 € par mois dès le premier enfant."
m = M('philippe', 'famille'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (0, 0, 0)
m['estimates'].append({"source": EPS('famille'), "year": 2026, "value": "« " + CIT_PH350 + " » ; « Elle atteindra 350 € pour les plus modestes et sera dégressive avec le revenu. »", "low_md": None, "high_md": None, "url": EPP + 'famille'})
k['inputs'].append({"label": "Mesure redite (12/11/2026)", "value": "« " + CIT_PH350 + " » (« par enfant » non redit ; « 350 euros par mois et par enfant » sur la page du 8/10, toujours en ligne)", "source": EPS('famille'), "url": EPP + 'famille'})
k['note'] += " Page du programme du 12/11/2026 : « 350 € par mois dès le premier enfant », « 350 € pour les plus modestes », dégressive avec le revenu ; elle ne redit pas « par enfant », que la page du 8/10 (toujours en ligne) écrit : aucun paramètre contraire publié, lecture inchangée."
# (1b) jeunes parents : champ en déciles, chiffrage du camp inchangé
CIT_PHJP = "Pendant les trois premières années de l'enfant, Édouard Philippe veut supprimer l'impôt sur le revenu des ménages des classes moyennes, du 4e au 6e décile et au début du 7e. Les familles plus aisées qui travaillent auront droit à 3 000 € de réduction d'impôt par an."
m = M('philippe', 'jeunes_parents'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-3, -4.5, -2)
m['proposal'] = "Pendant les 3 premières années de l'enfant : pas d'impôt sur le revenu pour les ménages des classes moyennes (du 4e au 6e décile et au début du 7e), réduction de 3 000 € par an pour les familles plus aisées qui travaillent."
k['inputs'].append({"label": "Champ publié (12/11/2026)", "value": "« " + CIT_PHJP + " »", "source": EPS('famille'), "url": EPP + 'famille'})
k['note'] = "Aucun chiffrage indépendant publié. Champ écrit en déciles sur la page du programme du 12/11/2026 (le 8/10 : exonération sous 3 000 € d'impôt, réduction de 3 000 € au-delà) ; le montant compté est celui du camp (3 Md€), qui ne dépend d'aucun calcul de périmètre de notre part : inchangé."
# (1c) retraites : plus d'Agirc-Arrco ; « faisable »
CIT_PHR = "Généraliser la capitalisation collective à tous les salariés et ouvrir un plan d'épargne retraite à chaque Français."
m = M('philippe', 'retraites'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (1.8, 1.8, 5.8)
m['proposal'] = "Porter progressivement l'âge de départ à 65 ans et la durée de cotisation à 45 ans en moins de dix ans (départs anticipés maintenus pour raisons de santé et carrières longues) ; capitalisation collective généralisée à tous les salariés, plan d'épargne retraite pour chaque Français."
a0 = "capitalisation alimentée par les excédents de l'Agirc-Arrco : 0 si le fonds reste une administration publique (classement non publié), sinon au plus ≈ −1,4"; assert k['formula'].count(a0) == 1, k['formula']
k['formula'] = k['formula'].replace(a0, "capitalisation collective généralisée à tous les salariés, « sans hausse des cotisations » (programme du 12/11/2026) : financement et classement du fonds non publiés, 0")
k['inputs'].append({"label": "Mécanisme publié (12/11/2026)", "value": "« " + CIT_PHR + " » ; « Confier la gestion du système de retraites aux partenaires sociaux une fois les retraites revenues à l'équilibre. »", "source": EPS('retraites'), "url": EPP + 'retraites'})
VB('philippe', 'retraites', SC, FA, "Par la loi ; capitalisation alimentée par les réserves de l'Agirc-Arrco, régime complémentaire géré par les partenaires sociaux : accord de ceux-ci.",
   "Par la loi ; financement de la capitalisation collective généralisée à tous les salariés " + FNP[len('financement '):] + ".")
MISS_ADD('philippe', "durée du RSA limitée pour inciter à la reprise du travail (programme du 12/11/2026 : durée non publiée ; même base que le RSA limité à trois ans de Zemmour dès qu'une durée est publiée)")
# (2) Zemmour, entretien franceinfo du 12/11 (« Nos services publics »), article de franceinfo :
#     - « Je vais recruter 40 000 gardiens de prison parce que je veux construire très rapidement 100 000 places de prison en préfabriqué » :
#       même plan que la fiche « prisons » (les gardiens servent les places). Valeur commune des fiches prisons : coût annuel complet d'un
#       détenu (32 000 €, personnel compris), compté pour chaque place, chez les quatre candidats qui proposent des places ; les 40 000
#       surveillants au barème des recrutements publics (40 000 × 61,6 k€ × 70 % ≈ 1,7 Md€) sont une part de ce coût (3,2 Md€ pour 100 000
#       places) : pas d'ajout, sinon le personnel serait compté deux fois et chez lui seul. 100 000 places gardées (citation de l'article et
#       site de campagne) ; 200 000 dans les directs de franceinfo, RTL et BFMTV : registre.
#     - 800 000 postes : règle publiée « un tiers des départs à la retraite ne sont pas remplacés » ; chiffrage selon la règle commune inchangé.
#     - Revenu des médecins retraités qui reprennent une activité « dispensé d'impôt sur le revenu » : plafond et durée non publiés, non compté.
FIZ = 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-eric-zemmour-souhaite-supprimer-800-000-postes-dans-la-fonction-publique_8279303.html'
FIZ_S = "franceinfo, « Nos services publics », entretien d'É. Zemmour (12/11/2026)"
CIT_Z40 = "Je vais recruter 40 000 gardiens de prison parce que je veux construire très rapidement 100 000 places de prison en préfabriqué"
m = M('zemmour', 'prisons'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-3.2, -9.0, -1.6)
m['proposal'] = "Recruter 40 000 gardiens de prison et construire très rapidement 100 000 places de prison supplémentaires, en préfabriqué."
m['estimates'].append({"source": FIZ_S, "year": 2026, "value": "« " + CIT_Z40 + " »", "low_md": None, "high_md": None, "url": FIZ})
k['inputs'].append({"label": "Proposition redite (12/11/2026)", "value": "« " + CIT_Z40 + " »", "source": FIZ_S, "url": FIZ})
k['note'] += (" 40 000 gardiens de prison (franceinfo, 12/11/2026) : ils servent les places du même plan ; le coût annuel d'un détenu (32 000 €, la même valeur pour"
              " les quatre candidats) comprend le personnel : au barème des recrutements publics, 40 000 × 61,6 k€ × 70 % ≈ 1,7 Md€, compris dans les 3,2 Md€ comptés"
              " pour 100 000 places, sans ajout (pas de double compte).")
m = M('zemmour', 'fonctionnaires'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (17.2, 3.2, 24.6)
CIT_Z13 = "Un tiers des départs à la retraite ne sont pas remplacés"
m['estimates'].append({"source": FIZ_S, "year": 2026, "value": "800 000 postes non renouvelés : « " + CIT_Z13 + " »", "low_md": None, "high_md": None, "url": FIZ})
k['note'] += " Règle redite le 12/11/2026 (franceinfo) : « " + CIT_Z13 + " », pour 800 000 postes ; chiffrage selon la règle commune des plans de postes, inchangé (la borne basse de la règle commune est déjà un départ sur trois non remplacé)."
MISS_ADD('zemmour', "revenu des médecins retraités qui reprennent une activité dispensé d'impôt sur le revenu (franceinfo, 12/11/2026 : revenu visé, plafond et durée non publiés)")
# (3) Retailleau, livret « Reprendre le contrôle de l'immigration » (site de campagne, 12/11) et entretien franceinfo du 12/11 :
#     - moyens de la lutte contre l'immigration irrégulière portés « de 1,6 à environ 4 milliards d'euros par an » : ligne ≥ 1 Md€ d'un budget
#       publié → fiche ; dépense sans chiffrage indépendant : chiffre du camp, bornes ±50 % ; niveau visé à l'horizon 2032 sans étapes publiées :
#       70 % en 2030 (règle des objectifs en niveau, comme la fraude du même plan). Le tableau du livret (10,1 Md€ « nets ») n'a pas de ligne de
#       dépense : les moyens nouveaux y sont dits « financés par les mesures du livret qui vont au-delà des hypothèses prudentes du chiffrage » ;
#       la fiche « Référendum immigration » compte des économies tirées d'études indépendantes : la dépense est comptée une seule fois, ici.
#     - 40 000 places de prison (franceinfo et BFMTV, deux médias indépendants, 12/11) au lieu des 10 000 du plan : fiche « Peines planchers »
#       recalculée au gabarit commun des fiches prisons (Le Pen, Lisnard, Zemmour : fonctionnement compté, construction en borne basse, moitié des
#       places en borne haute) ; 4 000 années de détention des peines planchers gardées dans les trois valeurs.
#     - Ademe supprimée, missions confiées aux régions : agence nommée dont les missions sont reprises → 0, hors de la valeur commune (note).
#     - Titre de séjour doublé (350 → 700 €), taxe de naturalisation à 1 000 € : base officielle (titres délivrés et renouvelés, naturalisations)
#       sous 1 Md€ ; ligne du camp (0,5 Md€ en 2032) déjà listée non comptée. « Un peu moins de 2 milliards » pour recruter des magistrats :
#       horizon et nombre de postes non publiés → liste « non comptée » (comme les 3 000 magistrats et greffiers d'Attal, comptés au barème
#       commun dès qu'un nombre est publié).
LIV_R = "https://www.avecretailleau.fr/api/media/file/LR_Reprendre%20le%20contro%CC%82le%20de%20l'immigration%20v111126-3.pdf"
LIV_RS = "avecretailleau.fr, livret « Reprendre le contrôle de l'immigration » (novembre 2026, en ligne le 12/11)"
R125 = 'https://www.avecretailleau.fr/projet/mesure/faire-du-depart-force-et-immediat-la-regle'
R125_S = "avecretailleau.fr, mesure « Faire du départ forcé et immédiat la règle » (12/11/2026)"
CIT_R16 = "Moyens portés de 1,6 à environ 4 milliards d'euros par an; une journée de rétention coûte 602 euros selon la Cour des comptes; cette dépense rend possibles chaque année des économies cinq fois supérieures"
CIT_R10 = "Résultat : 10 milliards d'euros d'économies nettes par an à l'horizon 2032 - une fois intégralement payé le réarmement de la lutte contre l'immigration illégale (budget porté de 1,6 à environ 4 milliards d'euros par an, proposition 12)."
ADD('retailleau', {'id': 'lutte_irreguliere', 'theme': 'immigration', 'title': "Lutte contre l'immigration irrégulière : de 1,6 à 4 Md€ par an",
  'proposal': "Porter les moyens de la lutte contre l'immigration irrégulière (contrôles à l'entrée, rétention, éloignements) de 1,6 à environ 4 Md€ par an ; rétention jusqu'à 24 mois pour les sortants de prison et les profils dangereux.",
  'claimed': "≈ 2,4 Md€ de dépense en plus par an (niveau 2032)", 'claimed_md': -2.4,
  'estimates': [{"source": R125_S, "year": 2026, "value": "« " + CIT_R16 + " »", "low_md": -2.4, "high_md": -2.4, "url": R125}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi de finances ; " + FNP + ".",
  'claude': {'id': 'lutte_irreguliere', 'central': -1.7, 'low': -2.5, 'high': -0.8, 'method': 'camp',
    'formula': "Ligne de dépense publiée (≥ 1 Md€) : 4 − 1,6 = 2,4 Md€ par an, niveau visé à l'horizon 2032 sans étapes publiées → 70 % en 2030 (règle des objectifs en niveau, comme la fraude du même plan) ≈ −1,7 ; aucun chiffrage indépendant : chiffre du camp, bornes ±50 % (−2,5 à −0,8)",
    'inputs': [{"label": "Dépense publiée", "value": "« " + CIT_R16 + " »", "source": R125_S, "url": R125},
               {"label": "Chiffrage du livret (annexe 2)", "value": "« " + CIT_R10 + " »", "source": LIV_RS, "url": LIV_R}],
    'note': "Le tableau du livret (10,1 Md€ d'économies « nettes » en 2032) n'a pas de ligne de dépense : les moyens nouveaux y sont dits « financés par les mesures du livret qui vont au-delà des hypothèses prudentes du chiffrage ». La fiche « Référendum immigration » compte des économies tirées d'études indépendantes (prestations 2,7, asile 1,2), hors de ce tableau : la dépense est comptée une fois, ici."}})
FIR = 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-bruno-retailleau-veut-economiser-300-000-postes-dans-la-fonction-publique-grace-a-l-intelligence-artificielle_8279522.html'
FIR_S = "franceinfo, « Nos services publics », entretien de B. Retailleau (12/11/2026)"
BFMR = 'https://www.bfmtv.com/politique/elections/presidentielle/direct-presidentielle-2027-jean-luc-melenchon-estime-que-la-droite-a-enfin-un-candidat-qui-ressemble-a-quelque-chose-avec-teddy-riner_LN-202611120185.html'
BFMR_S = "BFMTV, direct présidentielle du 12/11/2026"
m = M('retailleau', 'securite'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-0.45, -1.2, -0.1)
m['proposal'] = "Peines minimales obligatoires inscrites dans un « pacte constitutionnel » ; 40 000 places de prison supplémentaires."
m['estimates'] += [{"source": FIR_S, "year": 2026, "value": "« Bruno Retailleau veut également construire 40 000 places de prison supplémentaires. »", "low_md": None, "high_md": None, "url": FIR},
                   {"source": BFMR_S, "year": 2026, "value": "« créer 40.000 places de prison »", "low_md": None, "high_md": None, "url": BFMR}]
k.update(central=-1.4, low=-3.7, high=-0.8,
  formula="Même règle que Le Pen (30 000 places), Lisnard (20 000 places) et Zemmour (100 000 places), construction exclue : 40 000 places × 32 k€ de coût annuel d'un détenu ≈ 1,28 + 4 000 années de détention des peines planchers × 32 k€ ≈ 0,13 → −1,4 ; borne basse avec la construction : 370 k€ la place (Sénat, cité par Montaigne) × 40 000 sur 5 ans ≈ 2,96 + moitié des places ouvertes ≈ 0,64 + 0,13 → −3,7 ; borne haute : moitié des places ouvertes en 2030 et peines planchers (−0,8)")
k['inputs'].append({"label": "Places publiées (12/11/2026)", "value": "40 000 places de prison supplémentaires (franceinfo ; BFMTV : « créer 40.000 places de prison »)", "source": FIR_S, "url": FIR})
a0 = "Construction exclue de la valeur centrale, comptée en borne basse comme dans les autres fiches prisons."; assert k['note'].startswith(a0)
k['note'] = k['note'].replace(a0, a0 + " 40 000 places depuis le 12/11/2026 (franceinfo et BFMTV ; 10 000 dans le plan du 12/10).")
m = M('retailleau', 'etat'); k = m['claude']
m['estimates'].append({"source": FIR_S, "year": 2026, "value": "« Bruno Retailleau dit également vouloir supprimer plusieurs agences, dont l'Agence de l'environnement et de la maîtrise de l'énergie (Ademe), dont il confiera les missions aux régions. »", "low_md": None, "high_md": None, "url": FIR})
k['note'] += " Ademe supprimée, missions confiées aux régions (franceinfo, 12/11/2026) : agence nommée dont les missions sont reprises, 0 hors de la valeur commune des agences (règle commune)."
MISS_ADD('retailleau', "recrutement de procureurs, juges d'instruction et greffiers (« un peu moins de 2 milliards », franceinfo, 12/11/2026 : horizon et nombre de postes non publiés), titre de séjour doublé (350 → 700 €) et taxe de naturalisation portée à 1 000 € (livret du 12/11/2026 : recettes sous 1 Md€ ; ligne du camp de 0,5 Md€ en 2032 déjà listée)")
# (4) Attal : suspension pendant deux ans de l'imposition des plus-values de cession des résidences secondaires (C. Géraud, responsable de la
#     communication et du porte-parolat de sa campagne depuis le 3/09 (LCP), RCF, 12/11) : mesure temporaire, dates non publiées ; si elle
#     commence avec la première loi de finances du mandat (2028), elle s'achève avant 2030 : aucun effet sur le solde de 2030, non comptée.
#     Banque nationale d'investissement dans le logement : la citation du candidat (franceinfo, reprise par Batiactu le 13/11) ne la réserve pas
#     aux jeunes : texte de la liste corrigé.
MISS('attal', "banque nationale d'investissement qui prendrait en charge la moitié de l'emprunt des jeunes pour se loger (franceinfo, 12/11/2026 ; public, plafond, taux et coût non publiés)",
     "banque nationale d'investissement dans le logement qui financerait la moitié du prix du bien, l'acquéreur n'empruntant que sur l'autre moitié (franceinfo, 12/11/2026 ; public, plafond, taux et coût non publiés)")
MISS_ADD('attal', "suspension pendant deux ans de l'imposition des plus-values de cession des résidences secondaires (porte-parole de campagne, RCF, 12/11/2026 : mesure temporaire, dates non publiées ; achevée avant 2030 si elle commence avec la première loi de finances du mandat, sans effet sur le solde de 2030)")
# (5) Mélenchon : rémunération des élèves de l'enseignement professionnel « supérieur[e] au seuil de pauvreté » dès 16 ans (franceinfo, 12/11) :
#     absente du programme écrit ; montant et lien avec la garantie d'autonomie (réservée aux jeunes détachés du foyer fiscal) non publiés.
MISS_ADD('melenchon', "rémunération au-dessus du seuil de pauvreté pour tous les élèves de l'enseignement professionnel dès 16 ans (franceinfo, 12/11/2026 : montant et articulation avec la garantie d'autonomie non publiés)")
m = M('melenchon', 'jeunes'); m['claude']['note'] += " Le 12/11/2026 (franceinfo), le candidat vise aussi une rémunération « supérieur[e] au seuil de pauvreté » pour tous les élèves de l'enseignement professionnel dès 16 ans : montant et articulation avec la garantie d'autonomie non publiés, non comptée."
# (6) Glucksmann : hausse des enseignants redite (franceinfo, 12/11) : source ajoutée, chiffrage inchangé.
FIG = 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-2027-je-ne-veux-pas-d-une-societe-ou-les-grands-medias-sont-controles-par-quelques-oligarques-assure-raphael-glucksmann_8279636.html'
FIG_S = "franceinfo, « Nos services publics », entretien de R. Glucksmann (12/11/2026)"
m = M('glucksmann', 'ecole'); assert (m['claude']['central'], m['claude']['low'], m['claude']['high']) == (-4.2, -6.0, -2.7)
m['estimates'].append({"source": FIG_S, "year": 2026, "value": "« Il propose une augmentation des salaires des enseignants allant jusqu'à 25% en milieu de carrière et de 10% minimum pour l'ensemble des enseignants » ; coût « estimé à 6 milliards d'euros » (estimation non attribuée par le média)", "low_md": None, "high_md": None, "url": FIG})
# (7) Lisnard : fonds souverain pour l'épargne retraite des épargnants qui ne veulent pas la confier à des acteurs privés (Rencontres de
#     l'Avenir, 6/11, compte rendu de Nouvelle Énergie du 13/11) : opération financière, note.
m = M('lisnard', 'retraites'); m['claude']['note'] += " Fonds souverain pour les épargnants qui ne veulent pas confier leur épargne retraite à des acteurs privés (Nouvelle Énergie, compte rendu du 13/11/2026 des Rencontres de l'Avenir du 6/11) : opération financière, sans effet direct sur le solde."
D['asof'] = '13 novembre 2026'

# --- review 50 : revue du 14/11 (14/11/2026) ; registre S282, S300 (résolus ou mis à jour), S017, S106, S161, S208, S299, S303, S304, S311 et suivants
# Décisions du 14/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 13 au 14/11, sources ouvertes le 14/11).
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 14/11 ; Ifop pour LCI (terrain achevé le 29/10) sort de la fenêtre de
#     15 jours ; OpinionWay pour CNews (terrain du 10 au 12/11, notice 10371) entre, chaque score des hypothèses 1 et 2 vérifié sur la notice
#     (colonne « Publié ») ; Toluna Harris Interactive (10362) et Cluster17 (10368) gardés. Ordre des candidats inchangé.
# (2) Mélenchon : plan d'investissement « Textile » (melenchon2027.fr, publié le 12/11, modifié le 13/11) : colonne « Investissements
#     supplémentaires de l'État » = 240 M€ par an, ajoutée à la fiche « Planification écologique » selon sa règle (somme des colonnes « État »
#     des plans publiés, ligne à ligne ; une enveloppe vaut son montant) : −13,2 → −13,5 (borne basse −13,4 → −13,6 ; borne haute inchangée).
#     Non comptés, comme dans les deux autres plans : colonne « pôle public bancaire, redéploiements de la PAC et autres acteurs » (450 M€ par
#     an) ; critères de la commande publique d'habillement et bonus-malus sur les vêtements (paramètres non publiés). Plans automobile et santé
#     modifiés les 12 et 13/11 : paramètres relus, inchangés ; dates des sources mises à jour.
PTEX = 'https://melenchon2027.fr/plans-investissement/textile/'
PTEX_S = "La France insoumise, plan d'investissement textile (12/11/2026, modifié le 13/11)"
TEX = [("Relocaliser une filière d'habillement grand public (dont lin et chanvre 30, transformation, filature, tissage et ennoblissement 50, confection 30)", 110),
       ("Bifurcation circulaire du secteur (écoconception, réparation, réemploi, recyclage)", 20), ("Textiles professionnels et collectifs", 70),
       ("Textiles techniques", 10), ("Recherche et développement", 20), ("Formation", 10)]
st = sum(v for _, v in TEX) / 1e3; assert round(st, 2) == 0.24
m = M('melenchon', 'planification'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-13.2, -13.4, -10.0)
pc, pl = round(-(12.01 + 1.37 + st - 0.155), 1), round(-(12.01 + 1.37 + st), 1); assert (pc, pl) == (-13.5, -13.6), (pc, pl)
a0 = "BTP et logement 12,01 Md€ par an + automobile 1,37 Md€ par an = 13,38 ; moins la part de l'hébergement d'urgence, comptée dans la fiche « Logements d'urgence » (10 000 logements d'hébergement d'urgence par an sur 200 000 logements publics : 3,1 × 5 % ≈ 0,16) ≈ −13,2 Md€ ; borne basse : sans ce retrait (−13,4)"
assert k['formula'].count(a0) == 1, k['formula']
k['formula'] = k['formula'].replace(a0, "BTP et logement 12,01 Md€ par an + automobile 1,37 Md€ par an + textile 0,24 Md€ par an = 13,62 ; moins la part de l'hébergement d'urgence, comptée dans la fiche « Logements d'urgence » (10 000 logements d'hébergement d'urgence par an sur 200 000 logements publics : 3,1 × 5 % ≈ 0,16) ≈ −13,5 Md€ ; borne basse : sans ce retrait (−13,6)")
k.update(central=pc, low=pl)
m.update(proposal="Plans d'investissement de l'État publiés ligne à ligne : BTP et logement (12 Md€ par an : 200 000 logements publics, 700 000 isolations, chaudières, bâtiments publics), automobile (1,4 Md€ par an) et textile (0,24 Md€ par an : lin et chanvre, confection, réemploi, textiles professionnels) ; le reste par un pôle public bancaire.",
         claimed="12 Md€ par an (BTP et logement) + 1,4 Md€ par an (automobile) + 0,24 Md€ par an (textile) de l'État ; 10 Md€ en 2027 (note LFI du 14/10/2026)", claimed_md=-13.6)
m['estimates'].append({"source": PTEX_S, "year": 2026, "value": "« Les investissements totaux, de l’État et du pôle public bancaire, représentent 3,45 milliards d’euros sur le quinquennat. » ; tableau (en millions d’euros par an), colonne « Investissements supplémentaires de l’État » : « Total par an 240 »", "low_md": -0.24, "high_md": -0.24, "url": PTEX})
i0 = next(i for i, x in enumerate(k['inputs']) if x['label'].startswith('Plan automobile'))
k['inputs'].insert(i0 + 1, {"label": "Plan textile, colonne « État » (M€ par an)", "value": " ; ".join(f"{a} {v}" for a, v in TEX) + " ; total 240 (colonne « pôle public bancaire, redéploiements de la PAC et autres acteurs » : 450, non comptée)", "source": PTEX_S, "url": PTEX})
a0 = "Seuls deux plans d'investissement sont publiés au 8/11/2026 (page « Les plans d'investissement productif »)."; assert k['note'].count(a0) == 1
k['note'] = k['note'].replace(a0, "Trois plans d'investissement sont publiés au 14/11/2026 : BTP et logement, automobile, textile (page « Les plans d'investissement productif »). Plan textile : colonne « pôle public bancaire, redéploiements de la PAC et autres acteurs » (450 M€ par an) non comptée, comme le pôle public bancaire des autres plans ; critères environnementaux de la commande publique d'habillement et bonus-malus sur les vêtements : paramètres non publiés, non comptés.")
_DT = {"plan d'investissement automobile (10/10/2026, modifié le 16/10)": "plan d'investissement automobile (10/10/2026, modifié le 12/11)",
       "plan santé (30/10/2026, modifié le 4/11)": "plan santé (30/10/2026, modifié le 13/11)"}
_nd = 0
for m in C['melenchon']['measures']:
    for o in m['estimates'] + (m.get('claude') or {}).get('inputs', []):
        for a, b in _DT.items():
            if a in o.get('source', ''): o['source'] = o['source'].replace(a, b); _nd += 1
assert _nd == 6, _nd
# (3) Le Pen, salon du Made in France (franceinfo, 13/11) : « priorité nationale dans la commande publique », sans mécanisme, seuil ni part
#     réservée publiés : aucune dépense ni recette publiée → liste « non comptée » (même lecture que le « Buy European Act » de Glucksmann, fiche
#     « Préférence européenne », non chiffrable : achats publics encadrés par le droit de l'Union). Ukraine : aide financière maintenue six mois
#     après l'élection, puis arrêtée (franceinfo avec l'AFP, 13/11, qui rappelle sa déclaration d'octobre) : précision ajoutée à la ligne « non
#     comptée » (niveau non publié, même lecture que la hausse de l'aide de Glucksmann) ; Vie quotidienne : bloc « review 50 » de life.py.
MISS_ADD('le-pen', "priorité nationale dans la commande publique (franceinfo, 13/11/2026 : « La commande publique, c'est 200 milliards d'euros par an » selon la candidate ; mécanisme, seuil et part réservée non publiés ; même lecture que le « Buy European Act » de Glucksmann, achats publics encadrés par le droit de l'Union européenne)")
MISS('le-pen', "selon la candidate, 15/10/2026 ; niveau non publié,", "selon la candidate, 15/10/2026 ; aide financière maintenue six mois après l'élection puis arrêtée, rappelle franceinfo le 13/11/2026 ; niveau non publié,")
# (4) Attal, émission de LCI avec l'U2P (12/11, direct de TF1 Info lu en entier) :
#     - allocation sociale unique « plafonnée à 75 % du SMIC maximum » : fiche, même méthode que les mesures du même type. Retailleau (aides
#       plafonnées à 70 % du SMIC) : le plafond n'est pas compté, son seul chiffrage (iFRAP) portant sur un autre dispositif ; seule la baisse de
#       30 % de l'allocation fusionnée, paramètre publié, l'est. Attal ne publie ni les aides fusionnées ni d'autre paramètre : non chiffrable,
#       comme Lisnard (plafond non publié), fourchette indicative en note ; verdict « faisable » (loi ; aides fusionnées non publiées) ;
#     - « droit au brut » : gain au salaire médian « autour de 200-250 euros » (250 € sur son site) : simulateur au montant minimal de la
#       fourchette (200 €, règle commune) ; 5 Md€ d'économies par la durée d'indemnisation du chômage (fiche « Heures sup et chômage » : source
#       ajoutée) ; coût de 40 Md€ (La Dépêche, 3/11, chiffre non attribué) : rien de compté (registre) ;
#     - retraites pilotées par la durée de cotisation, paramètres confiés aux partenaires sociaux : source ajoutée, paramètres non publiés.
TF1U = 'https://www.tf1info.fr/politique/elections/presidentielle/direct-video-gabriel-attal-face-aux-petits-patrons-suivez-l-emission-sur-lci-en-collaboration-avec-l-u2p-2475506.html'
TF1U_S = "TF1 Info, direct de l'émission de LCI avec l'U2P, « Gabriel Attal face aux petits patrons » (12/11/2026)"
CIT_A75 = "favorable à ce qu'on puisse avoir une allocation sociale unique, plafonnée à 75 % du SMIC maximum"
IFRAP_ASU = 'https://www.ifrap.org/emploi-et-politiques-sociales/12-34-milliards-deuros-deconomies-les-differents-scenarios-dun-plafonnement-dune-allocation-sociale-unique-par-rapport'
ADD('attal', {'id': 'allocation', 'theme': 'social', 'title': "Allocation sociale unique", 'proposal': "Allocation sociale unique plafonnée à 75 % du SMIC au plus ; aides fusionnées non publiées.",
  'claimed': "Non chiffré", 'claimed_md': None,
  'estimates': [{"source": TF1U_S, "year": 2026, "value": "Gabriel Attal se dit « " + CIT_A75 + " »", "low_md": None, "high_md": None, "url": TF1U},
                {"source": "iFRAP", "year": 2024, "value": "Plafond à 100 % du SMIC : ~12 Md€ ; à 70 % : ~34 Md€ (allocation unique versée en crédit d'impôt, autre dispositif)", "low_md": 12, "high_md": 34, "url": IFRAP_ASU}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi ; aides fusionnées et modalités du plafond non publiées.",
  'claude': {'id': 'allocation', 'central': 0, 'low': 0, 'high': 0, 'method': 'médiane',
    'formula': "Non chiffrable : aides fusionnées non publiées ; le plafond de 75 % du SMIC n'est pas compté, son seul chiffrage (iFRAP, 12 à 34 Md€ selon le plafond) portant sur un autre dispositif (même lecture que le plafond à 70 % du SMIC de Retailleau et l'allocation unique de Lisnard)",
    'inputs': [{"label": "Mesure publiée (12/11/2026)", "value": "« " + CIT_A75 + " »", "source": TF1U_S, "url": TF1U},
               {"label": "Économies selon le plafond", "value": "12 (100 % SMIC) à 34 Md€ (70 %)", "source": "iFRAP", "url": IFRAP_ASU},
               {"label": "Minima sociaux", "value": "30,6 Md€ en 2022", "source": "DREES (Banque des Territoires)", "url": "https://www.banquedesterritoires.fr/minima-sociaux-le-rsa-et-laah-ont-coute-chacun-12-milliards-deuros-en-2022"}],
    'note': "Indicatif : +12 à +34 Md€ selon le plafond (scénarios iFRAP, allocation unique versée en crédit d'impôt, autre dispositif) ; aides fusionnées non publiées"}})
sa = C['attal']['sim']
sa['minima_sociaux'] = sa['minima_sociaux'].rstrip() + " Allocation sociale unique plafonnée à 75 % du SMIC au plus : aides fusionnées non publiées, baisse possible non calculée ici."
sn = sa['salaire_net']; assert sn['points'] == [[2238, 250]], sn['points']
sn['points'] = [[2238, 200]]
a0 = "250 €/mois nets de plus au salaire médian (2 238 € net, Insee ; 2 200 € selon le candidat)"; assert _nb(sn['note']).count(_nb(a0)) == 1, sn['note']
sn['note'] = _nb(sn['note']).replace(_nb(a0), "un gain « autour de 200-250 euros » nets par mois au salaire médian selon le candidat (12/11/2026 ; 250 € sur son site) : montant minimal retenu, 200 € au salaire médian (2 238 € net, Insee ; 2 200 € selon le candidat)")
MISS('attal', "250 € nets de plus par mois au salaire médian dès 2027, financés par des économies sur l'assurance chômage et les indemnités journalières",
     "250 € nets de plus par mois au salaire médian dès 2027 selon son site, « autour de 200-250 euros » le 12/11/2026, financés par des économies sur l'assurance chômage, dont 5 Md€ par la durée d'indemnisation, et sur les indemnités journalières")
m = M('attal', 'travail')
m['estimates'].append({"source": TF1U_S, "year": 2026, "value": "Réforme de l'assurance chômage, durée d'indemnisation réduite : « Ça permet de faire 5 milliards d'euros d'économie et en plus d'inciter davantage à leur prise d'activité »", "low_md": None, "high_md": None, "url": TF1U})
m = M('attal', 'retraites'); assert m['verdict'] == 'faisable'
m['estimates'].append({"source": TF1U_S, "year": 2026, "value": "« Je propose qu'on pilote notre système de retraite non plus par l'âge légal de départ, mais par la durée de cotisation » ; « Je veux confier les paramètres de ce nouveau système aux partenaires sociaux »", "low_md": None, "high_md": None, "url": TF1U})
m['claude']['note'] += " Pilotage par la durée de cotisation et paramètres confiés aux partenaires sociaux (LCI, 12/11/2026) : paramètres toujours non publiés ; la réforme passe par la loi, la gestion confiée ensuite aux partenaires sociaux n'en est pas une condition (même lecture que Philippe)."
# (5) Lisnard, compte rendu officiel de Nouvelle Énergie (13/11) du DLive du 10/11 : masse salariale publique réduite « d'au moins 12 %, avec un
#     objectif de 20 % », sans horizon ni nombre de postes : note de la fiche « Fonctionnaires et agences », chiffrage selon la règle commune
#     inchangé (400 000 postes publiés) ; échelon obligatoire de retraite par capitalisation, complémentaire : note de la fiche retraites ; plan de
#     réforme des retraites annoncé « avant la fin de l'année » (registre).
NE_DL = 'https://www.unenouvelleenergie.fr/dlive-david-lisnard-lance-son-nouveau-rendez-vous-mensuel-avec-les-francais/'
NE_DL_S = "Nouvelle Énergie, compte rendu du DLive du 10/11/2026 (13/11/2026)"
m = M('lisnard', 'fonction'); k = m['claude']
k['inputs'].append({"label": "Objectif redit (10/11/2026)", "value": "« Réduire la masse salariale publique d’au moins 12 %, avec un objectif de 20 %. »", "source": NE_DL_S, "url": NE_DL})
k['note'] = (k.get('note') or '') + " Masse salariale publique réduite « d’au moins 12 %, avec un objectif de 20 % » (Nouvelle Énergie, 13/11/2026) : horizon et nombre de postes non publiés ; chiffrage selon la règle commune inchangé (400 000 postes publiés)."
m = M('lisnard', 'retraites')
m['claude']['note'] += " Échelon obligatoire de retraite par capitalisation, « complémentaire au système actuel », et plan de réforme des retraites annoncé « avant la fin de l’année » (Nouvelle Énergie, compte rendu du 13/11/2026 du DLive du 10/11) : taux et financement non publiés, coût de transition non chiffré."
# (6) Glucksmann : « Buy European Act » redit au salon du Made in France (franceinfo, 14/11) : source ajoutée à la fiche « Préférence
#     européenne » ; tract « dix propositions pour sortir de la crise » (franceinfo, 14/11 ; texte non publié, trois propositions citées, déjà
#     dans les données) : source ajoutée aux fiches SMIC et chèque énergie, chiffrages inchangés.
FI_MIF = 'https://www.franceinfo.fr/elections/presidentielle-2027-raphael-glucksmann-et-teddy-riner-attendus-au-salon-du-made-in-france_8282213.html'
FI_TRACT = 'https://www.franceinfo.fr/replay-radio/le-brief-politique/info-franceinfo-raphael-glucksmann-va-diffuser-ce-week-end-un-tract-presentant-dix-propositions-pour-sortir-de-la-crise_8261228.html'
FI_TRACT_S = "franceinfo, « Le brief politique », tract de dix propositions de R. Glucksmann (14/11/2026)"
M('glucksmann', 'industrie')['estimates'].append({"source": "franceinfo, direct du salon du Made in France (14/11/2026)", "year": 2026, "value": "« Au salon du Made in France, Raphaël Glucksmann plaide pour un \"Buy European Act\" qui réserverait les marchés européens \"aux productions européennes\". »", "low_md": None, "high_md": None, "url": FI_MIF})
for mid in ('smic', 'cheque_energie'):
    M('glucksmann', mid)['estimates'].append({"source": FI_TRACT_S, "year": 2026, "value": "« Dans le document figure une hausse du Smic à 1 700 euros net, l'abrogation de Parcoursup, ou encore, une aide d'urgence face au prix des carburants et de l'énergie. » (montant de l'aide non redit)", "low_md": None, "high_md": None, "url": FI_TRACT})
# (7) Retailleau : « une centaine » d'écoles autonomes (Public Sénat, 12/11, paraphrase) : son site dit toujours « Créer mille écoles autonomes »
#     (page mise à jour le 24/09) : rien de changé (registre) ; 300 000 postes « dont » IA (Public Sénat, paraphrase) : fiche inchangée (S303) ;
#     IA à l'hôpital, « l'équivalent de 6 000 postes de médecins » : sans effet chiffrable sur le solde, registre (S304). Philippe : entretien
#     franceinfo du 12/11 conforme aux fiches (registre) ; réunion de Toulouse du 14/11 : rien de publié. Zemmour : rien de nouveau (S301).
#     SMIC : décret du 1er décembre non publié au Journal officiel du 14/11 (S299).
D['asof'] = '14 novembre 2026'
# --- review 51 : revue du 16/11 (16/11/2026) ; registre S106, S138, S205, S261, S275, S281, S299, S301, S307 (mis à jour), S318 à S321
# Décisions du 16/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 14 au 16/11, sources ouvertes le 16/11).
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 16/11, mêmes trois vagues (aucune notice nouvelle depuis le 12/11) ;
#     vague Elabe pour BFMTV et La Tribune Dimanche (12-13/11) sans notice : registre (S318), intégrée dès la notice.
# (2) Zemmour, « 40 centimes » (S281) : le simulateur combienjegagne.fr qui décompose la baisse (un tiers de l'accise + fin des CEE) est
#     « édité par Sarah Knafo » et « a pour objet d'informer les citoyens sur les propositions de Sarah Knafo » (mentions légales) ; il
#     n'est pas lié depuis le site de campagne du candidat (ericzemmour.fr) et figure dans le menu de parti-reconquete.fr parmi les sites de
#     S. Knafo (sarahknafo.fr, budget2027.fr). Règle « qui parle pour un candidat » (S074) : S. Knafo ne parle pas pour lui sans reprise ; le
#     site du candidat n'écrit que « 40 centimes de baisse de taxes ». Fiche et simulateur inchangés (lecture du 11/11), registre détaillé.
#     Plan de 280 Md€ (JDD, 15/11, non ouvert ; reprises sans citation) : rien de compté (S275). Impôts de production : S008 inchangé.
# (3) Le Pen, « Brevet présidentiel » de LCP (15/11 ; article de LCP qui rapporte précisément ses propos datés, média reconnu) :
#     - APL maintenues, réservées « aux Français et aux étrangers ayant travaillé cinq ans en équivalent temps plein en France » : la condition
#       est celle de l'étude déjà comptée dans la fiche « Priorité nationale » (Institut Montaigne 2024, RSA, prime d'activité, AAH et aides au
#       logement après cinq ans de travail, 2,6 Md€ ; même étude de la même condition que Retailleau, règle « aides réservées ») : chiffrage
#       inchangé, source et note ajoutées ; simulateur : APL perdues selon la même condition que les minima (`lt5w`), plus « réservées aux
#       Français ». Vie quotidienne : life.py.
#     - permis gratuit « pour les jeunes qui n'ont pas de casier judiciaire » : précision de la ligne « non comptée » (dépense de moins de 1 Md€) ;
#     - climatisation de toutes les écoles, des Ehpad et des hôpitaux : calendrier et coût non publiés, liste « non comptée » (même lecture que
#       la climatisation des lieux accueillant des personnes fragiles de Philippe).
LCP_BP = 'https://lcp.fr/actualites/permis-gratuit-apl-climatisation-des-ecoles-marine-le-pen-passe-son-brevet-presidentiel'
LCP_BP_S = "LCP, « Brevet présidentiel », entretien de M. Le Pen (15/11/2026)"
CIT_LPAPL = "Elle dit vouloir maintenir les APL, mais les réserver aux Français et aux étrangers ayant travaillé cinq ans en équivalent temps plein en France."
m = M('le-pen', 'immigration'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (8.3, 1.9, 14.3)
m['estimates'].append({"source": LCP_BP_S, "year": 2026, "value": "« " + CIT_LPAPL + " »", "low_md": None, "high_md": None, "url": LCP_BP})
k['inputs'].append({"label": "APL : condition publiée (15/11/2026)", "value": "« " + CIT_LPAPL + " » (aides au logement comprises dans l'étude de la même condition : 1 825 M€ versés aux étrangers, économie médiane 821 M€)", "source": LCP_BP_S, "url": LCP_BP})
k['note'] += " APL réservées aux Français et aux étrangers ayant travaillé cinq ans en équivalent temps plein (LCP, 15/11/2026) : même condition que l'étude comptée (Institut Montaigne 2024), qui comprend les aides au logement ; chiffrage inchangé."
s = C['le-pen']['sim']; assert s['etr']['apl'] == 'nonfr'
s['etr']['apl'] = 'lt5w'
a0 = "RSA, prime d'activité, AAH après 5 ans de travail ; allocations familiales réservées aux foyers avec un parent français ; APL réservées aux Français ;"
assert s['etrangers'].count(a0) == 1, s['etrangers']
s['etrangers'] = s['etrangers'].replace(a0, "RSA, prime d'activité, AAH et APL après 5 ans de travail ; allocations familiales réservées aux foyers avec un parent français ;")
MISS('le-pen', "permis gratuit,", "permis gratuit pour les jeunes sans casier judiciaire,")
MISS_ADD('le-pen', "climatisation de toutes les écoles, des Ehpad et des hôpitaux (LCP, 15/11/2026 : calendrier et coût non publiés ; même lecture que la climatisation des lieux accueillant des personnes fragiles de Philippe)")
# (4) Philippe, entretien au Parisien du 15/11 (franceinfo avec l'AFP, qui le cite) : suppression des « frais de notaire » pour les moins de 35 ans
#     (périmètre, plafond, compensation aux départements et coût non publiés) : liste « non comptée » ; 4 millions de logements en dix ans :
#     objectif sans dépense publiée, Vie quotidienne (life.py), même forme que l'objectif de Retailleau ; prêt à taux zéro à chaque nouvel enfant
#     redit (ligne « non comptée » existante).
FI_PHL = 'https://www.franceinfo.fr/politique/edouard-philippe/presidentielle-2027-edouard-philippe-veut-batir-quatre-millions-de-logements-supplementaires-en-10-ans_8283821.html'
MISS_ADD('philippe', "suppression des taxes perçues à l'achat d'un logement (« frais de notaire ») pour les moins de 35 ans (entretien au Parisien, 15/11/2026, cité par franceinfo : premier achat ou non, plafond de prix, compensation aux départements et coût non publiés)")
# (5) Attal, entretien à Sud Ouest du 11/11 (compte rendu sur son site de campagne, lu le 16/11) :
#     - banque nationale d'investissement pour le logement : jusqu'à 50 % du prix d'une première résidence, aux côtés de l'acquéreur, part rachetée
#       ou remboursée à la revente : prise de participation (opération financière), « aucun coût pour les finances publiques » selon le candidat ;
#       l'amorçage de 5 Md€ est donné par « son entourage » (AFP), qui ne parle pas pour lui : note de la ligne non comptée ;
#     - donations des grands-parents aux petits-enfants alignées sur celles des parents aux enfants : précision de la ligne non comptée (coût non
#       publié) ; statut du bailleur privé (amortissement élargi contre un engagement de location) : non compté, paramètres non publiés ;
#     - garantie Visale étendue à tous les locataires : ligne non comptée et Vie quotidienne (life.py) ;
#     - géothermie, 160 M€ par an : enveloppe sous 1 Md€, listée non comptée avec son montant (comme les 10 000 enseignants de Mélenchon) ;
#     - plus-values des résidences secondaires exonérées pendant deux ans : déjà listée (S307, dates non publiées).
MISS('attal', "banque nationale d'investissement dans le logement qui financerait la moitié du prix du bien, l'acquéreur n'empruntant que sur l'autre moitié (franceinfo, 12/11/2026 ; public, plafond, taux et coût non publiés)",
     "banque nationale d'investissement dans le logement qui financerait jusqu'à la moitié du prix d'une première résidence des jeunes et des classes moyennes, aux côtés de l'acquéreur, sa part étant rachetée ou remboursée à la revente (franceinfo, 12/11/2026 ; entretien à Sud Ouest, 11/11/2026 : prise de participation, opération financière, « aucun coût pour les finances publiques » selon le candidat ; dotation non publiée par le candidat, l'amorçage de 5 Md€ venant de son entourage selon l'AFP ; plafond et conditions non publiés)")
MISS('attal', "donations facilitées aux petits-enfants, petits-neveux et petites-nièces et transmission des exploitations agricoles (abattements non publiés)",
     "donations facilitées aux petits-enfants (fiscalité des donations des grands-parents alignée sur celle des parents aux enfants, entretien à Sud Ouest du 11/11/2026), petits-neveux et petites-nièces et transmission des exploitations agricoles (abattements et coût non publiés)")
MISS('attal', "garantie universelle des loyers et nouvelles résidences universitaires pour les étudiants et les jeunes actifs (paramètres non publiés)",
     "garantie Visale étendue à tous les locataires (entretien à Sud Ouest, 11/11/2026) et nouvelles résidences universitaires pour les étudiants et les jeunes actifs (paramètres non publiés)")
MISS_ADD('attal', "statut du bailleur privé, amortissement fiscal élargi contre un engagement de location (entretien à Sud Ouest, 11/11/2026 : taux, durée et coût non publiés), plan d'investissement de 160 M€ par an dans la géothermie (entretien à Sud Ouest, 11/11/2026 : 0,16 Md€, sous 1 Md€)")
# (6) Mélenchon, Glucksmann, Lisnard, Retailleau : rien de nouveau du 14 au 16/11. SMIC : décret du 1er décembre non publié au Journal officiel
#     du 15/11 (pas de JO le 16/11) (S299). Logement (S205) : article 6 du texte de la commission (n° 3188-A0) relu, noté au registre ; rien voté.
D['asof'] = '16 novembre 2026'
# --- review 52 : revue du 17/11, première passe (17/11/2026) ; registre S318 (résolu), S106, S138, S205, S208, S299 (mis à jour), S322 et suivants
# Décisions du 17/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 16 au 17/11, sources ouvertes le 17/11).
# Débat TF1-LCI « Quelle société pour demain ? » avec les Restos du Cœur (16/11). Retraites du RN (17/11) : pas dans cette passe.
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 17/11 ; Elabe pour BFMTV et La Tribune Dimanche (12-13/11, notice
#     10375) entre, chaque score des six hypothèses relu sur la notice (colonne « Publié ») ; Présitrack d'OpinionWay (9-10/11, notice 10372) non
#     retenu (vague du 10 au 12/11 pour CNews retenue pour cet institut). Ordre des candidats inchangé.
# (2) Attal, CSG sur les salaires (débat du 16/11 ; message du candidat sur X le même soir) : « La ligne sur la CSG, je vais la supprimer. […]
#     C'est en moyenne 270 euros nets en plus par mois. Pour vous. Pour tous les salariés. » ; à l'oral, « Je propose de supprimer cette
#     ligne », « jusqu'à 270 euros net par mois pour les personnes qui travaillent » (Capital ; AFP). Mesure publiée : suppression de la CSG
#     sur les salaires → fiche chiffrée par la méthode des fiches CSG de Zemmour et de Lisnard (base DSS 2025 de 110,4 Md€, part des salaires
#     publiée par la DSS, impôt sur le revenu récupéré sur la part déductible au taux commun de 11,0 %, bornes de la règle commune ; baisse
#     sans calendrier entière en 2030). Le « jusqu'à 270 € » de l'oral n'est pas un plafond publié : le message écrit parle d'une moyenne et le
#     mécanisme (supprimer la ligne) vaut pour chaque salaire ; règle commune, l'écrit prime sur l'oral : aucun plafond appliqué. Coût de
#     « 50 milliards » (sites non reconnus) : non retenu. Simulateur : CSG supprimée sur chaque salaire (9,2 % de 98,25 % du brut), au
#     prorata, sans plafond, part imposable 6,8/9,2 ; la baisse des cotisations du « droit au brut » (200 € au salaire médian) ne s'y ajoute
#     pas : l'articulation n'est pas publiée et la suppression de la CSG donne plus à chaque salaire (règle du plus grand des deux).
#     Pensions alimentaires défiscalisées (redit le 16/11) : ligne non comptée existante ; « toutes petites retraites » revalorisées : seuil
#     et montant non publiés, non comptées (même lecture que Glucksmann).
AX = 'https://x.com/GabrielAttal/status/2122419108696244385'
AX_S = "Message de G. Attal sur X, débat TF1-LCI (16/11/2026)"
CIT_AX = "La ligne sur la CSG, je vais la supprimer. Pour augmenter drastiquement votre salaire. C'est en moyenne 270 euros nets en plus par mois. Pour vous. Pour tous les salariés."
CAPA = 'https://www.capital.fr/votre-carriere/un-gain-jusqu-a-270-euros-net-gabriel-attal-le-repete-il-veut-supprimer-la-csg-1531896'
CAPA_S = "Capital, débat TF1-LCI des Restos du Cœur (16/11/2026)"
AFPD = 'https://actu.orange.fr/politique/hausse-du-smic-quot-c-est-pas-l-urss-quot-retorque-melenchon-a-le-pen-CNT000002tKFIN.html'
AFPD_S = "AFP (Orange Actu), débat TF1-LCI des Restos du Cœur (16/11/2026)"
AFPR = 'https://actu.orange.fr/politique/impots-logement-smic-ce-qu-il-faut-retenir-du-debat-entre-candidats-a-la-presidentielle-CNT000002tKH6A.html'
AFPR_S = "AFP (Orange Actu), « Impôts, logement, Smic : ce qu'il faut retenir du débat » (16/11/2026)"
DSS25 = 'https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/PLFSS/2025/PLFSS2025-Annexe03.pdf'
_kz = M('zemmour', 'csg')['claude']
_IRIN = [dict(i) for i in _kz['inputs'] if i['label'].startswith('Impôt sur le revenu récupéré')]; assert len(_IRIN) == 3
sal, sal_h = 0.89, 2 / 3 + 0.18
b_c = 110.4 * sal; b_h = 110.4 * sal_h
c0 = round(-(b_c - b_c * 6.8 / 9.2 * 0.11), 1); l0 = round(-b_c, 1); h0 = round(-(b_h - b_h * 6.8 / 9.2 * 0.171), 1)
assert (c0, l0, h0) == (-90.3, -98.3, -81.7), (c0, l0, h0)
assert not any(m['id'] == 'csg' for m in C['attal']['measures'])
ADD('attal', {'id': 'csg', 'theme': 'fiscalite', 'title': "Suppression de la CSG sur les salaires",
  'proposal': "Supprimer la CSG prélevée sur les salaires (9,2 %), « pour tous les salariés », financée par des économies sur le fonctionnement de l'État (montant non publié).",
  'claimed': "Non chiffré par le candidat ; « en moyenne 270 euros nets en plus par mois » par salarié", 'claimed_md': None,
  'estimates': [{"source": AX_S, "year": 2026, "value": "« " + CIT_AX + " »", "low_md": None, "high_md": None, "url": AX},
                {"source": CAPA_S, "year": 2026, "value": "« Je propose de supprimer cette ligne » ; gain « jusqu'à 270 euros net par mois pour les personnes qui travaillent » ; financement : économies sur les dépenses de fonctionnement de l'État, « Je ne cache pas qu'il faudra des efforts »", "low_md": None, "high_md": None, "url": CAPA},
                {"source": AFPD_S, "year": 2026, "value": "« Gabriel Attal proposant pour sa part de la supprimer (pour un gain \"jusqu'à 270 euros net par mois\") »", "low_md": None, "high_md": None, "url": AFPD}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi de financement de la Sécurité sociale ; perte de recettes de la Sécurité sociale à compenser ; " + FNP + ".",
  'claude': {'id': 'csg', 'central': c0, 'low': l0, 'high': h0, 'method': 'ascendant',
    'formula': "CSG sur les revenus d'activité 2025, tous affectataires : 110,4 Md€ (DSS, PLFSS 2025, annexe 3 ; même base que les fiches CSG de Zemmour et de Lisnard) ; part prélevée sur les salaires : 89 % (DSS, 2023 : deux tiers sur la masse salariale du secteur privé, 18 % sur celle du secteur public, moins de 4 % sur d'autres rémunérations ; les 11 % des travailleurs indépendants sont exclus, la mesure visant « tous les salariés ») → 98,3 Md€ ; les 6,8 points déductibles (98,3 × 6,8/9,2 = 72,6) redeviennent imposables : impôt sur le revenu récupéré au taux commun de 11,0 % ≈ 8,0 → −90,3 Md€ ; borne basse −98,3 (sans retour d'impôt sur le revenu) ; borne haute −81,7 (secteurs privé et public seuls, 84,7 % : 93,5 Md€, impôt récupéré au taux de 17,1 % : 93,5 × 6,8/9,2 × 17,1 % = 11,8)",
    'inputs': [{"label": "Mesure publiée (16/11/2026)", "value": "« " + CIT_AX + " »", "source": AX_S, "url": AX},
               {"label": "CSG sur les revenus d'activité 2025", "value": "110,4 Md€ (9,2 points)", "source": "DSS, PLFSS 2025, annexe 3, appendice p. 64 : 110 386 M€ prévus en 2025 (même base que les fiches CSG de Zemmour et de Lisnard)", "url": DSS25},
               {"label": "Part des salaires", "value": "« Les deux tiers de la CSG sur les revenus d'activité ont été prélevés sur la masse salariale du secteur privé, 18 % sur celle du secteur public, 11 % sur les rémunérations des travailleurs indépendants et moins de 4 % sur d'autres rémunérations (régime agricole et autre secteurs spécifiques). » (2023, p. 19)", "source": "DSS, PLFSS 2025, annexe 3", "url": DSS25}] + _IRIN,
    'note': "Mesure publiée le 16/11/2026 (débat TF1-LCI ; message du candidat sur X le même soir). À l'oral, « jusqu'à 270 euros net par mois » (Capital, AFP) : aucun plafond publié par écrit, le message écrit parle d'une moyenne (« en moyenne 270 euros nets ») et le mécanisme (supprimer la ligne de CSG) vaut pour chaque salaire : aucun plafond appliqué (règle commune, l'écrit prime sur l'oral). Indépendants exclus (« tous les salariés »), agents publics compris. Baisse sans calendrier : comptée entière en 2030 (règle commune), sans déduire le financement annoncé (économies sur le fonctionnement de l'État, non chiffrées), comme les fiches CSG de Zemmour et de Lisnard. Coût d'« environ 50 milliards » rapporté par des sites non reconnus : non retenu. Base 2025 non projetée en 2030. Articulation avec la baisse des cotisations salariales du « droit au brut » (liste non comptée) non publiée."}})
sa = C['attal']['sim']; assert sa['salaire_net']['points'] == [[2238, 200]]
g0 = round(2797 / 0.78 * 0.9825 * 0.092, 1); assert g0 == 324.1, g0
sa['salaire_net'] = {"gain_mensuel": g0, "ref": 2797, "prorata": True, "sans_plafond": True, "public": "salariés et agents publics", "imposable": round(6.8 / 9.2, 3),
  "note": "Suppression de la CSG sur les salaires (9,2 % sur 98,25 % du salaire brut, brut ≈ net / 0,78), au prorata du salaire, sans plafond, le mécanisme valant pour chaque salaire (notre calcul ; 259 € au salaire médian, « en moyenne 270 euros nets » selon le candidat) ; la baisse des cotisations du « droit au brut » (200 € au salaire médian) ne s'y ajoute pas ; appliquée aussi aux agents publics et aux enseignants, le candidat parlant de « tous les salariés » sans exclure le public (notre hypothèse)"}
sa['retraites_actuels'] = sa['retraites_actuels'] + " Revalorisation des « toutes petites retraites » annoncée le 16/11/2026 : seuil et montant non publiés, non calculée ici."
MISS('attal', "barème, coût et économies non publiés)", "barème, coût et économies non publiés ; articulation avec la suppression de la CSG sur les salaires, comptée à part depuis le 16/11/2026, non publiée)")
MISS('attal', "pensions alimentaires reçues pour les enfants sorties du revenu imposable (coût non publié)", "pensions alimentaires reçues pour les enfants sorties du revenu imposable (redit au débat TF1-LCI du 16/11/2026 ; plafond et coût non publiés)")
MISS_ADD('attal', "revalorisation des « toutes petites retraites » (débat TF1-LCI, 16/11/2026 : seuil et montant non publiés ; même lecture que les petites retraites de Glucksmann)")
# (3) Mélenchon, plan « Comment nous allons abolir la pauvreté » (melenchon2027.fr, 16/11) :
#     - garantie d'autonomie pour chaque personne : mécanisme publié (complément jusqu'au seuil de pauvreté selon la composition du foyer, 1 337 €
#       pour une personne seule, RSA remplacé, versement automatique ; dès 18 ans pour les personnes fiscalement indépendantes, dès 16 ans dans
#       l'enseignement professionnel ; « en commençant par » les moins de 25 ans). Aucune source officielle (Insee, DREES) ne donne le montant
#       nécessaire pour porter les ménages au seuil ; l'OFCE (27/03/2026) chiffre ce déficit à 26 Md€ en 2023 (« plancher théorique ») :
#       indicatif, en note ; extension au-delà des jeunes sans calendrier : toujours non comptée au-delà de la fiche « jeunes » (registre) ;
#     - mesures d'urgence nouvelles (loyers commerciaux bloqués, coupures d'énergie interdites toute l'année, frais bancaires plafonnés…) :
#       aucun paramètre avec base officielle : liste non comptée ;
#     - héritages taxés à 100 % au-delà de 12 M€ (débat du 16/11) : déjà dans la fiche (Institut Montaigne 2024 : « transmission maximale de
#       12 millions d'euros », 9 Md€) : source ajoutée, chiffrage inchangé ; « 400 000 logements sociaux par an » (Public Sénat seul, sans
#       citation) et population « 18 à 25 ans » (message sur X) : registre, rien de changé.
PPAU = 'https://melenchon2027.fr/plans-thematiques/pauvrete/'
PPAU_S = "La France insoumise, plan thématique « Comment nous allons abolir la pauvreté » (16/11/2026)"
LCPD = 'https://lcp.fr/actualites/logement-associations-jeunesse-ce-qu-il-faut-retenir-du-debat-presidentiel-sur-lci'
LCPD_S = "LCP, débat TF1-LCI des Restos du Cœur (16/11/2026)"
OFCE_PG = 'https://www.ofce.fr/blog2024/fr/2026/20260327_PIM/index.html'
IMNFP = 'https://www.institutmontaigne.org/legislatives-2024/nouveau-front-populaire/synthese'
CIT_MGA = "Une garantie d’autonomie sera créée, en commençant par les jeunes de moins de 25 ans aujourd’hui exclu·es des minima sociaux, pour permettre à toute personne résidant en France de disposer d’un revenu au moins égal au seuil de pauvreté actuel, soit 1 337 euros par mois pour une personne seule."
CIT_OFCE = "Le poverty gap — le déficit de revenu agrégé des ménages pauvres par rapport au seuil de pauvreté— fournit un plancher théorique du montant nécessaire pour éradiquer la pauvreté monétaire. En euros courants, ce coût atteint 26 milliards d’euros en 2023"
m = M('melenchon', 'fiscalite'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (21.4, 9, 35)
m['estimates'].append({"source": LCPD_S, "year": 2026, "value": "« \"Tout ce qui est au-dessus de douze millions, on prend tout\", tranche Jean-Luc Mélenchon. \"Avec ça, on paie l’allocation d’autonomie de tous les jeunes au-delà de 18 ans\" »", "low_md": None, "high_md": None, "url": LCPD})
k['inputs'].append({"label": "Héritages : paramètre publié (16/11/2026)", "value": "100 % au-delà de 12 M€ (LCP) ; chiffrage de l'Institut Montaigne (2024) : « Créer un impôt sur les successions dorées qui rend l’impôt sur l’héritage plus progressif et cible les plus hauts patrimoines en instaurant une transmission maximale de 12 millions d’euros : 9 Md€ »", "source": "Institut Montaigne (2024), synthèse du programme du Nouveau Front populaire", "url": IMNFP})
k['note'] += " Héritages : 100 % au-delà de 12 M€ (débat TF1-LCI, 16/11/2026), le paramètre que chiffre l'Institut Montaigne (« transmission maximale de 12 millions d'euros », 9 Md€) : chiffrage inchangé."
m = M('melenchon', 'jeunes'); k = m['claude']
m['estimates'].append({"source": PPAU_S, "year": 2026, "value": "« " + CIT_MGA + " » ; « Est accessible dès 18 ans pour les personnes indépendantes fiscalement et dès 16 ans pour les élèves de l’enseignement professionnel »", "low_md": None, "high_md": None, "url": PPAU})
k['inputs'].append({"label": "Mécanisme publié (16/11/2026)", "value": "« " + CIT_MGA + " » ; « Une personne seule qui perçoit aujourd’hui le RSA voit son allocation remplacée par la garantie d’autonomie »", "source": PPAU_S, "url": PPAU})
k['note'] += " Plan « pauvreté » du 16/11/2026 : mécanisme publié (complément jusqu'au seuil de pauvreté selon la composition du foyer, RSA remplacé, versement automatique ; dès 16 ans dans l'enseignement professionnel), sans calendrier pour l'extension au-delà des jeunes ni calcul officiel du même champ : toujours non comptée au-delà des jeunes (indicatif : 26 Md€ de déficit de revenu des ménages pauvres par rapport au seuil en 2023, « plancher théorique » selon l'OFCE)."
k['inputs'].append({"label": "Déficit de revenu des ménages pauvres (indicatif)", "value": "« " + CIT_OFCE + " »", "source": "OFCE, P. Madec, « Pauvreté monétaire en France : les causes d'un décrochage inquiétant » (27/03/2026)", "url": OFCE_PG})
MISS('melenchon', "garantie d'autonomie pour chaque personne (paramètre clé non publié : population et mécanisme)",
     "garantie d'autonomie pour chaque personne (plan « pauvreté » du 16/11/2026 : complément jusqu'au seuil de pauvreté selon la composition du foyer, 1 337 € pour une personne seule, RSA remplacé, versement automatique ; extension au-delà des jeunes sans calendrier publié ; aucun calcul officiel du même champ, déficit de revenu des ménages pauvres de 26 Md€ en 2023 selon l'OFCE, « plancher théorique », indicatif)")
MISS('melenchon', "rémunération au-dessus du seuil de pauvreté pour tous les élèves de l'enseignement professionnel dès 16 ans (franceinfo, 12/11/2026 : montant et articulation avec la garantie d'autonomie non publiés)",
     "rémunération au-dessus du seuil de pauvreté pour tous les élèves de l'enseignement professionnel dès 16 ans (franceinfo, 12/11/2026 ; garantie d'autonomie accessible dès 16 ans dans l'enseignement professionnel selon le plan « pauvreté » du 16/11/2026 : effectifs et articulation avec les aides existantes non publiés)")
MISS_ADD('melenchon', "plan « pauvreté » du 16/11/2026, paramètres et coûts non publiés : blocage des loyers, y compris commerciaux, et gel temporaire des remboursements de crédit dans l'« état d'urgence sociale », échelle mobile des salaires temporaire, coupures d'énergie interdites toute l'année (puissance minimale fixée par décret) et coupures d'accès aux réseaux vitaux interdites pour impayés, frais bancaires d'incident plafonnés (niveau non publié), stocks tampons alimentaires, expérimentation d'une Sécurité sociale de l'alimentation, guichets physiques à moins de 15 minutes et versement automatique des prestations")
# (4) Le Pen, hors retraites (débat du 16/11 ; AFP, LCP, Euronews) :
#     - prime d'activité étudiante : 20 % du salaire dans la limite de 200 €, 30 % et 300 € pour les boursiers (LCP, Euronews) : aucune
#       source officielle ouverte ne donne le nombre d'étudiants salariés et la répartition de leurs salaires (base du calcul ascendant) :
#       liste non comptée avec ses paramètres ; simulateur (profil étudiant) : gain publié, compté selon la règle commune du simulateur
#       (« un gain publié par le candidat et confirmé en 2026 compte, compté ou non dans le total ») ;
#     - permis gratuit : 0,7 Md€ par an « selon le RN » (Euronews) : chiffre du camp ajouté à la ligne non comptée (sous 1 Md€) ;
#     - subventions aux associations : 3,7 Md€ selon Quartz ; le contre-budget du groupe RN (source primaire) écrit 2,000 (État) et 2,000
#       (collectivités) : rien de changé (registre). Parcoursup supprimé, bac en mai : Vie quotidienne (life.py).
MISS('le-pen', "dépenses de moins de 1 Md€ (AAH au-dessus du seuil de pauvreté, permis gratuit pour les jeunes sans casier judiciaire, prime d'activité étudiante…)",
     "dépenses de moins de 1 Md€ (AAH au-dessus du seuil de pauvreté, permis gratuit pour les jeunes sans casier judiciaire : 0,7 Md€ par an selon le RN, Euronews, 17/11/2026), prime d'activité étudiante (débat TF1-LCI, 16/11/2026 : 20 % du salaire dans la limite de 200 € par mois, 30 % et 300 € pour les boursiers ; nombre d'étudiants salariés et répartition de leurs salaires sans source officielle ouverte, non chiffrée)")
sl = C['le-pen']['sim']; assert 'prime_etudiante' not in sl
sl['prime_etudiante'] = {"taux": 0.2, "plafond": 200, "note": "Prime d'activité étudiante : 20 % du salaire dans la limite de 200 € par mois (30 % et 300 € pour les boursiers, cas non calculé ici), revenus saisis supposés salariaux (notre hypothèse)"}
# (5) Glucksmann, Retailleau, Zemmour, Attal (débat du 16/11 ; Vie quotidienne : life.py) : budget fiscal sans paramètre nouveau.
#     Glucksmann : petites retraites revalorisées « au-dessus de l'inflation » (seuil et niveau non publiés : simulateur, note ; liste non
#     comptée, même lecture qu'Attal) ; enfants à la rue logés en trois semaines et cadre budgétaire de cinq ans pour les associations :
#     montants non publiés, liste non comptée.
C['glucksmann']['sim']['retraites_actuels'] = "Petites retraites revalorisées « au-dessus de l'inflation » (16/11/2026) : seuil et niveau non publiés, non calculé ici."
MISS_ADD('glucksmann', "petites retraites revalorisées au-dessus de l'inflation (débat TF1-LCI, 16/11/2026 : seuil et niveau non publiés ; même lecture que les « toutes petites retraites » d'Attal), 3 000 enfants à la rue logés en trois semaines (débat TF1-LCI, 16/11/2026 : moyens et coût non publiés), cadre budgétaire pluriannuel de cinq ans pour les associations et statut des bénévoles (16/11/2026 : montant non publié)")
# (6) Lisnard : tribune du 16/11 (Le Figaro, non ouverte) : registre. (7) Situation de départ : budget de la Sécurité sociale au Sénat
#     (1re lecture, 16/11 : réforme des retraites de 2023 rétablie, scrutin n° 112 ; articles 34 et 35 supprimés) : rien de définitif, valeurs
#     communes inchangées (S138) ; SMIC : décret non publié au Journal officiel du 17/11 (S299) ; logement : rien de voté (S205).
D['asof'] = '17 novembre 2026'
# --- review 53 : revue du 17/11, seconde passe (17/11/2026) ; registre S002, S327 (résolus), S059, S074, S138 (mis à jour), S333 et suivants
# Décisions du 17/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; conférence de presse du RN du 17/11, 11 h,
# comptes rendus ouverts le 17/11 de 12 h 15 à 12 h 40 : Le Figaro, BFMTV, Le Parisien (directs), TF1 Info, La Provence, Midi Libre, CNews).
# (1) Le Pen, réforme des retraites (S002) :
#     - qui parle : la candidate a annoncé la conférence comme la présentation de « notre projet » avec J. Bardella et J.-P. Tanguy (son
#       compte X, cité par Le Parisien) et l'a menée : les paramètres qu'y détaille J. Bardella sont repris par elle (règle « qui parle » :
#       reprise par le candidat, S074) ; J.-P. Tanguy, coordinateur du pôle économie et finances de la campagne, parle pour elle ;
#     - âge : abolition de la réforme de 2023 au 1/1/2028 → 62 ans en 2030 : valeur commune entière (−11,8) ; départs de 60 à 61 ans et demi
#       selon l'âge du premier emploi stable (cinq catégories), « pleinement opérationnelle en 2032 », progressive : état prévu en 2030 =
#       moitié du chiffrage des carrières précoces (interpolation 2028 → 2032 ; même règle de montée en charge que Philippe et Mélenchon) :
#       iFRAP ≈ 4,0 → −2,0 ;
#     - durée de 160 à 168 trimestres : ≈ 0 en 2030 (même lecture que Philippe, au plus un trimestre pour les générations qui partent en
#       2030) ; borne basse −1,0 (Cour des comptes 2025 : 42 annuités au lieu de 43 = 3,9 Md€ en 2035) ;
#     - capitalisation obligatoire (moins de 52 ans) alimentée par 12 Md€ par an de prélèvements patronaux réaffectés (participation des
#       employeurs à l'effort de construction, cotisation au FNAL, moitié des contributions de formation professionnelle) versés sur des
#       comptes individuels gérés par la Caisse des dépôts : argent public versé à des comptes individuels = dépense, même règle que
#       attal.bebe et philippe.premier_contrat (une enveloppe vaut son montant, « flux minimum ») → −12,0 ; borne haute 0 si le fonds était
#       classé dans les administrations publiques (classement non publié). Vérifié : aucune autre fiche de la candidate ne compte ces
#       prélèvements (logement, formation : lignes du contre-budget non comptées) ; les politiques qu'ils financent (aides au logement,
#       Action Logement, formation) gardent leur coût faute de paramètre publié pour leur réforme ;
#     - économies à paramètres publiés sans chiffrage indépendant (décote 2,5 % par trimestre au plus 50 %, 160 trimestres au minimum,
#       trimestre validé à mi-temps, 4 trimestres de chômage non cotisé, majorations pour trois enfants, critères de pénibilité) : non
#       comptées (liste) ; exonération de cotisations pour qui continue avec tous ses droits : non comptée, comme Retailleau ;
#     - central −25,8 ; bornes : basse = ancienne borne basse (−38,2, version large de Montaigne 2024) − 1,0 − 12,0 = −51,2 ; haute = −11,8
#       (62 ans seul, catégories et capitalisation à 0) ; chiffre du camp : 18,6 Md€ brut, 10,1 Md€ net (J.-P. Tanguy) ;
#     - verdict : faisable (loi de financement de la Sécurité sociale ; fonds géré par la Caisse des dépôts, sans accord de tiers) ;
#       référendum annoncé faute de majorité absolue : note.
LFG = 'https://www.lefigaro.fr/elections/presidentielles/en-direct-presidentielle-2027-marine-le-pen-detaille-ce-mardi-son-projet-de-reforme-des-retraites-20261117'
LFG_S = "Le Figaro, direct de la présentation de la réforme des retraites du RN (17/11/2026)"
BFR = 'https://www.bfmtv.com/economie/patrimoine/retraite/direct-age-de-depart-a-62-ou-60-ans-capitalisation-le-rassemblement-national-devoile-son-projet-de-reforme-pour-reparer-le-systeme-de-retraites_LN-202611170426.html'
BFR_S = "BFMTV, direct de la présentation de la réforme des retraites du RN (17/11/2026)"
LPR = 'https://www.leparisien.fr/elections/presidentielle/direct-presidentielle-2027-suivez-la-presentation-de-la-reforme-des-retraites-du-rassemblement-national-17-11-2026-PEYTNR2FCRAFRHF3CUWW6R4Q4I.php'
LPR_S = "Le Parisien, direct de la présentation de la réforme des retraites du RN (17/11/2026)"
TFR = 'https://www.tf1info.fr/politique/elections/presidentielle/presidentielle-2027-60-a-62-ans-capitalisation-marine-le-pen-devoile-son-projet-de-reforme-des-retraites-2476352.html'
TFR_S = "TF1 Info, réforme des retraites de M. Le Pen (17/11/2026)"
LPV = 'https://www.laprovence.com/article/elections/4511042206382814/presidentielle-2027-lage-de-depart-a-la-retraite-sera-compris-entre-60-et-62-ans-promet-marine-le-pen'
LPV_S = "La Provence, réforme des retraites de M. Le Pen (17/11/2026)"
IFRAP_RET = 'https://www.ifrap.org/retraite/retraites-et-si-lon-arretait-de-mentir-aux-francais'
m = M('le-pen', 'retraites'); k = m['claude']
assert (k['central'], k['low'], k['high'], m['verdict']) == (-15.8, -38.2, -12.2, 'faisable'), (k['central'], k['low'], k['high'], m['verdict'])
assert not any(x['id'] in ('capitalisation', 'formation', 'action_logement') for x in C['le-pen']['measures'])
_ifr = 4.0; c_ret = round(-11.8 - _ifr / 2 + 0 - 12.0, 1); l_ret = round(-38.2 - 1.0 - 12.0, 1); h_ret = -11.8
assert (c_ret, l_ret, h_ret) == (-25.8, -51.2, -11.8), (c_ret, l_ret, h_ret)
m['title'] = "Retraite entre 60 et 62 ans, capitalisation"
m['proposal'] = ("Abolir la réforme de 2023 au 1er janvier 2028 ; départ de 60 à 62 ans et 40 à 42 annuités (160 à 168 trimestres) selon l'âge du "
                 "premier emploi stable, en place progressivement d'ici 2032 ; taux plein à 67 ans maintenu ; indexation de toutes les retraites "
                 "pendant cinq ans ; pilier de capitalisation obligatoire pour les moins de 52 ans, alimenté par 12 Md€ par an de prélèvements "
                 "patronaux réaffectés et géré par la Caisse des dépôts.")
m['claimed'] = "18,6 Md€ brut, 10,1 Md€ net selon le RN (J.-P. Tanguy, coordinateur du pôle économie de la campagne, 17/11/2026 ; année non dite)"
m['claimed_md'] = -10.1
m['estimates'].append({"source": LFG_S, "year": 2026, "value": "J.-P. Tanguy : « Le coût brut de notre réforme sera de 18,6 milliards d’euros », coût net de 10,1 milliards d’euros", "low_md": None, "high_md": None, "url": LFG})
OB('le-pen', 'retraites', "Par la loi (loi de financement de la Sécurité sociale) ; " + FNP + " ; calendrier de la baisse de l'âge entre 2028 et 2032 non publié année par année.")
k.update(central=c_ret, low=l_ret, high=h_ret, method='ascendant',
  formula=("Abolition de la réforme de 2023 au 1er janvier 2028, donc 62 ans en 2030 : 11,8 Md€, valeur commune à tous (rendement de la réforme 2023 en 2030 : "
           "13,6 Md€, médiane Montaigne 11,8 / CNAV 13,6 / étude d'impact 14,1 ; moins 1,8 Md€ déjà perdus par la suspension votée en 2025) ; départs de 60 à "
           "61 ans et demi selon l'âge du premier emploi stable, en place progressivement de 2028 à 2032 : moitié en 2030 (même règle de montée en charge que "
           "Philippe et Mélenchon) du coût du départ à 60 ans des carrières précoces (≈ 4 Md€, iFRAP) ≈ 2,0 ; durée de 160 à 168 trimestres : ≈ 0 en 2030 "
           "(au plus un trimestre pour les générations qui partent en 2030 ; même lecture que Philippe) ; capitalisation : 12 Md€ par an de prélèvements "
           "obligatoires versés sur des comptes individuels, dépense comme les comptes retraite d'Attal et de Philippe ≈ 12,0 ; total ≈ −25,8. Borne basse "
           "−51,2 (version Montaigne 2024 plus large, plan entier en 2030 : −38,2 ; 42 annuités au lieu de 43 : −1,0 d'après la Cour des comptes 2025, "
           "3,9 Md€ en 2035 ; capitalisation −12,0) ; borne haute −11,8 (62 ans seul ; catégories à 0 ; capitalisation à 0 si le fonds était classé "
           "dans les administrations publiques)"),
  inputs=[i for i in k['inputs'] if not i['label'].startswith('Date de présentation')] + [
    {"label": "Âges et durée (17/11/2026)", "value": "« Notre réforme des retraites prévoira un âge de départ à la retraite compris entre 60 et 62 ans, avec une durée de cotisation au régime de retraite comprise entre 40 et 42 ans, en fonction de la date à laquelle le salarié a commencé à travailler » (la candidate)", "source": LFG_S, "url": LFG},
    {"label": "Calendrier (17/11/2026)", "value": "la candidate : « la réforme Borne au 1er janvier 2028 » sera abolie ; J. Bardella : réforme « pleinement opérationnelle en 2032, à la fin du premier quinquennat », appliquée progressivement", "source": LFG_S, "url": LFG},
    {"label": "Catégories du premier emploi (17/11/2026)", "value": "« à chaque catégorie correspondra un âge d’ouverture des droits » : « 60 ans, 60 ans et demi, 61 ans, 61 ans et demi, et 62 ans » ; de 160 trimestres « pour ceux qui ont commencé à travailler avant 20 ans, à 168 trimestres (42 annuités), pour ceux qui ont commencé après 23 ans » (J. Bardella, à la conférence de la candidate)", "source": BFR_S, "url": BFR},
    {"label": "Capitalisation (17/11/2026)", "value": "réaffecter « les cotisations du 1% logement, celles du Fonds National d'Aide au Logement, et la moitié de celles liées à la formation professionnelle », soit un « flux minimum de 12 milliards d'euros par an, versé à un fonds de capitalisation universel et individuel géré par la Caisse des dépôts et consignations » (J. Bardella ; la candidate selon La Provence) ; pilier obligatoire pour les moins de 52 ans (Le Parisien)", "source": BFR_S, "url": BFR},
    {"label": "Capitalisation, reprise par la candidate (17/11/2026)", "value": "« constituer, pour la seule partie obligatoire et universelle, un fonds de quasi 900 milliards d'euros en une génération » (la candidate)", "source": TFR_S, "url": TFR},
    {"label": "Flux de 12 Md€ attribué à la candidate", "value": "flux de 12 Md€ par an « a expliqué la candidate »", "source": LPV_S, "url": LPV},
    {"label": "Décote, durée minimale, taux plein (17/11/2026)", "value": "« Nous fixerons un seuil minimal de 160 trimestres acquis pour pouvoir liquider sa retraite, c’est à dire 40 annuités au minimum. La décote sera portée à 2,5 % par trimestres manquants, dans la limite de 50 % » (J. Bardella) ; « maintient l'âge de 67 ans pour prendre sa retraite à taux plein » et « indexation de toutes les retraites pour les cinq ans à venir » (la candidate, BFMTV)", "source": LFG_S, "url": LFG},
    {"label": "Validation des trimestres (17/11/2026)", "value": "« il faudra avoir travaillé au moins à mi-temps pendant un trimestre et sans critère de salaire » ; « Nous limiterons la validation de trimestres au chômage sans avoir cotisé à quatre sur l’ensemble de la carrière » (J. Bardella)", "source": LFG_S, "url": LFG},
    {"label": "42 annuités au lieu de 43 (borne basse)", "value": "3,9 Md€ pour le système de retraite en 2035", "source": "Cour des comptes, situation financière et perspectives du système de retraites (février 2025)", "url": CC_RET},
    {"label": "Coût selon le camp (17/11/2026)", "value": "« Le coût brut de notre réforme sera de 18,6 milliards d’euros », coût net de 10,1 milliards d’euros (J.-P. Tanguy)", "source": LFG_S, "url": LFG},
    {"label": "Adoption (17/11/2026)", "value": "« si ça n'était pas le cas, nous soumettrions cette réforme par référendum » (la candidate, faute de majorité absolue)", "source": BFR_S, "url": BFR}],
  note=("Réforme présentée le 17/11/2026 par la candidate avec J. Bardella et J.-P. Tanguy (« notre projet », message de la candidate) : les paramètres "
        "détaillés par J. Bardella à cette conférence sont repris par elle. Abolition de la réforme de 2023 au 1er janvier 2028, puis baisse de l'âge "
        "jusqu'en 2032 sans calendrier année par année : moitié du coût des catégories en 2030. Catégories de 20 à 23 ans (60 ans et demi à 61 ans et demi) "
        "sans chiffrage indépendant : couvertes par la borne basse. Capitalisation : 12 Md€ par an de prélèvements patronaux versés sur des comptes "
        "individuels, comptés comme dépense ; les politiques qu'ils financent aujourd'hui (aides au logement, Action Logement, formation professionnelle) "
        "gardent leur coût faute de paramètre publié pour leur réforme ; aucun autre chiffrage de la candidate ne compte ces prélèvements. Non comptées "
        "faute de chiffrage pour 2030 : décote portée à 2,5 % par trimestre manquant (au plus 50 %), 160 trimestres au minimum pour liquider, trimestre "
        "validé à partir d'un mi-temps, 4 trimestres de chômage non cotisé au plus, majoration pour trois enfants portée à 12 % pour les mères et "
        "supprimée peu à peu pour les pères, critères de pénibilité supprimés, exonération de cotisations retraite et chômage pour qui continue de "
        "travailler avec tous ses droits (même lecture que Retailleau) ; 8,5 Md€ d'économies selon le camp (18,6 brut moins 10,1 net), année non dite. "
        "Indexation de toutes les retraites pendant cinq ans (droit en vigueur). La candidate évoque un référendum si elle n'a pas la majorité absolue."))
MISS('le-pen', "« corrections » retraites (15-20 Md€) non détaillées",
     "économies de la réforme des retraites sans chiffrage pour 2030 (décote portée à 2,5 % par trimestre manquant dans la limite de 50 %, 160 trimestres "
     "au minimum pour liquider, trimestre validé à partir d'un mi-temps, 4 trimestres de chômage non cotisé au plus sur la carrière, majoration pour trois "
     "enfants portée à 12 % pour les mères et supprimée peu à peu pour les pères, critères de pénibilité supprimés : 8,5 Md€ d'économies selon le camp, "
     "18,6 Md€ brut moins 10,1 Md€ net, année non dite), exonération de cotisations retraite et chômage pour qui continue de travailler avec tous ses "
     "droits et cumul emploi-retraite libéralisé (sans chiffrage, même lecture que Retailleau), réforme des politiques financées aujourd'hui par les "
     "prélèvements réaffectés à la capitalisation (aides au logement, Action Logement, formation professionnelle : paramètres non publiés)")
sl = C['le-pen']['sim']; r = sl['retraite']; assert r['regle'].endswith('détail promis le 17 novembre.'), r
r.update(age_legal=62, age_taux_plein=67, duree=42,
  carriere_longue="Départ selon l'âge du premier emploi stable (six mois à temps plein) : 60 ans et 40 annuités avant 20 ans, puis 60 ans et demi, 61 ans, 61 ans et demi, et 62 ans et 42 annuités après 23 ans ; en place progressivement d'ici 2032.",
  regle="Réforme de 2023 abolie au 1er janvier 2028 ; taux plein à 67 ans maintenu ; 2,5 % de pension en moins par trimestre manquant (au plus 50 %) ; trimestre validé avec au moins un mi-temps ; part de capitalisation obligatoire pour les moins de 52 ans (capital à la retraite, montant non calculé ici) ; plus de cotisations retraite ni chômage pour qui continue de travailler avec tous ses droits (non calculé ici).")
assert 'décote' not in r['carriere_longue']
_ra = "Pensions indexées sur l'inflation ; petites retraites revalorisées."; assert sl['retraites_actuels'].startswith(_ra)
sl['retraites_actuels'] = sl['retraites_actuels'].replace(_ra, "Toutes les pensions indexées sur l'inflation pendant cinq ans (17/11/2026) ; petites retraites revalorisées ; majoration pour trois enfants portée de 10 à 12 % pour les mères dès 2028, celle des pères supprimée peu à peu sans baisse du montant versé : non calculé ici.")
assert sl['chomeurs'] is None
sl['chomeurs'] = "Au-delà de 4 trimestres de chômage non cotisé sur toute la carrière, plus de trimestre de retraite validé sans cotiser (effet sur la pension future, non calculé ici)."
# (2) Mélenchon, plan « Comment nous allons abolir la pauvreté » (16/11, S327) : Vie quotidienne (life.py) ; abrogation des dispositions de la
#     loi pour le plein emploi sur le RSA ajoutée à la liste non comptée du plan (aucune proposition sur le RSA n'est affichée en Vie
#     quotidienne chez les 8 ; RSA de Zemmour et de Retailleau : fiches).
MISS('melenchon', "guichets physiques à moins de 15 minutes et versement automatique des prestations",
     "guichets physiques à moins de 15 minutes et versement automatique des prestations, abrogation des dispositions de la loi pour le plein emploi qui conditionnent le RSA à une durée minimale d'activité et renforcent les sanctions")
# (3) Situation de départ : compromis Sénat-Gouvernement sur le budget de la Sécurité sociale (titre de BFMTV du 17/11, article non ouvert) :
#     registre seulement (S138), rien de changé.

# --- review 54 : revue du 18/11 (18/11/2026) ; registre S323, S330 (résolus), S106, S138, S205, S208, S299, S336, S337 (mis à jour), S339 et suivants
# Décisions du 18/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 17 au 18/11, sources ouvertes le 18/11).
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 18/11 ; Ifop-Fiducial pour TF1-LCI, Le Figaro et Sud Radio (13-16/11,
#     notice 10384) entre, chaque score des cinq hypothèses relu sur la notice (colonne « publiés »), y compris l'hypothèse avec T. Riner (même
#     traitement que les deux hypothèses d'OpinionWay) ; elle remplace la vague Ifop du 27-29/10 ; cinq instituts ; notices de novembre sans
#     intentions de vote listées dans « exclus ». Ordre des candidats inchangé.
# (2) Attal, CSG sur les salaires (S322, S323) : correction de la lecture du 17/11. Sa page de campagne du 16/11 écrit qu'avec le « droit au
#     brut » il veut réduire l'écart entre brut et net « notamment par la suppression de la CSG sur les salaires, afin de permettre aux
#     travailleurs de gagner jusqu'à 270 euros nets supplémentaires par mois » : source écrite du candidat ; règle commune, l'écrit prime sur
#     l'oral (le message sur X disait « en moyenne ») : gain plafonné à 270 € nets par mois et par salarié. Fiche recalculée : CSG de chaque
#     salaire (9,2 % de 98,25 % du brut, brut ≈ net / 0,78, hypothèse du simulateur : 11,59 % du net), plafonnée à 270 € par mois (atteint à
#     2 330 € nets), sur la distribution officielle des salaires du privé en 2025 (Insee Première n° 2132, même source et même centre de tranche
#     que le barème de Glucksmann) : 75,4 % de la CSG sans plafond ; part appliquée à la CSG des salaires (DSS, base des fiches CSG, secteurs
#     privé et public : agents publics supposés répartis comme le privé, faute de distribution officielle ouverte par tranche, hypothèse dite
#     dans la note) ; impôt sur le revenu récupéré au taux commun (11,0 % de la part déductible) ; bornes de la règle commune. « Environ 50
#     milliards » (transcription automatique non officielle) : registre, pas de chiffre du camp. Simulateur : CSG supprimée, au prorata, plafonnée
#     à 270 € par mois ; ne s'ajoute pas au « droit au brut », dont elle est le moyen (règle du plus grand des deux, inchangée).
ATP = 'https://attalpresident.fr/actualites/gabriel-attal-lci-restos-du-coeur-nouveau-modele-social'
ATP_S = "Site de campagne de G. Attal, « Gabriel Attal sur LCI : réinventer le modèle social pour mieux rémunérer le travail » (16/11/2026)"
CIT_ATP = "Avec sa proposition de « droit au brut », il souhaite réduire l'écart entre le salaire brut et le salaire net, notamment par la suppression de la CSG sur les salaires, afin de permettre aux travailleurs de gagner jusqu'à 270 euros nets supplémentaires par mois."
m = M('attal', 'csg'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-90.3, -98.3, -81.7), (k['central'], k['low'], k['high'])
_fa = 0.092 * 0.9825 / 0.78; _cap = 270; _ref = round(_cap / _fa); assert _ref == 2330, _ref
_unc = sum(n * 1e3 * 12 * _mid(a, b) * _fa for a, b, n in FIG3); _cpd = sum(n * 1e3 * 12 * min(_mid(a, b) * _fa, _cap) for a, b, n in FIG3)
_ra = _cpd / _unc; assert (round(_unc / 1e9, 1), round(_cpd / 1e9, 1), round(_ra, 3)) == (69.8, 52.7, 0.754), (_unc, _cpd, _ra)
b_c = 110.4 * 0.89 * _ra; b_h = 110.4 * (2 / 3 + 0.18) * _ra
c0 = round(-(b_c - b_c * 6.8 / 9.2 * 0.11), 1); l0 = round(-b_c, 1); h0 = round(-(b_h - b_h * 6.8 / 9.2 * 0.171), 1)
assert (c0, l0, h0) == (-68.1, -74.1, -61.6), (c0, l0, h0)
m['proposal'] = ("Supprimer la CSG prélevée sur les salaires (9,2 %), « pour tous les salariés », comme moyen du « droit au brut », pour un gain « jusqu'à "
                 "270 euros nets supplémentaires par mois » ; financée par des économies sur le fonctionnement de l'État (montant non publié).")
m['claimed'] = "Non chiffré par écrit ; « jusqu'à 270 euros nets supplémentaires par mois » par salarié (site de campagne, 16/11/2026)"
m['estimates'].insert(0, {"source": ATP_S, "year": 2026, "value": "« " + CIT_ATP + " »", "low_md": None, "high_md": None, "url": ATP})
k.update(central=c0, low=l0, high=h0,
  formula=("CSG sur les revenus d'activité 2025, tous affectataires : 110,4 Md€ (DSS, PLFSS 2025, annexe 3 ; même base que les fiches CSG de Zemmour et de Lisnard) ; "
           "part prélevée sur les salaires : 89 % (DSS, 2023 : deux tiers sur le secteur privé, 18 % sur le secteur public, moins de 4 % sur d'autres rémunérations ; "
           "indépendants exclus, la mesure visant « tous les salariés ») → 98,3 Md€ sans plafond ; gain plafonné à 270 € nets par mois et par salarié (site de "
           "campagne) : CSG de chaque salaire = 9,2 % de 98,25 % du brut, brut ≈ net / 0,78 (hypothèse du simulateur), soit 11,59 % du net, plafond atteint à "
           "2 330 € nets ; appliqué à la distribution officielle des salaires du privé en 2025 (Insee : 18,5 millions d'EQTP par tranche de 100 € de salaire net, "
           "centre de chaque tranche, 1 250 € pour la tranche sous 1 300 €, même calcul que le barème de Glucksmann) : 52,7 Md€ au lieu de 69,8, soit 75,4 % ; "
           "même part pour les agents publics (hypothèse) → 98,3 × 75,4 % = 74,1 Md€ ; les 6,8 points déductibles redeviennent imposables : impôt sur le revenu "
           "récupéré au taux commun de 11,0 % (74,1 × 6,8/9,2 × 11,0 % ≈ 6,0) → −68,1 Md€ ; borne basse −74,1 (sans retour d'impôt sur le revenu) ; borne haute "
           "−61,6 (secteurs privé et public seuls, 84,7 % : 70,5 Md€, impôt récupéré au taux de 17,1 %)"),
  note=("Mesure publiée le 16/11/2026 (débat TF1-LCI ; message du candidat sur X le même soir) ; plafond écrit par la campagne le même jour (« jusqu'à 270 euros "
        "nets supplémentaires par mois », page de son site qui présente la suppression de la CSG comme le moyen du « droit au brut ») : règle commune, l'écrit "
        "prime sur l'oral (« en moyenne 270 euros nets » sur X) ; correction du 18/11/2026 (le 17/11, aucun plafond n'était appliqué : −90,3). Agents publics "
        "compris (« tous les salariés »), supposés répartis comme les salariés du privé faute de distribution officielle ouverte par tranche (notre "
        "hypothèse ; leurs salaires médians publiés par l'Insee sont plus élevés, ce qui ferait jouer le plafond plus souvent). Temps partiels comptés en "
        "équivalent temps plein, comme le barème de Glucksmann. Baisse sans calendrier : comptée entière en 2030 (règle commune), sans déduire le financement "
        "annoncé (économies sur le fonctionnement de l'État, non chiffrées). Coût d'« autour de 50 milliards » dit au débat selon une transcription "
        "automatique non officielle : non retenu (registre). Base 2025 non projetée en 2030. La baisse de cotisations du « droit au brut » (liste non "
        "comptée) ne s'y ajoute pas : la campagne présente la suppression de la CSG comme son moyen."))
k['inputs'].insert(1, {"label": "Plafond écrit (16/11/2026)", "value": "« " + CIT_ATP + " »", "source": ATP_S, "url": ATP})
k['inputs'].append({"label": "Distribution des salaires du privé (2025)", "value": "18,5 millions d'EQTP ; salaire net médian 2 238 € ; effectifs par tranche de 100 € (figure 3)", "source": "Insee Première n° 2132, « Les salaires dans le secteur privé en 2025 » (22/10/2026)", "url": IP2132})
sa = C['attal']['sim']; assert sa['salaire_net']['gain_mensuel'] == 324.1 and sa['salaire_net']['sans_plafond'], sa['salaire_net']
sa['salaire_net'] = {"gain_mensuel": _cap, "ref": _ref, "prorata": True, "public": "salariés et agents publics", "imposable": round(6.8 / 9.2, 3),
  "note": "Suppression de la CSG sur les salaires (9,2 % sur 98,25 % du salaire brut, brut ≈ net / 0,78), au prorata du salaire, plafonnée à 270 € nets par mois (« jusqu'à 270 euros nets supplémentaires par mois », site du candidat, 16/11/2026), plafond atteint vers 2 330 € nets (notre calcul) ; la baisse des cotisations du « droit au brut » ne s'y ajoute pas, la campagne présentant la suppression de la CSG comme son moyen ; appliquée aussi aux agents publics et aux enseignants, le candidat parlant de « tous les salariés » sans exclure le public (notre hypothèse)"}
MISS('attal', "barème, coût et économies non publiés ; articulation avec la suppression de la CSG sur les salaires, comptée à part depuis le 16/11/2026, non publiée)",
     "barème, coût et économies non publiés ; la campagne présente la suppression de la CSG sur les salaires, comptée dans sa fiche, comme le moyen du « droit au brut » (site, 16/11/2026) : rien de plus n'est compté)")
# (3) Le Pen, retraites (S336, S337) : chiffre du camp daté (2032 : 18,6 brut, 10,1 net, iFRAP, CNews, Public Sénat) ; économies annoncées par le
#     camp, toutes en 2032 et sans chiffrage indépendant : plancher de 160 trimestres 5,8, décote 2,7, majoration pour trois enfants réservée aux
#     mères 5, moitié des excédents de l'Unédic 1,2 (iFRAP), APA et ASPA suspendues au-delà de 3 000 € de pension (9,7 avec l'Unédic selon
#     Public Sénat ; « en cas de réversion » selon l'iFRAP) ; surcote : 2 de coût. Règle : économie comptée seulement avec un chiffrage
#     indépendant ou un paramètre publié et une base officielle ; aucune base officielle ouverte ne donne la dépense d'APA et d'ASPA des
#     bénéficiaires dont la pension dépasse 3 000 € (l'ASPA est réservée aux ressources sous 1 043,59 € par mois pour une personne seule) : non
#     comptées (liste). Capitalisation : « en moyenne 500 € » par an et 81 000 € de capital (Le Figaro, LCP, iFRAP ; 400 € et 70 000 € selon
#     BFMTV seul), Fonds de réserve pour les retraites mobilisé (« la vingtaine de milliards d'euros existants », LCP : stock, pas un flux) :
#     notes. Décote de 2,5 % ou de 5 % par trimestre, carrières longues gardées ou non : sources contradictoires, registre. iFRAP : coût du
#     volet âge « sous-estimé selon nos calculs », sans montant : note. Valeur de la fiche inchangée.
PSR = 'https://www.publicsenat.fr/actualites/politique/presidentielle-2027-que-contient-la-reforme-des-retraites-presentee-par-marine-le-pen'
PSR_S = "Public Sénat, réforme des retraites présentée par M. Le Pen (17/11/2026)"
IFR17 = 'https://www.ifrap.org/retraite/propositions-des-candidats-la-presidentielle-sur-les-retraites-la-realite-des-chiffres'
IFR17_S = "Fondation iFRAP, « Propositions des candidats à la présidentielle sur les retraites » (17/11/2026, mis à jour le 18/11)"
LCPC = 'https://lcp.fr/actualites/reforme-des-retraites-c-est-quoi-la-capitalisation-obligatoire-que-marine-le-pen-veut'
LCPC_S = "LCP, la capitalisation obligatoire du RN (17/11/2026)"
m = M('le-pen', 'retraites'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-25.8, -51.2, -11.8) and m['claimed_md'] == -10.1
m['claimed'] = "18,6 Md€ brut, 10,1 Md€ net en 2032 selon le RN (J.-P. Tanguy, coordinateur du pôle économie de la campagne, 17/11/2026)"
m['estimates'] += [{"source": IFR17_S, "year": 2026, "value": "« Récapitulatif (présentation de Jean-Philippe Tanguy) Coût brut des mesures d’âge et d’accompagnement 2032 : 18,6 Md€ Mesures de « réparation » immédiates (plancher 160 trimestres 5,8 Md€ ; décote : 2,7 Md€) Coût net : 10,1 Md€ » ; volet âge : « 9,5 milliards d'euros en 2031 selon le chiffrage du RN (chiffre sous-estimé selon nos calculs) »", "low_md": None, "high_md": None, "url": IFR17},
                   {"source": PSR_S, "year": 2026, "value": "« Le coût brut de la réforme est évalué par le RN à 18,6 milliards d’euros en 2032 » ; « Le RN estime que ces deux derniers leviers rapporteraient ensemble 9,7 milliards d’euros » (Unédic, APA et ASPA)", "low_md": None, "high_md": None, "url": PSR}]
k['inputs'] = [i for i in k['inputs'] if i['label'] != 'Coût selon le camp (17/11/2026)'] + [
    {"label": "Coût et économies selon le camp (2032)", "value": "« Coût brut des mesures d’âge et d’accompagnement 2032 : 18,6 Md€ Mesures de « réparation » immédiates (plancher 160 trimestres 5,8 Md€ ; décote : 2,7 Md€) Coût net : 10,1 Md€ Mesures additionnelles (surcote 2Md€, mesures pour les mères de 3 enfants 5 Md€, …) et mesures d’économies (suppression de l’ASPA ou APA en cas de réversion, affectation de la moitié des excédents de l’Unédic (1,2 Md€),…) »", "source": IFR17_S, "url": IFR17},
    {"label": "APA et ASPA (selon le camp)", "value": "« la suspension de l’allocation personnalisée d’autonomie (APA) et de l’allocation de solidarité aux personnes âgées (Aspa) pour les bénéficiaires disposant d’une pension supérieure à 3 000 euros. Le RN estime que ces deux derniers leviers rapporteraient ensemble 9,7 milliards d’euros. »", "source": PSR_S, "url": PSR},
    {"label": "Capitalisation : versement et capital (17/11/2026)", "value": "« le versement d'environ 500 euros chaque année sur le compte de capitalisation des salariés et fonctionnaires, sans prélèvement supplémentaire. Ce qui reviendrait en moyenne à accumuler un capital de 81 000 euros » ; « D'abord, s'appuyer sur la vingtaine de milliards d'euros existants du Fonds de réserve pour les retraites. »", "source": LCPC_S, "url": LCPC}]
_n85 = "8,5 Md€ d'économies selon le camp (18,6 brut moins 10,1 net), année non dite."
assert _nb(k['note']).count(_n85) == 1, k['note']
k['note'] = _nb(k['note']).replace(_n85, "8,5 Md€ d'économies en 2032 selon le camp (plancher de 160 trimestres 5,8, décote 2,7 : 18,6 brut moins 10,1 net) ; "
  "autres montants du camp pour 2032, non comptés faute de chiffrage indépendant ou de base officielle : majoration pour trois enfants réservée aux mères 5, "
  "moitié des excédents de l'Unédic 1,2, APA et ASPA suspendues au-delà de 3 000 € de pension (9,7 avec l'Unédic selon Public Sénat ; « en cas de "
  "réversion » selon l'iFRAP ; aucune base officielle ouverte pour ces bénéficiaires, l'ASPA étant réservée aux ressources sous 1 043,59 € par mois pour "
  "une personne seule), surcote 2 de coût. L'iFRAP juge le coût du volet âge selon le RN (9,5 Md€ en 2031) « sous-estimé selon nos calculs », sans "
  "montant. Capitalisation : « environ 500 euros chaque année » par actif, 81 000 € de capital en fin de carrière (Le Figaro, LCP, iFRAP ; 400 € et "
  "70 000 € selon BFMTV) ; le Fonds de réserve pour les retraites (« la vingtaine de milliards d'euros existants », LCP) serait mobilisé : stock déjà "
  "public, pas un flux annuel, sans effet compté. Décote de 2,5 % (Le Figaro, iFRAP) ou de 5 % (franceinfo, Public Sénat) par trimestre manquant, et "
  "carrières longues gardées « lorsqu'il s'avère plus avantageux » (Public Sénat) ou non (iFRAP) : sources contradictoires, sans effet sur le chiffrage.")
_m85 = "8,5 Md€ d'économies selon le camp, 18,6 Md€ brut moins 10,1 Md€ net, année non dite)"
MISS('le-pen', _m85, "8,5 Md€ d'économies en 2032 selon le camp : plancher 5,8, décote 2,7), mesures de la réforme des retraites chiffrées par le camp pour 2032 "
     "sans chiffrage indépendant ni base officielle ouverte (majoration pour trois enfants réservée aux mères : 5 Md€ d'économies ; moitié des excédents de "
     "l'Unédic affectée aux retraites : 1,2 Md€ ; APA et ASPA suspendues au-delà de 3 000 € de pension : 9,7 Md€ avec l'Unédic selon Public Sénat ; "
     "surcote : 2 Md€ de coût)")
# (4) Philippe, programme « Croire en nous » (volume 1, conférence de presse du 18/11 ; pages /programme/ mises à jour le 18/11 ; franceinfo,
#     Reuters) :
#     - règle d'or : déficit « sous 2,5 % » du PIB en fin de quinquennat (au lieu de 2 %), « près de 150 milliards d'économies », aucun nouvel
#       impôt pendant cinq ans : proposition et notes ; règle de procédure inscrite dans la Constitution : « exige une révision », inchangé ;
#     - « une trentaine » d'agences et d'opérateurs fusionnés, supprimés ou privatisés (liste non publiée : non comptée, pas la plupart des
#       agences, donc hors de la valeur commune de 0,26) ; France Travail privatisé : missions reprises (règle des agences nommées : 0 ;
#       privatisation = opération financière) ; CESE supprimé : inscrit dans la Constitution (titre XI), suppression par révision ; budget
#       officiel de 34 M€ (programme 126, PLF 2027), sous 1 Md€ : liste non comptée, même traitement que la ligne CESE de Zemmour (même mention
#       de la révision ajoutée chez lui) ;
#     - statut de fonctionnaire limité au régalien et aux enseignants, casseurs traités comme le terrorisme : Vie quotidienne (life.py) ; RSA
#       suspendu pour les délinquants condamnés et 30 % d'allocataires du RSA en moins : non comptés (économie sans chiffrage indépendant ni
#       paramètre suffisant), Vie quotidienne selon le plafond (non affichés, S106) ; livret derrière un formulaire, non téléchargé : registre.
PHCP = 'https://www.edouardphilippe.fr/programme/comptes-publics'; PHCP_S = "Site de campagne d'Édouard Philippe, programme « Finances publiques » (18/11/2026)"
FIPH18 = 'https://www.franceinfo.fr/politique/edouard-philippe/priorite-donnee-a-l-ecole-retablissement-des-comptes-publics-edouard-philippe-met-en-lumiere-plusieurs-mesures-de-son-programme-presidentiel_8287970.html'
FIPH18_S = "franceinfo, présentation du programme d'É. Philippe (18/11/2026)"
SEN126 = 'https://www.senat.fr/fileadmin/cru-1792598966/Commissions/Finances/2026-2027/PLF_2027/NP/NP_CCE_PLF_2027.pdf'
CIT_RO = "Ramener le déficit sous 2,5 % de la richesse nationale à la fin du quinquennat, soit près de 150 milliards d’économies."
CIT_AG = "Édouard Philippe veut fusionner, supprimer ou privatiser une trentaine d’agences et d’opérateurs de l’État qui font doublon, avec par exemple la privatisation de France Travail et la suppression du CESE."
m = M('philippe', 'regle_or'); assert m['verdict'] == 'bloque' and m['claimed'] == "Déficit de 2 % du PIB en fin de quinquennat"
m['proposal'] = "Inscrire dans la Constitution, par référendum dès le début du quinquennat, une règle d'or budgétaire ; déficit ramené sous 2,5 % du PIB à la fin du quinquennat."
m['claimed'] = "Déficit sous 2,5 % du PIB en fin de quinquennat, « près de 150 milliards d'économies » (site de campagne, 18/11/2026)"
m['estimates'].append({"source": PHCP_S, "year": 2026, "value": "« " + CIT_RO + " » ; « Ne créer aucun nouvel impôt pendant cinq ans. »", "low_md": None, "high_md": None, "url": PHCP})
m['claude']['inputs'] = (m['claude'].get('inputs') or []) + [{"label": "Objectif du 18/11/2026", "value": "« " + CIT_RO + " » ; effort « pour moitié sur les dépenses sociales (retraites, chômage, arrêts maladie), pour un quart sur l’État et les collectivités », le dernier quart par la croissance", "source": PHCP_S, "url": PHCP}]
m['claude']['note'] = ("L'effet dépend des mesures prises pour la respecter. Objectif porté le 18/11/2026 à un déficit « sous 2,5 % » du PIB en fin de quinquennat "
  "(2 % auparavant) ; « près de 150 milliards d'économies » (moitié dépenses sociales, un quart État et collectivités, un quart croissance) : non ventilées, "
  "non comptées au-delà des fiches ; engagement de ne créer « aucun nouvel impôt pendant cinq ans », sans effet chiffré.")
m = M('philippe', 'fonction'); k = m['claude']; assert m['verdict'] == 'sous_conditions' and (k['central'], k['low'], k['high']) == (5.4, 5.2, 7.7)
m['proposal'] = ("Ne pas remplacer un départ à la retraite sur trois « dans les fonctions de bureau », 250 000 postes en moins sur le quinquennat ; fusionner, supprimer "
                 "ou privatiser une trentaine d'agences et d'opérateurs de l'État, dont la privatisation de France Travail.")
k['inputs'].append({"label": "Agences (18/11/2026)", "value": "« " + CIT_AG + " »", "source": PHCP_S, "url": PHCP})
_ng = "Opérateurs et agences : « des dizaines » fusionnés ou supprimés (site de campagne), liste non publiée,"
assert _nb(k['note']).count(_ng) == 1, k['note']
k['note'] = _nb(k['note']).replace(_ng, "Opérateurs et agences : « une trentaine » fusionnés, supprimés ou privatisés (site de campagne, 18/11/2026), liste non publiée hors deux exemples,") + (
  " France Travail privatisé : missions reprises par une autre structure, 0 hors de la valeur commune (règle des agences nommées) ; suppression du CESE, inscrit "
  "dans la Constitution : listée à part, non comptée (révision de la Constitution ; budget officiel de 34 M€, même traitement que chez Zemmour). Statut de "
  "fonctionnaire limité aux fonctions régaliennes et aux enseignants (franceinfo, 18/11/2026) : sans effet chiffré.")
_kr = "durée du RSA limitée pour inciter à la reprise du travail (programme du 12/11/2026 : durée non publiée ; même base que le RSA limité à trois ans de Zemmour dès qu'une durée est publiée)"
MISS('philippe', _kr, _kr + ", 30 % d'allocataires du RSA en moins (site, 18/11/2026 : suivi individuel, métiers en tension, contrôle ; économie sans chiffrage "
     "indépendant ni calendrier), RSA suspendu automatiquement pour les délinquants condamnés sauf décision du maire (site, 18/11/2026 : nombre de "
     "bénéficiaires concernés sans source officielle ouverte)")
MISS_ADD('philippe', "« près de 150 milliards d'économies » pour un déficit sous 2,5 % du PIB en fin de quinquennat (site, 18/11/2026 : non ventilées au-delà "
         "des fiches), une trentaine d'agences et d'opérateurs fusionnés, supprimés ou privatisés (liste non publiée ; France Travail privatisé : missions "
         "reprises, 0), suppression du CESE (inscrit dans la Constitution : exige une révision ; budget officiel de 34 M€, programme 126, PLF 2027)")
MISS('zemmour', "CESE et Ceser 0,07), ", "CESE et Ceser 0,07, le CESE étant inscrit dans la Constitution : exige une révision), ")
# (5) Glucksmann (entretien au groupe EBRA du 17/11, rapporté par 6Médias avec L'Express) : baisse de la CSG « dès septembre 2027 », « du Smic
#     jusqu'à 4 000 euros net » : règle du simulateur, un barème publié par écrit prime sur l'oral : barème du 4/11 gardé (gain plafonné à
#     environ 119 € au-delà de 44 808 € bruts par an, pour tous les salaires au-dessus) ; écart au-delà de 4 000 € net : note et registre ;
#     « dès septembre 2027 » : entier en 2030, rien à changer ; 62 ans reconfirmé : source ; régularisation : life.py.
GEX = 'https://actu.orange.fr/politique/presidentielle-2027-jean-luc-melenchon-perdra-au-second-tour-affirme-raphael-glucksmann-l-express-via-6medias-CNT000002tNlSa.html'
GEX_S = "6Médias avec L'Express (Orange Actu), entretien de R. Glucksmann au groupe EBRA (17/11/2026)"
CIT_GCSG = "Si je suis élu, dès septembre 2027, je baisserai la CSG de manière progressive sur les salaires, du Smic jusqu'à 4 000 euros net par mois. Cela correspond par exemple à un gain immédiat de 100 euros de salaire par mois pour un salarié à 2 000 euros net"
m = M('glucksmann', 'heritages'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-9.1, -22.9, 0.4)
m['estimates'].append({"source": GEX_S, "year": 2026, "value": "« " + CIT_GCSG + " »", "low_md": None, "high_md": None, "url": GEX})
k['note'] += (" Entretien du 17/11/2026 : baisse « dès septembre 2027 », « du Smic jusqu'à 4 000 euros net par mois » (oral) ; le barème écrit du simulateur de la "
              "campagne prime (règle commune) : gardé, avec son gain plafonné pour tous les salaires au-delà de 44 808 € bruts par an, y compris au-delà de "
              "4 000 € nets, jusqu'à un texte écrit qui dise autre chose.")
sg = C['glucksmann']['sim']['salaire_net']; assert sg.get('bareme')
sg['note'] += " ; « du Smic jusqu'à 4 000 euros net par mois » à l'oral (17/11/2026) : le barème écrit, qui garde le gain au-delà, prime"
m = M('glucksmann', 'retraites')
m['estimates'].append({"source": GEX_S, "year": 2026, "value": "« pour un âge de référence de départ à la retraite fixé à 62 ans, en incitant ceux qui le peuvent à partir plus tard et en permettant aux métiers les plus pénibles de partir plus tôt »", "low_md": None, "high_md": None, "url": GEX})
# (6) Retailleau (Sud Radio, 18/11) : décote « de -7 % » à 63 ans à l'oral ; ses fiches presse du 12/10 (avecretailleau.fr) écrivent « une décote de
#     7 % par année manquante » : l'écrit prime, fiche et simulateur inchangés (registre) ; « deux mois de facture électrique en moins » par
#     l'arrêt des subventions aux renouvelables : sans montant ni calcul publié, non compté (simulateur : note ; liste) ; conseil juridique dans
#     les centres de rétention confié à l'OFII : Vie quotidienne (life.py).
SRR = 'https://www.sudradio.fr/sud-radio/bruno-retailleau-la-primaire-naura-pas-lieu-si-on-inclut-eric-zemmour'
k = M('retailleau', 'retraites')['claude']
k['note'] += " Sud Radio (18/11/2026) : départ à 63 ans « avec une décote de -7 % » à l'oral ; les fiches presse écrites du camp (12/10/2026) disent « une décote de 7 % par année manquante » : l'écrit prime, 7 % par an retenus."
srt = C['retailleau']['sim']; srt['tous'] = (srt.get('tous') or []) + ["Électricité : « deux mois de facture électrique en moins » par an annoncés (Sud Radio, 18/11/2026), par l'arrêt des subventions aux énergies renouvelables : montant et calcul non publiés, non calculé ici."]
MISS_ADD('retailleau', "baisse de la facture d'électricité de « deux mois de facture » par an (Sud Radio, 18/11/2026 : montant et calcul non publiés), conseil juridique des étrangers en centre de rétention confié à l'OFII au lieu des associations (Sud Radio, 18/11/2026 : coût non publié)")
# (7) Lisnard, tribune sur les retraites (Le Figaro ; reprise sur le site de Nouvelle Énergie le 17/11 ; S330) : étage de capitalisation collective
#     obligatoire en plus d'une « répartition réformée » (note de « retraites » ; transition « bientôt » détaillée, S312) ; fin des régimes spéciaux
#     et convergence public-privé (Vie quotidienne, non comptée : aucun paramètre) ; désindexer « certaines années » les plus hautes pensions, sans
#     seuil (note de « gel_pensions », seuil de 2 200 € gardé) ; socle de pension : la fiche disait 1 000 €, la page du parti mise à jour le
#     16/10/2026 écrit « autour de 1 200 euros » (citation d'une tribune de 2023) : source de 2026 la plus récente gardée (registre).
NETR = 'https://www.unenouvelleenergie.fr/pour-une-reforme-des-retraites-qui-reconcilie-les-generations/'
NETR_S = "Nouvelle Énergie, tribune de D. Lisnard parue dans Le Figaro, « Pour une réforme des retraites qui réconcilie les générations » (17/11/2026)"
NECAP = 'https://www.unenouvelleenergie.fr/questions/quel-candidat-propose-la-retraite-par-capitalisation/'
NECAP_S = "Nouvelle Énergie, « Quel candidat à la présidentielle 2027 propose la retraite par capitalisation ? » (mise à jour le 16/10/2026)"
m = M('lisnard', 'retraites'); k = m['claude']
assert m['proposal'] == "Âge à 65 ans, socle par répartition (minimum 1 000 €/mois), bascule progressive vers la capitalisation."
m['proposal'] = "Âge à 65 ans, socle par répartition (pension minimale autour de 1 200 €/mois), étage de capitalisation collective obligatoire, bascule progressive vers la capitalisation."
m['estimates'] += [{"source": NETR_S, "year": 2026, "value": "« Un étage de capitalisation collective obligatoire doit compléter une répartition réformée et une capitalisation libre. » ; « La transition devra être financée car les pensions resteront dues pendant que les actifs constitueront leur épargne. »", "low_md": None, "high_md": None, "url": NETR},
                   {"source": NECAP_S, "year": 2026, "value": "« un socle par répartition maintenu autour de 1 200 euros de pension mensuelle »", "low_md": None, "high_md": None, "url": NECAP}]
_iv = [i for i in k['inputs'] if i['label'] == 'Minimum vieillesse 2026']; assert len(_iv) == 1
_iv[0]['value'] = "1 043,59 €/mois (socle visé : autour de 1 200 €/mois)"
k['note'] += (" Tribune du 17/11/2026 : étage de capitalisation collective obligatoire, en plus d'une « répartition réformée » et d'une capitalisation libre, "
              "transition « bientôt » détaillée (taux et coût non publiés) ; fin des régimes spéciaux et convergence des règles du public et du privé "
              "(sans paramètre, non comptée). Socle : « autour de 1 200 euros » de pension mensuelle (page du parti mise à jour le 16/10/2026), au lieu de "
              "1 000 € dans une source antérieure : la source de 2026 la plus récente est gardée ; sans paramètre de financement, non compté.")
k = M('lisnard', 'gel_pensions')['claude']
k['note'] += " Tribune du 17/11/2026 : « certaines années désindexer les pensions les plus élevées » (sans seuil ni durée) : seuil de 2 200 € et un an de gel gardés."
r = C['lisnard']['sim']['retraite']; assert r['regle'] == "Âge légal 65 ans ; socle par répartition, minimum de 1 000 €/mois ; bascule progressive vers la capitalisation."
r['regle'] = "Âge légal 65 ans ; socle par répartition, pension minimale autour de 1 200 €/mois (non calculé ici) ; étage de capitalisation collective obligatoire, bascule progressive vers la capitalisation."
MISS_ADD('lisnard', "fin des régimes spéciaux et convergence des règles de retraite du public et du privé (tribune du 17/11/2026 : paramètres non publiés), socle de pension autour de 1 200 € par mois (page du parti, 16/10/2026 : financement non publié)")
# (8) Situation de départ (S138, S205, S299) : Sénat, budget de la Sécurité sociale adopté en 1re lecture le 18/11 (scrutin n° 118 : 201 pour,
#     124 contre), avec le rétablissement de la réforme des retraites de 2023 (scrutin n° 112), articles 34 et 35 supprimés, article 37 gardé à un
#     an, ONDAM de 277,9 Md€ ; commission mixte paritaire annoncée le 26/11 : rien de définitif, valeurs communes inchangées. Loi logement :
#     article 6 réécrit le 17/11 (amendement n° 85 : fin des interdictions de location fondées sur le DPE), vote solennel le 24/11 : situation de
#     départ de la proposition de Retailleau du même type à revoir au vote final (registre). SMIC : aucun décret au Journal officiel du 18/11.
D['asof'] = '18 novembre 2026'

# --- review 55 : barème de l'impôt sur le revenu de Mélenchon au simulateur (21/11/2026)
# Constat du porteur du projet : le simulateur applique les réformes de l'impôt sur le revenu de Le Pen (part entière dès le 2e enfant), Lisnard
# (quotient sans plafond, CSG déductible) et Philippe (jeunes parents), pas celle de Mélenchon. Sources ouvertes le 21/11/2026 :
#   - programme du 6/11/2026 (chapitre « Partager les richesses ») : « Rendre l’impôt sur le revenu plus progressif avec un barème à 14 tranches
#     contre 5 aujourd’hui » (mesure clé), « Mettre fin au quotient conjugal », « Créer un crédit d’impôt par enfant pour toutes les familles » ;
#     chapitre « Mettre en sécurité sociale » 1 : cotisation sociale universelle fusionnant cotisations et CSG « avec une part progressive selon
#     les revenus » ; aucun seuil, aucun taux, aucun montant de crédit ;
#   - note budgétaire du 14/10/2026 (p. 14) : « Nous réformerons l’impôt sur le revenu au cours du mandat pour le rendre plus progressif avec
#     l’instauration de 14 tranches » ; aucun rendement dans les 106,4 Md€ de recettes ;
#   - amendement n° I-316 au projet de loi de finances pour 2027 (déposé le 7/10/2026 par É. Coquerel et le groupe LFI, dont M. Bompard,
#     M. Panot ; rejeté le 15/10) : barème complet à 14 tranches (0 % jusqu'à 10 653 €, puis 5 ; 10 ; 15 ; 20 ; 25 ; 27,5 ; 32,5 ; 40 ; 45 ;
#     50 ; 55 ; 65 ; 70 % au-delà de 400 000 € par part) et garantie : « Lorsque le salaire net mensuel d’un contribuable n’excède pas 4 000 €,
#     l’impôt […] ne peut excéder celui qui aurait résulté de l’application du précédent barème en vigueur » ; exposé : « Nous portons cette
#     réforme de fond avec l'Avenir en commun et son candidat Jean-Luc Mélenchon » ; recette : « plusieurs milliards d’euros », sans montant ;
#   - simulateur du parti (impots.lafranceinsoumise.fr) : « en cours de mise à jour avec le programme L'Avenir en commun » (21/11), sans barème.
# Décisions (règles communes) :
# (1) Simulateur : un gain ou une perte publiés et confirmés en 2026 comptent, même hors total ; le barème complet est publié en 2026 par le
#     groupe parlementaire du candidat, au nom du programme et du candidat (source qui parle pour lui), et le programme du 6/11 reprend les
#     14 tranches : appliqué, avec le même calcul que les autres réformes de l'impôt (revenu imposable du simulateur, décote et quotient familial
#     actuels, que l'amendement ne modifie pas ; actifs et retraités, seul ou en couple ; après la fin du quotient conjugal pour un couple sans
#     enfant), pertes comptées comme les gains ; garantie des 4 000 € appliquée au revenu net saisi (salaire ; pour un indépendant ou un retraité,
#     même seuil sur le revenu net, hypothèse écrite dans la note, l'exposé visant « celles et ceux qui touchent » moins de 4 000 € nets) ; en
#     couple imposé ensemble, quand chacun des deux revenus est sous le seuil. Gains de salaire : impôt dû calculé au barème du candidat (règle
#     « réforme de l'impôt du candidat comprise »). Crédit d'impôt par enfant (montant non publié) et part progressive de la cotisation sociale
#     universelle (taux non publiés) : notes sans montant. Taux de 90 % au-delà de 400 000 € cité par des sites non officiels : non retenu.
# (2) Fiche : la réforme est une recette (« plusieurs milliards d’euros », exposé) ; recette comptée seulement avec un chiffrage indépendant ou
#     un paramètre publié et une base officielle permettant un calcul vérifiable ; aucun chiffrage indépendant de ce barème (le chiffrage de
#     l'Institut Montaigne de 2022 porte sur un autre barème, que le candidat n'avait pas publié) ; le rendement d'un barème par part, avec
#     quotient familial, décote et garantie selon le salaire, ne se calcule pas sur les tableaux publics par tranche de revenu fiscal de référence
#     (microsimulation) : liste « non comptée », avec le paramètre, comme les autres recettes de LFI sans chiffrage (règle des recettes) ;
#     réforme prévue « au cours du mandat » (note du 14/10). Total inchangé.
IRM = 'https://www.assemblee-nationale.fr/dyn/17/amendements/AMANR5L17PO838901B3210P1D1N000316'
sm = C['melenchon']['sim']
sm['ir_bareme'] = {
    'tranches': [[10653, 0.05], [15967, 0.10], [21294, 0.15], [28743, 0.20], [32968, 0.25], [36159, 0.275], [39652, 0.325], [45791, 0.40],
                 [63893, 0.45], [104291, 0.50], [146015, 0.55], [261173, 0.65], [400000, 0.70]],
    'garantie': 4000, 'url': IRM,
    'court': "barème à 14 tranches du candidat",
    'note': "Impôt sur le revenu à 14 tranches, de 0 à 70 % (programme du 6/11/2026 ; seuils et taux de l'amendement du groupe LFI au budget 2027, déposé le 7/10/2026 « avec l'Avenir en commun et son candidat »), décote et quotient familial actuels ; jusqu'à 4 000 € net par mois, pas plus d'impôt qu'aujourd'hui (garantie publiée, appliquée ici à tout revenu net, salaire, revenu d'indépendant ou pension)",
    'garantie_txt': "garantie des 4 000 € appliquée : impôt ramené à celui d'aujourd'hui",
    'enfants': "Crédit d'impôt par enfant pour toutes les familles (programme du 6/11/2026) : montant non publié, non calculé ici."}
assert len(sm['ir_bareme']['tranches']) + 1 == 14
a0 = "Impôt sur le revenu à 14 tranches : hausse annoncée pour les hauts revenus, seuils non publiés."; assert sm['extra'] == a0 and sm['extra_min'] == 4000
sm['extra'] = "Cotisation sociale universelle fusionnant les cotisations et la CSG, « avec une part progressive selon les revenus » (programme du 6/11/2026) : taux non publiés, non calculé ici."
del sm['extra_min']
a0 = "Pas de mesure spécifique publiée ; concernés par le barème de l'impôt sur le revenu à 14 tranches."; assert sm['independants'] == a0
sm['independants'] = "Pas de mesure spécifique publiée ; le barème de l'impôt sur le revenu à 14 tranches est appliqué à votre revenu (ligne « Impôt »)."
MISS_ADD('melenchon', "impôt sur le revenu à 14 tranches, de 0 à 70 %, avec garantie jusqu'à 4 000 € net par mois (barème publié dans l'amendement du groupe LFI au budget 2027, 7/10/2026, appliqué au simulateur ; recette annoncée de « plusieurs milliards d'euros », sans montant ni chiffrage indépendant de ce barème, réforme prévue « au cours du mandat »)")
D['asof'] = '21 novembre 2026'

# --- review 56 : revue du 21/11 (21/11/2026) ; registre S202, S345 (résolus), S008, S106, S138, S205, S299, S312, S320, S331, S332, S337, S339 (mis à jour), S350 et suivants
# Décisions du 21/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 18 au 21/11, sources ouvertes le 21/11).
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 21/11 ; Toluna Harris Interactive (3-5/11) sort (plus de 15 jours) ;
#     YouGov pour Le HuffPost (12-17/11, notice 10382, en ligne depuis le 19/11) entre à la place de sa vague du 12-15/10 : cinq hypothèses,
#     chaque score relu sur la notice (colonne « Pondérés », celle de la notice YouGov précédente), y compris l'hypothèse avec D. de Villepin et
#     T. Riner (même traitement qu'Ifop-Fiducial et OpinionWay) ; Ifop-Fiducial pour Sud Radio (2-4/11, notice 10392) : plus de 15 jours,
#     antérieure à la vague Ifop retenue ; notices sans intentions de vote dans « exclus ». Cinq instituts ; ordre des candidats inchangé.
# (2) Attal (L'Heure de vérité, France 2, 19/11 ; franceinfo, article du 19/11 et vidéo du 20/11) :
#     - CSG (S345) : franceinfo, média reconnu, rapporte « une baisse de cotisations pour les salariés de 50 milliards d'euros », « un choc » de
#       cotisations sociales : même ordre de grandeur que l'« autour de 50 milliards » du débat du 16/11 ; la campagne présente la suppression de
#       la CSG comme le moyen du « droit au brut » : chiffre du camp de la fiche (−50) ; la valeur comptée reste notre calcul sur le texte écrit
#       (CSG supprimée, plafond de 270 € par mois).
#     - Année blanche : la source la plus récente la décrit comme un gel des dépenses de l'État la première année du mandat, Éducation nationale
#       exceptée, 15 Md€ « selon ses calculs », et redit la non-revalorisation des pensions « hormis les toutes petites retraites ». Règles : une
#       économie n'est comptée qu'avec un chiffrage indépendant ou un paramètre publié et une base officielle ; aucun chiffrage indépendant du gel
#       des dépenses de l'État, dont l'économie dépend de la hausse évitée, qu'aucune base officielle ne donne pour 2028 (pas de loi de
#       programmation au-delà de 2027), et qui recoupe des fiches déjà comptées sur ces dépenses (100 000 postes) : listé non compté avec le
#       chiffre du camp. Pensions : seuil et durée non redits le 19/11 (paramètre non publié, dit dans l'obstacle) ; une source plus récente
#       moins précise ne remplace pas une source précise qu'elle ne contredit pas (même règle que le gel des pensions de Lisnard le 18/11, seuil
#       et un an gardés) : gel d'un an en 2028, prestations comprises, gardé ; valeur inchangée (+5,0). Simulateur : même gel, note complétée.
#     - IA : « 30 millions d'actifs » formés, toute la population active, avec les crédits du CPF et de France Travail (au lieu de 20 millions de
#       salariés) : proposition de la fiche « ia » (non chiffrable, inchangée) ; Vie quotidienne (life.py). Retraites : système universel aux
#       mêmes règles pour tous, pilotage confié aux partenaires sociaux : note. Un référendum par an : Vie quotidienne (source).
ATHV = 'https://www.franceinfo.fr/politique/gabriel-attal/primaire-racisme-referendums-ia-ce-qu-il-faut-retenir-de-l-interview-de-gabriel-attal-dans-l-emission-l-heure-de-verite-sur-france-2_8290544.html'
ATHV_S = "franceinfo, ce qu'il faut retenir de l'entretien de G. Attal dans L'Heure de vérité, France 2 (19/11/2026)"
ATHVV = 'https://www.franceinfo.fr/replay-magazine/france-2/l-heure-de-verite/video-gabriel-attal-interroge-par-neila-latrous-dans-l-heure-de-verite-comment-convaincre-les-jeunes_8290673.html'
ATHVV_S = "franceinfo, vidéo de L'Heure de vérité, France 2 : G. Attal interrogé par N. Latrous (19/11/2026, publiée le 20/11)"
CIT_A50 = "promettant \"un choc\" de cotisations sociales à hauteur de 50 milliards d'euros pour redonner du pouvoir d'achat aux Français"
CIT_AB = "S'il est élu en 2027, le candidat promet une \"année blanche\" pour les dépenses de l'Etat : celles-ci n'augmenteraient pas durant la première année du mandat, dans l'objectif d'économiser 15 milliards d'euros, selon ses calculs. Seul le budget de l'Education nationale serait épargné, car \" [sa] priorité, c'est l'école\"."
CIT_AP = "j'ai assumé de lui dire qu'hormis les toutes petites retraites, j'assumerais de ne pas revaloriser les retraites, ce qui permettra de financer ma mesure pour améliorer le salaire"
m = M('attal', 'csg'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-68.1, -74.1, -61.6) and m['claimed_md'] is None
m['claimed'] = ("50 Md€ de baisse de cotisations des salariés (« un choc » de 50 milliards d'euros, L'Heure de vérité, France 2, 19/11/2026, rapporté par "
                "franceinfo) ; « jusqu'à 270 euros nets supplémentaires par mois » par salarié (site de campagne, 16/11/2026)")
m['claimed_md'] = -50
m['estimates'].append({"source": ATHV_S, "year": 2026, "value": "« " + CIT_A50 + " » ; « Gabriel Attal, qui plaide pour une baisse de cotisations pour les salariés de 50 milliards d’euros »", "low_md": -50, "high_md": -50, "url": ATHV})
_n50 = "Coût d'« autour de 50 milliards » dit au débat selon une transcription automatique non officielle : non retenu (registre)."
assert _nb(k['note']).count(_n50) == 1
k['note'] = _nb(k['note']).replace(_n50, "Coût de 50 Md€ : chiffre du camp (« un choc » de cotisations sociales de 50 milliards d'euros, L'Heure de vérité, 19/11/2026, "
  "rapporté par franceinfo ; même ordre de grandeur que l'« autour de 50 milliards » du débat du 16/11) ; notre calcul, sur le plafond écrit de 270 € par mois, "
  "reste la valeur comptée.")
m = M('attal', 'annee_blanche'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (5.0, 1.8, 6.0) and m['claimed_md'] is None
m['proposal'] = ("« Année blanche » la première année du mandat (2028) : dépenses de l'État sans hausse, Éducation nationale exceptée ; toutes les prestations "
                 "sociales gelées, sauf les « toutes petites retraites » (seuil non défini).")
m['claimed'] = ("15 Md€ « selon ses calculs » pour l'année blanche des dépenses de l'État (L'Heure de vérité, France 2, 19/11/2026, rapporté par franceinfo) ; "
                "inclus dans les 150 Md€ d'économies du quinquennat")
m['obstacle'] = "Vote en loi de finances et de financement de la Sécurité sociale ; seuil des « toutes petites retraites » épargnées non publié."
m['estimates'] += [{"source": ATHV_S, "year": 2026, "value": "« " + CIT_AB + " »", "low_md": None, "high_md": None, "url": ATHV},
                   {"source": ATHVV_S, "year": 2026, "value": "« " + CIT_AP + " »", "low_md": None, "high_md": None, "url": ATHVV}]
assert k['note'] == "Dépend de l'inflation en 2028 et du seuil des petites retraites"
k['note'] = ("Dépend de l'inflation en 2028 et du seuil des petites retraites. L'Heure de vérité (19/11/2026) : « année blanche » pour les dépenses de l'État, "
  "qui n'augmenteraient pas la première année du mandat, Éducation nationale exceptée, 15 Md€ « selon ses calculs » : listée à part, non comptée (aucun "
  "chiffrage indépendant ; l'économie dépend de la hausse des dépenses évitée, qu'aucune base officielle ne donne pour 2028, et recoupe des fiches déjà "
  "comptées sur ces dépenses) ; les 15 Md€ portent sur les dépenses de l'État et non sur les prestations comptées ici, d'où l'absence de chiffre du camp "
  "comparable. Pensions non revalorisées « hormis les toutes petites retraites », sans seuil ni durée redits : le gel d'un an en 2028 et le seuil "
  "inconnu sont gardés (une source moins précise qui ne contredit pas la précédente ne la remplace pas, même règle que le gel des pensions de Lisnard).")
sa = C['attal']['sim']; assert sa['gel_note'].startswith("Pensions et prestations non revalorisées en 2028")
sa['gel_note'] += " ; « hormis les toutes petites retraites » (19/11/2026)"
m = M('attal', 'ia'); assert m['proposal'].endswith("; 20 millions de salariés formés.")
m['proposal'] = m['proposal'].replace("; 20 millions de salariés formés.", "; 30 millions d'actifs formés, toute la population active, avec les crédits du CPF et de France Travail.")
m['estimates'].append({"source": ATHV_S, "year": 2026, "value": "« Il veut s'inspirer de la Finlande en formant 30 millions d'actifs à l'IA. \"C'est possible. On a les moyens pour le faire\" , avec \"les crédits du CPF, France Travail\" »", "low_md": None, "high_md": None, "url": ATHV})
m['claude']['note'] += " Formation de 30 millions d'actifs à l'IA (19/11/2026, au lieu de 20 millions de salariés) financée par les crédits du CPF et de France Travail : redéploiement de crédits existants, sans coût publié, non compté."
m = M('attal', 'retraites')
m['estimates'].append({"source": ATHV_S, "year": 2026, "value": "« Je propose qu’on crée un nouveau système universel avec les mêmes règles pour tout le monde » ; « L'élu des Hauts-de-Seine souhaite confier le pilotage de ce nouveau système aux partenaires sociaux. »", "low_md": None, "high_md": None, "url": ATHV})
m['claude']['note'] += " L'Heure de vérité (19/11/2026) : « nouveau système universel avec les mêmes règles pour tout le monde », pilotage confié aux partenaires sociaux : paramètres toujours non publiés."
MISS_ADD('attal', "« année blanche » des dépenses de l'État la première année du mandat, Éducation nationale exceptée (15 Md€ « selon ses calculs », L'Heure de vérité, "
         "19/11/2026 : aucun chiffrage indépendant ; l'économie dépend de la hausse des dépenses évitée, qu'aucune base officielle ne donne pour 2028, et recoupe "
         "des fiches comptées sur ces dépenses, dont les 100 000 postes)")
# (3) Philippe (page « Logement » du site de campagne, mise à jour le 20/11 ; page « Handicap », 20/11) :
#     - réduction de loyer de solidarité (RLS) supprimée « intégralement », « en contrepartie d'objectifs élevés de production à négocier avec les
#       bailleurs » : la RLS baisse le loyer des allocataires du parc social et l'APL « à hauteur de 98 % de la réduction de loyer », les bailleurs
#       sociaux en supportant le coût (PAP 2026, programme 109) ; la supprimer rend cette part de l'APL à la charge de l'État : dépense. Montant
#       officiel : 0,9 Md€ en 2026, stabilisé dans le PLF 2027 (ministre du Logement au Sénat, 28/10/2026 ; Banque des Territoires, 29/10/2026 ;
#       Maire-info, 2/10/2026) ; 1,3 Md€ de 2021 à 2024 et dans le PLF 2026 initial, 1,1 Md€ en 2025 (Sénat, rapport général sur le PLF 2026).
#       Bailleurs sociaux hors des administrations publiques. Aucun chiffre du camp. Fiche de moins de 1 Md€ gardée (règle des fiches) :
#       −0,9 × 98 % = −0,88 → −0,9 ; bornes −1,3 (RLS à son niveau de 2021-2024) et −0,8 (90 %, bas de la fourchette du Sénat). Aucune mesure
#       du même type chez les 7 autres. Verdict : loi de finances, faisable (dépense non financée dans la mesure).
#     - IFI supprimé sur les logements loués en longue durée et prélèvement forfaitaire unique sur les revenus de ces locations (30 % selon
#       l'AFP, taux non écrit sur la page) : aucune base officielle ouverte ne donne la part de l'IFI assise sur les logements loués ni les
#       revenus fonciers par taux marginal (même règle que la flat tax de Lisnard) : listés non comptés ; TVA des logements neufs affectée aux
#       maires : redistribution entre administrations, montant non publié, listée ; moratoires (normes, RE2020, passoires) : règles, sans effet
#       budgétaire publié (Vie quotidienne) ; « frais de notaire » précisés (premier achat de la résidence principale des moins de 35 ans ;
#       plafond, compensation et coût non publiés, S320) ; donations pour un premier achat : ligne des plafonds de donation précisée.
#     - Handicap : cumul intégral de l'AAH et des revenus du travail pendant un an (six mois aujourd'hui), MDPH en deux puis trois mois, 15 jours
#       de répit par an pour les proches aidants les plus mobilisés, 100 000 logements adaptés d'ici 2035 : coûts non publiés, aucune base
#       officielle ouverte des allocataires qui reprennent un emploi : listés non comptés.
RLSP = 'https://www.edouardphilippe.fr/programme/logement'; RLSP_S = "Site de campagne d'Édouard Philippe, programme « Logement » (mis à jour le 20/11/2026)"
HANP = 'https://www.edouardphilippe.fr/programme/handicap'
PAP26 = 'https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087954/file/PAP2026_BG_Cohesion_territoires_VA.pdf'
BDT = 'https://www.banquedesterritoires.fr/face-au-senat-vincent-jeanbrun-tente-de-defendre-un-budget-de-responsabilite-pour-le-logement'
SEN26L = 'https://www.senat.fr/rap/l25-139-35-1/l25-139-35-11.pdf'
CIT_RLS = "la création, en loi de finances initiale pour 2018, de la réduction de loyer de solidarité (RLS) dans le parc social en locatif ordinaire. Celle-ci a induit une baisse forfaitaire de loyer pour ses bénéficiaires, permettant une baisse corrélative du montant des aides personnalisées au logement, à hauteur de 98 % de la réduction de loyer."
assert not any(m['id'] == 'rls' for m in C['philippe']['measures'])
assert not any('RLS' in json.dumps(m, ensure_ascii=False) or 'loyer de solidarité' in json.dumps(m, ensure_ascii=False) for c0 in D['candidates'] for m in c0['measures'])
_rc, _rl, _rh = round(-0.9 * 0.98, 1), round(-1.3 * 0.98, 1), round(-0.9 * 0.90, 1); assert (_rc, _rl, _rh) == (-0.9, -1.3, -0.8), (_rc, _rl, _rh)
ADD('philippe', {'id': 'rls', 'theme': 'social', 'title': "Suppression de la réduction de loyer de solidarité",
  'proposal': "Supprimer intégralement la réduction de loyer de solidarité (RLS) du parc social, en contrepartie d'objectifs de production de logements négociés avec les bailleurs sociaux.",
  'claimed': "Non chiffré", 'claimed_md': None,
  'estimates': [{"source": RLSP_S, "year": 2026, "value": "« Édouard Philippe va-t-il supprimer la réduction de loyer de solidarité (RLS) ? Oui, intégralement. »", "low_md": None, "high_md": None, "url": RLSP}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi de finances ; " + FNP + ".",
  'claude': {'id': 'rls', 'central': _rc, 'low': _rl, 'high': _rh, 'method': 'ascendant',
    'formula': ("RLS 2027 : 0,9 Md€, stabilisée au niveau de 2026 dans le projet de loi de finances (ministre du Logement au Sénat, 28/10/2026) ; la RLS réduit "
                "l'APL des locataires concernés à hauteur de 98 % de la baisse de loyer, à la charge des bailleurs sociaux (PAP 2026, programme 109) ; la supprimer "
                "rend cette part de l'APL à la charge de l'État : 0,9 × 98 % ≈ −0,9 Md€ ; borne basse −1,3 (RLS à son niveau de 2021 à 2024, 1,3 Md€) ; borne "
                "haute −0,8 (part compensée de 90 %, bas de la fourchette du Sénat)"),
    'inputs': [{"label": "RLS dans le projet de loi de finances 2027", "value": "« stabilisation à 900 millions d'euros de la réduction de loyer de solidarité (RLS) » ; « contre 1,1 milliard en 2025 et 1,3 milliard auparavant »", "source": "Banque des Territoires, audition du ministre du Logement au Sénat (29/10/2026)", "url": BDT},
               {"label": "Effet sur l'APL", "value": "« " + CIT_RLS + " »", "source": "PLF 2026, projet annuel de performances de la mission « Cohésion des territoires », programme 109", "url": PAP26},
               {"label": "Montants passés", "value": "« De 800 millions d’euros en 2018, la RLS est montée à 1,3 milliard d’euros en 2021 et s’y maintient, à l’exception de 2025 où elle a été réduite à 1,1 milliard d’euros. » ; bailleurs réduisant leur loyer « de 90 % à 98 % du montant de la RLS »", "source": "Sénat, rapport général n° 139 (2025-2026) sur le PLF 2026, tome III", "url": SEN26L}],
    'note': ("Mesure publiée le 20/11/2026 (page « Logement » du site de campagne). Les bailleurs sociaux, hors des administrations publiques, retrouvent ce "
             "montant ; la contrepartie (objectifs de production négociés) n'a pas d'effet chiffré. Montant de 2027 non projeté en 2030 (fixé en euros "
             "courants chaque année).")}})
_nf = "suppression des taxes perçues à l'achat d'un logement (« frais de notaire ») pour les moins de 35 ans (entretien au Parisien, 15/11/2026, cité par franceinfo : premier achat ou non, plafond de prix, compensation aux départements et coût non publiés)"
MISS('philippe', _nf, "suppression des taxes perçues à l'achat d'un logement (« frais de notaire ») pour le premier achat de la résidence principale des moins de 35 ans "
     "(entretien au Parisien, 15/11/2026, cité par franceinfo ; champ précisé sur le site le 20/11/2026 ; plafond de prix, compensation aux départements et coût non "
     "publiés ; aucune série officielle ouverte des droits payés par les acheteurs de moins de 35 ans)")
MISS('philippe', "plafonds de donation relevés pendant trois ans, ", "plafonds de donation relevés pendant trois ans et donations aux enfants et petits-enfants défiscalisées pour un premier achat (site, 20/11/2026 : plafonds non publiés), ")
MISS_ADD('philippe', "IFI supprimé sur les logements loués en longue durée et prélèvement forfaitaire unique sur les revenus de ces locations (site, 20/11/2026 ; taux de 30 % selon "
         "l'AFP, non écrit sur la page ; aucune base officielle ouverte de la part de l'IFI assise sur les logements loués ni des revenus fonciers par taux marginal, "
         "même règle que la flat tax de Lisnard), TVA des logements neufs affectée aux maires (montant non publié), cumul intégral de l'AAH et des revenus du "
         "travail pendant un an au lieu de six mois, première réponse de la MDPH sous deux mois et décision sous trois mois, 15 jours de répit par an pour les "
         "proches aidants les plus mobilisés et 100 000 logements adaptés ou inclusifs d'ici 2035 (page « Handicap », 20/11/2026 : coûts non publiés)")
# (4) Mélenchon, plan « Comment nous allons garantir les droits des enfants » (19/11, site du candidat) : 10 000 personnels de la protection
#     judiciaire de la jeunesse recrutés en cinq ans (4 000 administratifs, 6 000 agents) : règle des recrutements publics (61,6 k€ par poste en
#     coût complet, plan étalé : 70 % en 2030) → 10 000 × 61,6 k€ × 70 % ≈ 0,43 Md€ ; 235 juges des enfants et 235 greffiers : ≈ 0,02 Md€ ; sous
#     1 Md€, listés non comptés avec leur montant (même traitement que les 3 000 magistrats et greffiers d'Attal) ; aide sociale à l'enfance
#     jusqu'à 25 ans, ratio moyen de 5 enfants par adulte en crèche : coûts non publiés, listés ; loi de programmation contre les violences
#     faites aux enfants redite sans montant : note de la fiche (2 Md€ du camp inchangés). Chiffrage complet toujours annoncé début 2027 (LCP, 21/11).
_pjj, _jug = round(10000 * 61.6e3 * 0.7 / 1e9, 2), round(470 * 61.6e3 * 0.7 / 1e9, 2); assert (_pjj, _jug) == (0.43, 0.02), (_pjj, _jug)
MISS_ADD('melenchon', "plan « enfance » (19/11/2026) : 10 000 personnels de la protection judiciaire de la jeunesse recrutés en cinq ans (règle des recrutements publics : "
         "10 000 × 61,6 k€ × 70 % ≈ 0,43 Md€, sous 1 Md€), 235 juges des enfants et 235 greffiers (≈ 0,02 Md€), accompagnement des jeunes majeurs de l'aide sociale "
         "à l'enfance jusqu'à 25 ans et ratio moyen de 5 enfants par adulte en crèche (coûts non publiés)")
k = M('melenchon', 'violences-enfants')['claude']
k['note'] = ((k.get('note') or '') + " Plan « enfance » du 19/11/2026 : loi de programmation pluriannuelle fondée sur les préconisations de la Ciivise, sans montant ; "
             "recrutements de la protection judiciaire de la jeunesse listés à part (non comptés, sous 1 Md€).").strip()
# (5) Le Pen : dépêche AFP du 20/11 (Sud Radio, France 24) : quatre trimestres de chômage validables au plus sur la carrière, 5,2 Md€ « selon le
#     RN » ; décote de 2,5 % par trimestre manquant (« doubler la décote », 2,7 Md€) ; solde « positif de 4,7 milliards d'euros » en 2032,
#     recettes comprises (Public Sénat, 17/11) : chiffres du camp pour 2032, sans chiffrage indépendant : liste non comptée et note ; décote :
#     2,5 % aussi selon l'AFP (S339 mis à jour, toujours sans document écrit du RN).
AFPR = 'https://www.sudradio.fr/societe/la-reforme-rn-des-retraites-un-net-durcissement-pour-les-carrieres-hachees'
AFPR_S = "AFP (Sud Radio), « La réforme RN des retraites, un net durcissement pour les carrières hachées » (20/11/2026)"
m = M('le-pen', 'retraites'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-25.8, -51.2, -11.8)
m['estimates'].append({"source": AFPR_S, "year": 2026, "value": "« Un autre pilier de la réforme - 5,2 mds d'euros, selon le RN - est en effet de limiter à quatre le nombre de trimestres de chômage validables pour la retraite. » ; « La pension baisserait de 2,5 % par trimestre manquant, pour économiser 2,7 mds d'euros. »", "low_md": None, "high_md": None, "url": AFPR})
k['note'] += (" AFP (20/11/2026) : quatre trimestres de chômage validables au plus sur la carrière, 5,2 Md€ d'économies « selon le RN » ; décote de 2,5 % par "
              "trimestre manquant ; Public Sénat : solde « positif de 4,7 milliards d'euros » en 2032 selon le RN, recettes de l'Unédic et des allocations "
              "comprises : chiffres du camp pour 2032, non comptés faute de chiffrage indépendant.")
MISS('le-pen', "surcote : 2 Md€ de coût)", "surcote : 2 Md€ de coût ; quatre trimestres de chômage validables au plus sur la carrière : 5,2 Md€ d'économies selon le RN, AFP, "
     "20/11/2026 ; solde « positif de 4,7 milliards d'euros » en 2032 selon le RN, recettes comprises)")
# (6) Lisnard (TF1, 18/11 ; compte rendu de Nouvelle Énergie, 19/11) : plan retraites « dans les prochaines semaines », part de capitalisation
#     obligatoire « plus importante », financée par des économies structurelles : note (S312). Retailleau (Capital, 19/11, podcast « Face à
#     l'IA ») : 15 Md€ d'économies par an grâce à l'IA (150 000 départs non remplacés, 150 000 agents redéployés, achats, fonctions support,
#     fraude) et exonération totale d'impôt sur le revenu pendant cinq ans pour les spécialistes de l'IA qui reviennent en France : précisions
#     de la fiche « ia » (déjà dans les mesures « talents » chiffrées par le camp et la note des économies), valeur inchangée ; U2P (20/11) : une
#     seule source, site faible : rien.
NEL = 'https://www.unenouvelleenergie.fr/je-crois-a-la-competition-pas-a-la-compromission/'
k = M('lisnard', 'retraites')['claude']
k['note'] += (" TF1 (18/11/2026, compte rendu du parti) : projet de réforme des retraites « dans les prochaines semaines », avec une part de capitalisation "
              "obligatoire « plus importante », financée par des économies structurelles : paramètres non publiés.")
M('lisnard', 'retraites')['estimates'].append({"source": "Nouvelle Énergie, compte rendu de l'entretien de D. Lisnard sur TF1 (18/11/2026, publié le 19/11)", "year": 2026, "value": "« Celui-ci reposera notamment sur une part de capitalisation obligatoire plus importante, financée par des économies structurelles plutôt que par des transferts budgétaires entre politiques publiques. »", "low_md": None, "high_md": None, "url": NEL})
k = M('retailleau', 'ia')['claude']
k['note'] += (" Podcast « Face à l'IA » (Capital, 19/11/2026) : 15 Md€ d'économies par an, par le non-remplacement de 150 000 départs, le redéploiement de "
              "150 000 agents, les achats, les fonctions support et la fraude (montant écrit par le média, non compté, mêmes raisons) ; exonération totale "
              "d'impôt sur le revenu pendant cinq ans pour les spécialistes de l'IA qui reviennent en France, « une forme de continuité » de leur régime de "
              "retraite : comprise dans les mesures « talents » chiffrées par le camp.")
# (7) Situation de départ : loi « pour retrouver la confiance et l'équilibre dans les rapports locatifs » adoptée définitivement le 19/11 (148 voix
#     contre 95) : l'encadrement des loyers, qui prenait fin le 24/11, est prolongé de deux ans. Même mention pour les trois propositions du même
#     type au simulateur (profil locataire) : Retailleau (fin de l'encadrement), Mélenchon (gel puis encadrement partout), Glucksmann
#     (encadrement en zones tendues, note ajoutée, comme ses deux voisines) ; constats du quiz (loyers, mises en chantier) inchangés. Loi logement :
#     articles 7 à 9 adoptés le 20/11, vote solennel le 24/11 (S205) ; budget de l'État au Sénat, première partie en discussion (S138) ; SMIC :
#     aucun décret aux Journaux officiels des 19, 20 et 21/11 (S299, valeur commune inchangée).
_enc = " ; dispositif prolongé de deux ans par la loi adoptée définitivement le 19/11/2026"
lr = C['retailleau']['sim']['logement']; assert lr[0]['t'] == "Fin de l'encadrement des loyers là où il s'applique (Paris, Lyon, Lille…) : effet sur votre loyer non chiffré."
lr[0]['t'] = "Fin de l'encadrement des loyers là où il s'applique (Paris, Lyon, Lille…" + _enc + ") : effet sur votre loyer non chiffré."
lm = C['melenchon']['sim']['logement']; assert lm[1]['t'] == "Loyers gelés, puis encadrés partout (à la baisse dans les grandes villes) : effet sur votre loyer non chiffré."
lm[1]['t'] = "Loyers gelés, puis encadrés partout (à la baisse dans les grandes villes ; encadrement actuel" + _enc + ") : effet sur votre loyer non chiffré."
assert not C['glucksmann']['sim'].get('logement')
C['glucksmann']['sim']['logement'] = [{"when": ["loc"], "t": "Encadrement des loyers en zones tendues (encadrement actuel" + _enc + ") : effet sur votre loyer non chiffré."}]
D['asof'] = '21 novembre 2026'

# --- review 57 : revue du 23/11 (23/11/2026) ; registre S008, S281, S301 (résolus), S009, S059, S063, S106, S138, S205, S275, S299, S312, S341, S355, S358 (mis à jour), S359 et suivants
# Décisions du 23/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 21 au 23/11, sources ouvertes le 23/11).
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 23/11 ; Toluna Harris Interactive pour M6, RTL et L'Express (18-19/11,
#     notice 10393) entre, trois hypothèses, chaque score relu sur le récapitulatif de la notice (p. 36), avec l'hypothèse comprenant T. Riner
#     (même traitement que les autres instituts) ; sa vague du 3-5/11 (notice 10362) devient la vague antérieure de cet institut ; notice 10394
#     (indices de popularité) dans « exclus ». Six instituts ; ordre des candidats inchangé.
# (2) Zemmour, discours de Toulon (21/11 ; Capital, 21 et 22/11, citations directes ; franceinfo avec l'AFP ; RCF) et entretien au JDD du 15/11
#     (Capital, citations directes ; le JDD refuse l'accès automatique) :
#     - impôts de production : « verra disparaître les impôts de production » (Capital, citation du candidat) : reprise par le candidat en 2026
#       (règle de reconfirmation : le candidat lui-même, cité par un média reconnu). La fiche quitte « à confirmer » et entre dans le total
#       (S008 fermé). Chiffrage inchangé et conforme à la règle commune : liste non énumérée par le candidat, celle du livre de S. Knafo gardée
#       (CFE, CVAE, C3S ; CVAE déjà supprimée par la loi : 0), même calcul que Le Pen, net de l'impôt sur les sociétés récupéré au taux commun
#       (20 %, borne 17,5 %), le taux normal d'IS restant celui du droit en vigueur dans son programme. Simulateur : suppression de la CFE pour
#       les indépendants, même réglage que Le Pen et Philippe ; quiz : même texte et mêmes explications que la suppression de Le Pen.
#     - quotient familial : toujours non repris (S009), hors total.
#     - CSG « pour tous les actifs de France » et fin des droits de succession redites : sources ajoutées, valeurs inchangées.
#     - plan de 280 Md€ (« 140 milliards pour financer les baisses d'impôts, 140 milliards pour combler le déficit public », Toulon ; « par an
#       dès 2032 », JDD) : chiffre du camp du total ; aucune ventilation publiée au-delà du plan de 140 Md€ de budget2027.fr : économies non
#       comptées sans chiffrage indépendant (liste non comptée, S275).
#     - prisons : 100 000 places (RCF, 21/11 ; site relu le 23/11) ; 200 000 non redit : S301 fermé, fiche inchangée.
#     - carburants : « On veut réduire les taxes sur le carburant de 40 centimes par litre » (JDD, 15/11, cité par Capital) : unité confirmée,
#       lecture du 11/11 inchangée (taxes TVA comprise, −14,5) ; S281 fermé.
#     - chiffres du camp (JDD, 15/11) : aides réservées 20 Md€, RSA limité à trois ans 5 Md€, renouvelables « près de 8 milliards » : chiffre
#       du camp des fiches ; valeurs comptées inchangées (chiffrages indépendants ou règle commune).
#     - retraites : sortie du système par répartition par un « plan de transition » (JDD) : note, paramètres non publiés.
#     - Vie quotidienne (life.py).
# (3) Le Pen (Franc-Jeu, France 2 et France Inter, 22/11) : « Oui, il y aura une perte » pour les pères de trois enfants et cotisations
#     supplémentaires sous le mi-temps : rapportés seulement par Senioractu (hors liste des médias reconnus) et un site non reconnu ; aucun
#     média reconnu trouvé (franceinfo, article du 22/11 sur l'émission, sans mention) : registre, fiche et simulateur inchangés. J.-P. Delsol
#     (IREF, Contrepoints, 22/11) : 23 à 33 Md€ par an en 2028 pour un départ à 60 ans de trois générations : estimation ajoutée avec son champ
#     et son année, hors médiane et hors bornes (année 2028 et champ différents de la fiche : la réforme publiée module l'âge de 60 à 62 ans
#     selon le premier emploi et monte en charge jusqu'en 2032).
# (4) Philippe, pages « Outre-mer », « Intelligence artificielle » et « Protection de l'enfance » du programme (mises à jour le 18/11, lues le
#     23/11) : aucune n'a de coût publié ; SMIC et retraites de Mayotte alignés sur l'Hexagone « de façon maîtrisée et financée », sans date :
#     la loi du 11 août 2025 de programmation pour la refondation de Mayotte prévoit déjà l'alignement du SMIC « d'ici à 2031 » (ministère des
#     Solidarités) ; l'écart avec le droit en vigueur dépend d'une échéance non publiée : non compté (règle des objectifs, paramètre non publié).
#     Hôpital de Combani, piste de Grande-Terre, financement de l'eau de Mayotte jusqu'en 2032, navires doublés aux Antilles, Inspection
#     nationale de l'enfance, plan « Horizon 2050 » (un euro public pour un euro privé), « Livret capital France » : coûts non publiés, listés.
#     Vie quotidienne (life.py).
# (5) Retailleau (TF1 Info, « Route nationale », 22/11) : aide à l'embauche d'un apprenti « par exemple » à 6 000 € (CAP, bac pro). Aide en
#     vigueur (décret n° 2026-168 du 6 mars 2026, service-public.gouv.fr) : 5 000 € au plus pour un diplôme jusqu'au bac dans les entreprises de
#     moins de 250 salariés, 2 000 € au-delà. Champ (taille d'entreprise, niveaux de diplôme : « par exemple ») non publié, et aucune série
#     officielle ouverte des contrats par niveau et par taille d'entreprise (Dares, accès automatique refusé) : non compté, listé (même
#     traitement que les chèques apprentissage de Le Pen, dispositif non défini). Plafond de 70 % du SMIC « par individu » et heures sans
#     cotisations au-delà de 35 h redits : sources (S355 mis à jour).
# (6) Glucksmann (Le Grand enjeu, 22/11, Entrevue) : projet de réforme des retraites en janvier, répartition gardée, carrières longues, pénibilité,
#     « dispositifs encourageant la poursuite de l'activité », partenaires sociaux associés : note (fiche inchangée). Obligation locative en zone
#     tendue (21News, Contrepoints : hors liste des médias reconnus) : registre. Lisnard (Economie Matin, site faible) : S312. Attal (pacte
#     jeunesse revu, contenu non publié) : registre.
# (7) Situation de départ : loi logement (vote solennel le 24/11, article 6 tel qu'adopté le 17/11), budget de la Sécurité sociale (CMP convoquée,
#     date non publiée), SMIC (aucun décret aux JO des 22 et 23/11) : rien de définitif, registre (S205, S138, S299).
CAP15 = 'https://www.capital.fr/economie-politique/carburant-a-40-centimes-de-moins-le-litre-eric-zemmour-promet-aussi-10-de-revenus-en-plus-pour-tous-1531862'
CAP15_S = "Capital, entretien d'É. Zemmour au JDD (15/11/2026)"
CAP21 = 'https://www.capital.fr/economie-politique/vos-enfants-heriteront-ils-sans-payer-un-euro-eric-zemmour-promet-de-supprimer-tous-les-droits-de-succession-1532060'
CAP21_S = "Capital, discours d'É. Zemmour à Toulon (21/11/2026)"
CAP22 = 'https://www.capital.fr/economie-politique/votre-salaire-augmente-de-10-sans-rien-couter-a-votre-patron-ce-qu-eric-zemmour-veut-supprimer-pour-y-arriver-1532061'
CAP22_S = "Capital, discours d'É. Zemmour à Toulon (21/11/2026, article du 22/11)"
FITLN = 'https://www.franceinfo.fr/elections/je-serai-le-candidat-de-la-liberte-de-pensee-de-parler-de-dire-ce-que-vous-voyez-clame-eric-zemmour-lors-de-son-premier-meeting-de-campagne-presidentielle_8294024.html'
FITLN_S = "franceinfo avec l'AFP, premier meeting d'É. Zemmour à Toulon (21/11/2026)"
RCFT = 'https://www.rcf.fr/articles/actualite/presidentielle-2027-eric-zemmour-commence-la-course-au-zenith-de-toulon'
RCFT_S = "RCF Méditerranée, meeting d'É. Zemmour à Toulon (21/11/2026)"
def ZE(src, url, val, lo=None, hi=None): return {"source": src, "year": 2026, "value": val, "low_md": lo, "high_md": hi, "url": url}
CIT_ZPROD = "Qui, elle, verra disparaître les impôts de production qui l’assomment avant même qu’elle ait gagné son premier euro"
CIT_Z280 = "mettre en œuvre un grand plan d’économies de 280 milliards d’euros : 140 milliards pour financer les baisses d’impôts, 140 milliards pour combler le déficit public"
# (2a) impôts de production
m = M('zemmour', 'production'); k = m['claude']; assert m.get('a_confirmer') and (k['central'], k['low'], k['high']) == (-11.0, -11.7, -10.7)
m.pop('a_confirmer')
assert m["proposal"] == "Supprimer CFE, CVAE et C3S ; proposé en 2026 par Sarah Knafo (livre), pas repris par le candidat ; en 2022, baisse de 30 Md€.", m["proposal"]
m['proposal'] = ("Supprimer les impôts de production (« verra disparaître les impôts de production », discours de Toulon, 21/11/2026) : CFE, CVAE et C3S, "
                 "liste du livre de Sarah Knafo (2026), le candidat n'énumérant pas les impôts visés ; en 2022, baisse de 30 Md€.")
m['claimed'] = "Non chiffré en 2026 ; 30 Md€ en 2022, autofinancés selon le camp"
m['estimates'].append(ZE(CAP22_S, CAP22, "« " + CIT_ZPROD + " »"))
k['inputs'].append({"label": "Reprise par le candidat (discours de Toulon, 21/11/2026)", "value": "« " + CIT_ZPROD + " »", "source": CAP22_S, "url": CAP22})
assert k['note'].startswith("Hors total. ")
k['note'] = ("Reprise par le candidat le 21/11/2026 (discours de Toulon, cité par Capital) : comptée. Impôts visés non énumérés : liste du livre de "
             "S. Knafo gardée (CFE, CVAE, C3S), même calcul que Le Pen. " + k['note'][len("Hors total. "):])
sz = C['zemmour']['sim']; assert not sz.get('cfe_suppr')
sz['cfe_suppr'] = True; sz['cfe_note'] = "Suppression de la CFE (impôts de production, discours du 21/11/2026)"
assert sz['independants'].startswith("Concernés par la suppression de la CSG")
sz['independants'] = "Concernés par la suppression de la CSG sur les revenus d'activité (calculée ci-dessus) et par celle des impôts de production, dont la CFE (calculée ci-dessus)."
# (2b) CSG et successions redites
M('zemmour', 'csg')['estimates'].append(ZE(CAP22_S, CAP22, "« supprimer la CSG pour tous les actifs de France » ; « chaque salarié, chaque fonctionnaire, chaque agriculteur, chaque indépendant verra son revenu mensuel augmenter de 10% »"))
M('zemmour', 'succession')['estimates'] += [ZE(CAP21_S, CAP21, "« c’est pourquoi nous supprimerons les droits de succession »"),
                                            ZE(FITLN_S, FITLN, "il a annoncé son souhait de supprimer « les droits de succession » et « la CSG pour tous les actifs de France »")]
M('zemmour', 'csg')['estimates'].append(ZE(FITLN_S, FITLN, "il a annoncé son souhait de supprimer « les droits de succession » et « la CSG pour tous les actifs de France »"))
# (2c) plan de 280 Md€ : chiffre du camp du total, économies non comptées
t = C['zemmour']['total']; assert t['claimed'].startswith("140 Md€ d'économies par an")
t['claimed'] = ("280 Md€ d'économies par an dès 2032 : « 140 milliards pour financer les baisses d’impôts, 140 milliards pour combler le déficit public » "
                "(discours de Toulon, 21/11/2026, et entretien au JDD, 15/11/2026, cités par Capital) ; seul le plan de 140 Md€ publié sur budget2027.fr "
                "(S. Knafo, repris par le candidat le 17/09/2026) est détaillé ligne à ligne")
MISS('zemmour', "reste du plan de 140 Md€ (budget2027.fr, économies sans chiffrage indépendant :",
     "plan de 280 Md€ d'économies par an dès 2032 annoncé à Toulon (21/11/2026 : aucune ventilation publiée au-delà du plan de 140 Md€, économies sans "
     "chiffrage indépendant), reste du plan de 140 Md€ (budget2027.fr, économies sans chiffrage indépendant :")
m = M('zemmour', 'fonctionnaires')
m['estimates'].append(ZE(CAP22_S, CAP22, "« " + CIT_Z280 + " »"))
m['claude']['note'] += (" Discours de Toulon (21/11/2026) : plan de 280 Md€ d'économies (140 Md€ pour les baisses d'impôts, 140 Md€ pour le déficit), "
                        "800 000 postes et « une centaine d'agences publiques » (RCF) ; aucune ventilation nouvelle : chiffrage inchangé.")
# (2d) prisons : 100 000 places (S301)
m = M('zemmour', 'prisons'); assert (m['claude']['central'], m['claude']['low'], m['claude']['high']) == (-3.2, -9.0, -1.6)
m['estimates'].append(ZE(RCFT_S, RCFT, "« Éric Zemmour annonce la construction de 100 000 places de prison supplémentaires et le rétablissement des peines planchers. »"))
m['claude']['note'] = ((m['claude'].get('note') or '') + " Redit à Toulon le 21/11/2026 (100 000 places, RCF ; site relu le 23/11 : « 100 000 places de prison en "
                       "24 mois ») ; le chiffre de 200 000 donné par des directs du 12/11 n'est pas redit : 100 000 gardés.").strip()
# (2e) carburants : 40 c€ par litre (S281)
m = M('zemmour', 'accise'); assert (m['claude']['central'], m['claude']['low'], m['claude']['high']) == (-14.5, -15.4, -12.7)
assert m['proposal'].startswith("Baisser de 40 centimes les taxes sur les carburants (site du candidat ; lu par litre, TVA comprise)")
m['proposal'] = m['proposal'].replace("Baisser de 40 centimes les taxes sur les carburants (site du candidat ; lu par litre, TVA comprise)",
                                      "Baisser de 40 centimes par litre les taxes sur les carburants (site du candidat ; « 40 centimes par litre », JDD, 15/11/2026 ; lu TVA comprise)")
m['estimates'].append(ZE(CAP15_S, CAP15, "« On veut réduire les taxes sur le carburant de 40 centimes par litre »"))
_na = "l'unité n'est pas écrite, lue par litre et TVA comprise (« taxes »)"; assert m['claude']['note'].count(_na) == 1
m['claude']['note'] = m['claude']['note'].replace(_na, "l'unité, d'abord non écrite, est confirmée par le candidat (« 40 centimes par litre », JDD, 15/11/2026, cité par Capital) ; lue TVA comprise (« taxes », liste non publiée)")
# (2f) chiffres du camp du JDD
CIT_JDD = "soutien public aux énergies intermittentes (près de 8 milliards), en finir avec l’assistanat en limitant le RSA à trois ans (5 milliards) et en réservant les aides sociales sans cotisation aux \"Français\" (20 milliards)"
m = M('zemmour', 'aides'); assert m['claimed_md'] == 17.5
m['claimed'] = "20 Md€ (entretien au JDD, 15/11/2026, cité par Capital ; 15 à 20 Md€/an auparavant)"; m['claimed_md'] = 20
m['estimates'].append(ZE(CAP15_S, CAP15, "« " + CIT_JDD + " »", 20, 20))
m = M('zemmour', 'rsa3'); assert m['claimed_md'] == 4.8
m['claimed'] = "5 Md€ (entretien au JDD, 15/11/2026, cité par Capital ; 4,8 Md€/an sur budget2027.fr)"; m['claimed_md'] = 5.0
m['estimates'].append(ZE(CAP15_S, CAP15, "« " + CIT_JDD + " »", 5, 5))
m['claude']['note'] = m['claude']['note'].replace("Fourchette indicative 0 à +4,8.", "Fourchette indicative 0 à +4,8 (5 Md€ selon le candidat, JDD, 15/11/2026).")
m = M('zemmour', 'enr'); assert m['claimed'] == "8 Md€ (plan de 140 Md€)"
m['claimed'] = "« près de 8 milliards » (entretien au JDD, 15/11/2026, cité par Capital ; plan de 140 Md€)"
m['estimates'].append(ZE(CAP15_S, CAP15, "« " + CIT_JDD + " »"))
# (2g) retraites : « plan de transition »
m = M('zemmour', 'retraites')
m['estimates'].append(ZE(CAP15_S, CAP15, "« Ce système est condamné par la démographie. Et en réalité, ce système est une catastrophe. Une arnaque, un vol. Je propose un plan de transition pour en sortir. »"))
m['claude']['note'] += (" Entretien au JDD (15/11/2026, cité par Capital) : sortie du système par répartition par un « plan de transition », sans âge, "
                        "paramètre ni coût publiés : rien de plus compté.")
# (3) Le Pen : chiffrage de J.-P. Delsol (champ et année différents)
m = M('le-pen', 'retraites'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-25.8, -51.2, -11.8)
DELSOL = 'https://contrepoints.org/retraite-a-60-ans-de-marine-le-pen-il-manque-plus-de-100-milliards-deuros/'
m['estimates'].append({"source": "J.-P. Delsol (IREF), Contrepoints (22/11/2026)", "year": 2026,
  "value": ("« Une dépense annuelle de 23 à 33 Md€ supplémentaires » : départ à 60 ans de trois générations (35 % ou 50 % de départs anticipés), "
            "en 2028, pensions et cotisations non perçues comprises ; champ (départ à 60 ans, sans la modulation de 60 à 62 ans selon le premier emploi) "
            "et année (2028) différents de la fiche : hors médiane et hors bornes"), "low_md": None, "high_md": None, "url": DELSOL})
k['note'] += (" J.-P. Delsol (IREF, Contrepoints, 22/11/2026) : 23 à 33 Md€ par an en 2028 pour un départ à 60 ans de trois générations, cotisations "
              "non perçues comprises : champ et année différents de la fiche, non retenu dans la médiane.")
# (4) Philippe : pages Outre-mer, IA, Protection de l'enfance (18/11)
MAYO = 'https://solidarites.gouv.fr/mise-en-oeuvre-de-la-convergence-sociale-mayotte'
MISS_ADD('philippe', "SMIC et retraites de Mayotte alignés sur l'Hexagone « de façon maîtrisée et financée » (page « Outre-mer », 18/11/2026 : sans échéance ; "
         "la loi du 11 août 2025 de programmation pour la refondation de Mayotte prévoit déjà l'alignement du SMIC d'ici à 2031, ministère des Solidarités : "
         "écart avec le droit en vigueur non publié), deuxième hôpital à Combani, nouvelle piste d'aéroport sur Grande-Terre, financement de l'eau de "
         "Mayotte garanti jusqu'en 2032, navires de la Marine doublés aux Antilles, loi de programmation économique des outre-mer, Inspection nationale "
         "de l'enfance (contrôles au moins tous les trois ans), plan « Horizon 2050 » (un euro public pour un euro privé), « Livret capital France » et "
         "zones d'accélération de l'IA (pages « Outre-mer », « Intelligence artificielle » et « Protection de l'enfance », 18/11/2026 : coûts non publiés)")
# (5) Retailleau : aide à l'embauche d'un apprenti, plafond des aides, heures supplémentaires
TF1R = 'https://www.tf1info.fr/politique/elections/presidentielle/un-policier-ce-n-est-pas-un-animateur-socio-culturel-bruno-retailleau-prend-la-route-avec-anne-claire-coudray-2477375.html'
TF1R_S = "TF1 Info, « Route nationale », B. Retailleau (22/11/2026)"
MISS_ADD('retailleau', "aide à l'embauche d'un apprenti portée « par exemple » à 6 000 € pour les CAP et bacs professionnels (TF1, 22/11/2026 ; aide en vigueur : "
         "5 000 € au plus jusqu'au bac dans les entreprises de moins de 250 salariés, 2 000 € au-delà, décret n° 2026-168 ; champ des entreprises et des "
         "diplômes non publié, aucune série officielle ouverte des contrats par niveau et par taille d'entreprise)")
m = M('retailleau', 'travail')
m['estimates'].append({"source": TF1R_S, "year": 2026, "value": "« ce que je propose, c'est de plafonner à 70% du SMIC la totalité des prestations sociales qu'un individu peut recevoir »", "low_md": None, "high_md": None, "url": TF1R})
m['claude']['note'] += " TF1 (22/11/2026) : plafond de 70 % du SMIC pour « la totalité des prestations sociales qu'un individu peut recevoir » (par personne) ; modalités toujours non publiées."
M('retailleau', 'seuil_zero_cotisation')['estimates'].append({"source": TF1R_S, "year": 2026, "value": "« À partir des premières heures supplémentaires, on annule les charges sociales. Jusqu'aux 35 heures, chacun paie son dû. Mais après, c'est tout bénéfice. »", "low_md": None, "high_md": None, "url": TF1R})
# (6) Glucksmann : retraites
ENTG = 'https://entrevue.fr/politique/presidentielle-2027-raphael-glucksmann-promet-jusqua-100-euros/'
m = M('glucksmann', 'retraites')
m['estimates'].append({"source": "Entrevue, Le Grand enjeu (ICI-franceinfo), R. Glucksmann (22/11/2026)", "year": 2026, "value": "« Il prévoit de présenter en janvier son projet de réforme du système. » ; « des dispositifs encourageant la poursuite de l’activité professionnelle » ; « associer les partenaires sociaux à l’élaboration de cette réforme »", "low_md": None, "high_md": None, "url": ENTG})
m['claude']['note'] += (" Le Grand enjeu (22/11/2026, Entrevue) : projet de réforme présenté en janvier, répartition gardée, carrières longues et pénibilité "
                        "mieux prises en compte, « dispositifs encourageant la poursuite de l'activité », partenaires sociaux associés : paramètres non publiés.")
D['asof'] = '23 novembre 2026'

# --- review 58 : contrôle des manques du 15 au 23/11 (23/11/2026) ; registre S005, S350 (résolus), S057, S059, S063, S106, S161, S268, S271, S300, S312, S325, S359 (mis à jour), S367 et suivants
# Décisions du 23/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille de contrôle des manques du 15 au 23/11,
# sources ouvertes le 23/11).
# (1) Le Pen, majoration des pères de trois enfants (S359) : Capital (E. Decelle, 22/11, republié par Yahoo Finance) cite la candidate à
#     Franc-Jeu : « Oui, il y aura une perte » ; « Un couple y perdra » ; « Mais pas en euros courants. Cette baisse de 10% pour le père se fera
#     de manière progressive par une non-indexation » ; « en euros constants. Hélas, on ne peut pas faire autrement ». Média reconnu qui cite :
#     règle d'attribution remplie. Texte corrigé (fiche, liste non comptée, simulateur) : majoration des pères supprimée peu à peu par une
#     non-revalorisation, montant inchangé en euros courants, en baisse en euros constants ; « toutes les pensions indexées » précisé (hors
#     majoration des pères). Rien de chiffré (pas de chiffrage pour 2030). Cotisations supplémentaires sous le mi-temps : toujours sans média
#     reconnu (Senioractu ; Echos Plus, 23/11) : registre. Subventions aux associations « politisées » (tribune au Figaro du 18/11, citée par
#     franceinfo) : source ajoutée à la ligne non comptée existante (2,0 + 2,0 du contre-budget, S329), rien d'autre.
# (2) Philippe, 30 000 places de prison pour les peines courtes, avec une loi d'accélération des prisons (page « Justice » du site, mise à jour le
#     18/11 ; Public Sénat, 18/11) : fiche « prisons » par la même règle et la même formule que les places de Le Pen (30 000), Retailleau,
#     Lisnard et Zemmour : valeur centrale au seul coût de fonctionnement (30 000 × 32 k€ ≈ −1,0, la même valeur que les 30 000 places de
#     Le Pen), construction en borne basse (−2,7), moitié des places ouvertes en 2030 en borne haute (−0,5) ; verdict « sous conditions »
#     (capacités à bâtir). Le calendrier non publié ne change pas la formule : les fiches de Lisnard et de Zemmour, sans calendrier non plus,
#     comptent les places en entier en valeur centrale (le plan à 70 % n'est appliqué à aucune fiche prisons) ; même formule pour les cinq.
#     Quiz : même texte et mêmes explications que les autres places de prison.
# (3) Lisnard, Grand Oral BFMTV-Le Figaro du 22/11 (compte rendu du parti du 23/11, source qui parle pour le candidat) :
#     - fonction : « environ 720 000 postes » retirés, « environ 300 000 agents » réaffectés, réduction nette de « 400 000 à 450 000 postes ».
#       Fourchette publiée d'un objectif : milieu retenu (425 000), comme le milieu de la fourchette des objectifs en niveau ; même formule
#       (61,6 k€, moitié rendue, 70 % du plan en 2030) ; bornes de la règle des plans de postes (basse : un départ à la retraite sur trois non
#       remplacé sur 3,5 ans, plafonnée à la valeur centrale ; haute : plan entier en 2030 au haut de la fourchette, 450 000) ; agences 0,26
#       inchangées. Aucune autre fiche de postes (Philippe, Attal, Retailleau, Zemmour) n'a de fourchette publiée.
#     - retraites : 65 ans, 43,5 ans de cotisation, 3 points de cotisation sur 27 à 28 vers la capitalisation (24 en répartition) : l'écrit du
#       parti remplace la paraphrase de Capital (« environ 40 % ») ; S312 réglé pour ces points (les 30 Md€ et le point de PIB d'Economie Matin
#       restent non attribués). Capitalisation : champ et calendrier non publiés : non comptée, paramètre clé non publié, même traitement que
#       Retailleau (la capitalisation de Le Pen est comptée : montant et date publiés) ; aucune base officielle ouverte du rendement d'un point
#       de cotisation vieillesse relevée : pas de fourchette indicative (ni chez Lisnard ni chez Retailleau). 43,5 ans : au-delà du droit en
#       vigueur (43 ans), aucun effet en 2030 (règle commune du recul au-delà de 64 ans) ; durée affichée au simulateur comme celles de Le Pen,
#       Mélenchon et Philippe.
#     - gel des pensions : revalorisation sous l'inflation au-delà d'un certain niveau « si les mesures principales ne suffisaient pas », sans
#       baisse nominale : conditionnel, seuil non publié : note, fiche inchangée.
#     - règle d'or : « pas besoin de règle d'or pour bien gérer les comptes publics » (AFP, 23/11), en réponse au projet du président de la
#       République : pas un abandon de sa règle ; page de programme relue le 23/11 (règle toujours publiée) : fiche inchangée, registre.
#     - Vie quotidienne (life.py).
# (4) Glucksmann : Capital (19/11, entretien franceinfo) : la taxe Zucman « ne figure pas » dans son programme ; contribution de 5 % sur les
#     patrimoines de plus de 100 M€ citée par le candidat (« contribution exceptionnelle », « plus de 100 millions d'euros », « pour
#     l'investissement climatique à hauteur de 5% ») : S005 fermé (impôt plancher non repris, fiche « zucman » toujours hors total) ; source du
#     candidat ajoutée à la ligne non comptée de la contribution (recette ponctuelle, inchangée).
CAPLP = 'https://fr.finance.yahoo.com/actualites/p%C3%A8re-trois-enfants-serez-perdant-145251961.html'
CAPLP_S = "Capital (repris par Yahoo Finance), M. Le Pen à Franc-Jeu (22/11/2026)"
CIT_LPP = "Oui, il y aura une perte » ; « Un couple y perdra » ; « Mais pas en euros courants. Cette baisse de 10% pour le père se fera de manière progressive par une non-indexation » ; « en euros constants. Hélas, on ne peut pas faire autrement"
# (1) Le Pen : majoration des pères
m = M('le-pen', 'retraites'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-25.8, -51.2, -11.8)
_a = "indexation de toutes les retraites pendant cinq ans"; assert m['proposal'].count(_a) == 1
m['proposal'] = m['proposal'].replace(_a, _a + " (hors majoration des pères)")
m['estimates'].append({"source": CAPLP_S, "year": 2026, "value": "« " + CIT_LPP + " » (majoration de 10 % des pères de trois enfants)", "low_md": None, "high_md": None, "url": CAPLP})
k['inputs'].append({"label": "Majoration des pères de trois enfants (22/11/2026)", "value": "« " + CIT_LPP + " » (la candidate)", "source": CAPLP_S, "url": CAPLP})
_a = "majoration pour trois enfants portée à 12 % pour les mères et supprimée peu à peu pour les pères"
_n = ("majoration pour trois enfants portée à 12 % pour les mères et supprimée peu à peu pour les pères par une non-revalorisation (montant inchangé "
      "en euros courants, en baisse en euros constants : « Oui, il y aura une perte », la candidate, 22/11/2026)")
assert k['note'].count(_a) == 1; k['note'] = k['note'].replace(_a, _n)
_a = "Indexation de toutes les retraites pendant cinq ans (droit en vigueur)."; assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, "Indexation de toutes les retraites pendant cinq ans (droit en vigueur), hors majoration des pères.")
MISS('le-pen', "enfants portée à 12 % pour les mères et supprimée peu à peu pour les pères, critères",
     "enfants portée à 12 % pour les mères et supprimée peu à peu pour les pères par une non-revalorisation, montant inchangé en euros courants et en "
     "baisse en euros constants, critères")
sl = C['le-pen']['sim']
_a = "Toutes les pensions indexées sur l'inflation pendant cinq ans (17/11/2026) ; petites retraites revalorisées ; majoration pour trois enfants portée de 10 à 12 % pour les mères dès 2028, celle des pères supprimée peu à peu sans baisse du montant versé : non calculé ici."
assert sl['retraites_actuels'].count(_a) == 1
sl['retraites_actuels'] = sl['retraites_actuels'].replace(_a, "Toutes les pensions indexées sur l'inflation pendant cinq ans (17/11/2026), hors majoration des pères ; petites retraites revalorisées ; majoration pour trois enfants portée de 10 à 12 % pour les mères dès 2028, celle des pères supprimée peu à peu par une non-revalorisation : montant inchangé en euros courants, en baisse en euros constants (« Oui, il y aura une perte », la candidate, 22/11/2026) : non calculé ici.")
assert 'sans baisse du montant' not in json.dumps(C['le-pen'], ensure_ascii=False)
# (1b) Le Pen : associations « politisées » (tribune du 18/11)
MISS('le-pen', "subventions aux associations « ne relevant pas de l'intérêt général » de l'État 2,0 et des collectivités 2,0",
     "subventions aux associations « ne relevant pas de l'intérêt général » de l'État 2,0 et des collectivités 2,0 (critère redit par la candidate : "
     "« l'arrêt des subventions publiques aux associations politisées », tribune au Figaro du 18/11/2026 citée par franceinfo ; montant non redit)")
# (2) Philippe : 30 000 places de prison
PHJU = 'https://www.edouardphilippe.fr/programme/justice'; PHJU_S = "Site de campagne d'Édouard Philippe, programme « Justice » (mis à jour le 18/11/2026)"
PSPH = 'https://www.publicsenat.fr/actualites/politique/capitalisation-suppression-de-250-000-postes-de-fonctionnaires-autonomie-des-ecoles-fin-des-35-heures-aides-pour-les-familles-edouard-philippe-presente-son-projet-massif-et'
PSPH_S = "Public Sénat, programme d'É. Philippe (18/11/2026)"
CIT_PHP = "Construire 30 000 places de prison pour les peines courtes, avec une loi d’accélération des prisons."
_lp = M('le-pen', 'prisons')['claude']
ADD('philippe', {'id': 'prisons', 'theme': 'securite', 'title': '30 000 places de prison',
  'proposal': "Construire 30 000 places de prison pour les peines courtes, avec une loi d'accélération des prisons.",
  'claimed': 'Non chiffré', 'claimed_md': None,
  'estimates': [{"source": PHJU_S, "year": 2026, "value": "« " + CIT_PHP + " »", "low_md": None, "high_md": None, "url": PHJU},
                {"source": PSPH_S, "year": 2026, "value": "« 30.000 places de prison supplémentaires »", "low_md": None, "high_md": None, "url": PSPH}],
  'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': PRIS_OB + ' Calendrier non publié.',
  'claude': {'id': 'prisons', 'central': -1.0, 'low': -2.7, 'high': -0.5, 'method': 'ascendant',
    'formula': ("Même règle que Le Pen (30 000 places), Retailleau (40 000 places), Lisnard (20 000 places) et Zemmour (100 000 places), construction "
                "exclue : 30 000 places × 32 k€ de coût annuel d'un détenu ≈ −0,96 ≈ −1,0 ; borne basse avec la construction : 370 k€ la place (Sénat, "
                "cité par Montaigne) × 30 000 sur 5 ans ≈ 2,2 + moitié des places ouvertes ≈ 0,5 → −2,7 ; borne haute : moitié des places ouvertes en "
                "2030 (−0,5)"),
    'inputs': [i for i in _lp['inputs'] if i['label'] in ("Coût d'un détenu", "Coût de construction d'une place")]
              + [{"label": "Proposition (18/11/2026)", "value": "« " + CIT_PHP + " »", "source": PHJU_S, "url": PHJU}] + PRIS_IN,
    'note': ("Calendrier non publié. " + PRIS_NOTE.replace("quatre candidats", "cinq candidats") + " Loi d'accélération des prisons : contenu non "
             "publié (voie juridique : loi ordinaire).")}})
for cid in ('le-pen', 'lisnard', 'zemmour'):
    k = M(cid, 'prisons')['claude']; assert k['note'].count("quatre candidats qui proposent des places") == 1, cid
    k['note'] = k['note'].replace("quatre candidats qui proposent des places", "cinq candidats qui proposent des places")
for cid, a, b in (('le-pen', "Même règle que les places de Retailleau, Lisnard et Zemmour", "Même règle que les places de Retailleau, Lisnard, Zemmour et Philippe"),
                  ('lisnard', "Retailleau (10 000 places) et Zemmour (100 000 places)", "Retailleau (40 000 places), Zemmour (100 000 places) et Philippe (30 000 places)"),
                  ('zemmour', "Retailleau (10 000 places) et Lisnard (20 000 places)", "Retailleau (40 000 places), Lisnard (20 000 places) et Philippe (30 000 places)"),
                  ('retailleau', "Lisnard (20 000 places) et Zemmour (100 000 places)", "Lisnard (20 000 places), Zemmour (100 000 places) et Philippe (30 000 places)")):
    k = M(cid, 'securite' if cid == 'retailleau' else 'prisons')['claude']; assert k['formula'].count(a) == 1, (cid, a); k['formula'] = k['formula'].replace(a, b)
# (3a) Lisnard : postes publics
NEGO = 'https://www.unenouvelleenergie.fr/david-lisnard-sur-bfmtv-le-figaro-je-veux-faire-le-menage-au-sommet-de-letat/'
NEGO_S = "Nouvelle Énergie, Grand Oral BFMTV-Le Figaro de D. Lisnard (22/11/2026, compte rendu du 23/11)"
CIT_LF = ("Il prévoit, sur un quinquennat, de retirer environ 720 000 postes des fonctions administratives et de support […]. Sur cet ensemble, "
          "environ 300 000 agents seraient réaffectés à des missions de terrain, tandis que la réduction nette des effectifs publics atteindrait, "
          "selon son objectif, 400 000 à 450 000 postes.")
m = M('lisnard', 'fonction'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (8.9, 5.2, 13.4)
_a = "Supprimer plus de 400 000 postes publics sur le mandat (≈ 700 000 postes réorganisés, soit ≈ 12 % des effectifs, dont 200 000 à 300 000 agents redéployés vers le terrain)"
assert m['proposal'].startswith(_a)
m['proposal'] = m['proposal'].replace(_a, "Supprimer en net 400 000 à 450 000 postes publics sur le quinquennat (environ 720 000 postes retirés des fonctions administratives et de support, dont environ 300 000 agents réaffectés au terrain)")
assert m['claimed'].startswith("Plus de 400 000 suppressions de postes (scénario du 27/10/2026)")
m['claimed'] = "400 000 à 450 000 postes en moins en net (Grand Oral BFMTV-Le Figaro, 22/11/2026 ; « plus de 400 000 » le 27/10/2026), économie non chiffrée ; ventilation annoncée pour décembre"
_a = "plus de 400 000 postes sur le mandat"; assert m['obstacle'].count(_a) == 1; m['obstacle'] = m['obstacle'].replace(_a, "400 000 à 450 000 postes en net sur le mandat")
m['estimates'].append({"source": NEGO_S, "year": 2026, "value": CIT_LF, "low_md": None, "high_md": None, "url": NEGO})
_a = "400 000 postes × 70 % × 30,8 k€ = 8,62 (même calcul que les 400 000 postes de Retailleau)"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, "425 000 postes (milieu de la fourchette publiée, 400 000 à 450 000 en net) × 70 % × 30,8 k€ = 9,16 (même calcul que les 400 000 postes de Retailleau)")
_a = "≈ +8,9 Md€"; assert k['formula'].count(_a) == 1; k['formula'] = k['formula'].replace(_a, "≈ +9,4 Md€")
_a = "haute, plan entièrement réalisé en 2030 : 400 000 × 30,8 k€ ≈ +12,3, + agences 1,06 = 13,4"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, "haute, plan entièrement réalisé en 2030, au haut de la fourchette : 450 000 × 30,8 k€ ≈ +13,9, + agences 1,06 = 14,9")
k.update(central=9.4, low=5.2, high=14.9)
k['inputs'].append({"label": "Objectif redit (22/11/2026)", "value": CIT_LF, "source": NEGO_S, "url": NEGO})
_a = "chiffrage selon la règle commune inchangé (400 000 postes publiés)."; assert k['note'].endswith(_a)
k['note'] = k['note'][:-len(_a)] + ("chiffrage selon la règle commune. Grand Oral BFMTV-Le Figaro (22/11/2026, compte rendu du parti du 23/11) : environ 720 000 "
             "postes retirés des fonctions administratives et de support, dont environ 300 000 agents réaffectés au terrain, réduction nette de 400 000 "
             "à 450 000 postes : fourchette publiée d'un objectif, milieu retenu (425 000 ; même règle que le milieu de la fourchette des objectifs en "
             "niveau), haut de la fourchette en borne haute ; aucune autre fiche de postes n'a de fourchette publiée.")
# (3b) Lisnard : retraites
m = M('lisnard', 'retraites'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (1.8, 1.8, 5.8)
CIT_LR = ("Il propose de porter l'âge légal de départ à 65 ans, avec 43 années et demie de cotisation, et d'engager une transition progressive vers un "
          "système mixte associant répartition et capitalisation. Dans le schéma évoqué, sur environ 27 à 28 points de cotisations retraite, 24 "
          "resteraient consacrés à la répartition et 3 seraient orientés vers la capitalisation.")
assert m['proposal'].startswith("Âge à 65 ans, socle par répartition")
m['proposal'] = m['proposal'].replace("Âge à 65 ans, socle par répartition", "Âge à 65 ans et 43,5 ans de cotisation, socle par répartition")
_a = "étage de capitalisation collective obligatoire"; assert m['proposal'].count(_a) == 1
m['proposal'] = m['proposal'].replace(_a, _a + " (3 points de cotisation sur 27 à 28, 24 restant en répartition)")
m['estimates'].append({"source": NEGO_S, "year": 2026, "value": CIT_LR, "low_md": None, "high_md": None, "url": NEGO})
k['inputs'].append({"label": "Âge, durée et capitalisation (22/11/2026)", "value": CIT_LR, "source": NEGO_S, "url": NEGO})
_a = ("Capitalisation obligatoire : environ 40 % des cotisations transférées vers des comptes individuels selon Capital (6/11/2026, paraphrase du "
      "média, sans citation du candidat) : coût de transition non chiffré.")
assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, ("Capitalisation obligatoire : sur environ 27 à 28 points de cotisations retraite, 24 restent en répartition et 3 vont à la "
     "capitalisation (Grand Oral BFMTV-Le Figaro, 22/11/2026, compte rendu du parti du 23/11 ; l'écrit du parti remplace la paraphrase de Capital du "
     "6/11/2026, « environ 40 % » des cotisations) ; champ (générations et salariés concernés) et calendrier non publiés (« transition progressive », "
     "détail annoncé « en décembre ou en janvier ») : non comptée, paramètre clé non publié, même traitement que la capitalisation de Retailleau "
     "(celle de Le Pen est comptée : montant et date publiés) ; aucune base officielle ouverte du rendement d'un point de cotisation vieillesse "
     "relevée : pas de fourchette indicative. 43,5 ans de cotisation (22/11/2026) : au-delà de la durée du droit en vigueur (43 ans), aucun effet "
     "en 2030 (règle commune du recul au-delà de 64 ans)."))
r = C['lisnard']['sim']['retraite']; assert 'duree' not in r and r['regle'].startswith("Âge légal 65 ans ;")
r['duree'] = 43.5
r['regle'] = r['regle'].replace("Âge légal 65 ans ;", "Âge légal 65 ans et 43,5 ans de cotisation (22/11/2026) ;").replace(
    "étage de capitalisation collective obligatoire,", "étage de capitalisation collective obligatoire (3 points de cotisation sur 27 à 28),")
assert '3 points' in r['regle']
# (3c) Lisnard : gel des pensions (conditionnel)
m = M('lisnard', 'gel_pensions'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (2.5, 1.2, 5.0)
m['estimates'].append({"source": NEGO_S, "year": 2026, "value": "« Il a par ailleurs évoqué, si les mesures principales ne suffisaient pas à rétablir l'équilibre, la possibilité d'une revalorisation des pensions inférieure à l'inflation au-delà d'un certain niveau de retraite, sans diminution nominale des pensions. »", "low_md": None, "high_md": None, "url": NEGO})
k['note'] += (" Grand Oral BFMTV-Le Figaro (22/11/2026) : revalorisation inférieure à l'inflation au-delà d'un certain niveau de retraite, sans baisse "
              "nominale, « si les mesures principales ne suffisaient pas » : conditionnel, seuil non publié ; seuil de 2 200 € et un an de gel gardés.")
# (3d) Lisnard : règle d'or (AFP, 23/11)
AFPL = 'https://www.boursorama.com/actualite-economique/actualites/pour-lisnard-pas-besoin-de-regle-d-or-pour-bien-gerer-les-comptes-08295f0fe5a7ae2c92af12e6464264c4'
m = M('lisnard', 'regle_or'); k = m['claude']
m['estimates'].append({"source": "AFP (Boursorama), D. Lisnard sur Public Sénat (23/11/2026)", "year": 2026, "value": "« Pourquoi pas... mais il n'y a pas besoin de règle d'or pour bien gérer les comptes publics » (sur le projet de règle d'or constitutionnelle du président de la République)", "low_md": None, "high_md": None, "url": AFPL})
k['note'] += (" AFP (23/11/2026) : « pas besoin de règle d'or pour bien gérer les comptes publics », en réponse au projet d'inscrire une règle d'or "
              "dans la Constitution ; sa propre règle institutionnelle reste sur la page de programme (relue le 23/11/2026) : fiche inchangée.")
# (4) Glucksmann : taxe Zucman non reprise, contribution de 5 % citée par le candidat
CAPG = 'https://fr.finance.yahoo.com/actualites/rapha%C3%ABl-glucksmann-l%C3%A2che-taxe-zucman-111344845.html'
CAPG_S = "Capital (repris par Yahoo Finance), entretien de R. Glucksmann à franceinfo (19/11/2026)"
m = M('glucksmann', 'zucman'); k = m['claude']; assert m.get('a_confirmer')
assert m['proposal'] == "Taxe Zucman (2 % au-delà de 100 M€) défendue en 2025 ; absente d'Acte I, statut 2027 incertain.", m['proposal']
m['proposal'] = "Taxe Zucman (2 % au-delà de 100 M€) défendue en 2025 ; absente d'Acte I ; « ne figure pas » dans son programme de 2027 (Capital, 19/11/2026)."
m['estimates'].append({"source": CAPG_S, "year": 2026, "value": "La taxe Zucman « ne figure pas dans son programme » ; à la place : « contribution exceptionnelle », « plus de 100 millions d'euros », « pour l'investissement climatique à hauteur de 5% » (le candidat)", "low_md": None, "high_md": None, "url": CAPG})
_a = "Reprise dans le programme 2027 non confirmée."; assert k['note'].startswith(_a)
k['note'] = k['note'].replace(_a, "Non reprise en 2027 : la taxe Zucman « ne figure pas » dans son programme (Capital, 19/11/2026, d'après un entretien à franceinfo).")
_a = "(taux et seuil rapportés par Public Sénat et l'AFP ; 50 Md€ selon le camp)"; assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, "(taux et seuil rapportés par Public Sénat et l'AFP, puis cités par le candidat, franceinfo, 19/11/2026 ; 50 Md€ selon le camp)")
MISS('glucksmann', "(5 % des patrimoines de plus de 100 M€ selon Public Sénat et l'AFP, 50 Md€ selon le camp,",
     "(5 % des patrimoines de plus de 100 M€ selon Public Sénat et l'AFP, puis le candidat : « contribution exceptionnelle », « plus de 100 millions d'euros », "
     "« pour l'investissement climatique à hauteur de 5% », franceinfo, 19/11/2026, cité par Capital ; 50 Md€ selon le camp,")

# --- review 59 : issue n° 81, en-tête de Philippe, service national, jours de carence (24/11/2026)
# Signalé par un lecteur (issue n° 81) ; décisions du 24/11 (délégation du porteur, règles communes appliquées aux faits vérifiés, sources
# primaires ouvertes le 24/11). Registre S371 à S375.
# (1) Philippe, en-tête : « déficit à 2 % du PIB en fin de mandat » périmé. Page « Finances publiques » (mise à jour le 18/11/2026) : « Ramener le
#     déficit sous 2,5 % de la richesse nationale à la fin du quinquennat, soit près de 150 milliards d’économies. » ; plus aucune mention de 2 %.
#     En-tête aligné sur la fiche « regle_or » (à jour depuis la review 54), même forme. Contrôle chez les 8 de l'en-tête (total.claimed,
#     total.independent) face aux fiches plus récentes (objectif de déficit, montant d'économies) : Le Pen (« déficit < 3 % en 2030 » : objectif
#     redit le 6/10, après la tribune du 1/10 qui fixe le plafond de la règle d'or à 3,9 % en 2030 ; deux niveaux distincts, déjà lus ainsi en
#     Vie quotidienne, S107), Mélenchon (106 Md€ de recettes, note d'octobre, rien de plus récent), Glucksmann, Lisnard (80 puis 200 Md€, 20 %
#     pour la dette = ~40 Md€, comme la fiche « Économies »), Attal (150 Md€, frein d'urgence de 20 Md€, distinct de l'année blanche de 15 Md€),
#     Retailleau, Zemmour (en-tête du 23/11) : aucune autre contradiction.
# (2) Philippe, service national : page « Défense » (mise à jour le 18/11/2026) : « Le rétablissement d’un service national obligatoire et
#     universel, avec le choix entre une option militaire et plusieurs options civiles, et 250 000 réservistes. » ; « Chaque jeune pourra
#     l’effectuer soit dans des fonctions civiles, soit dans des fonctions militaires » ; « … la prise en charge de chaque classe d’âge, soit
#     600 000 jeunes par an. » Durée, rémunération et calendrier non publiés : reste non chiffrable. Fourchette indicative recalculée avec
#     l'effectif publié (600 000) et la même formule par mois que l'engagement civique d'Attal et le service de Glucksmann (605 € : indemnité
#     nette de l'État 504,98 € + tutorat 100 € ; ces fiches comptent 790 000 jeunes, une génération, faute d'effectif publié ; Lisnard n'a pas
#     de fiche de service) : 600 000 × 605 € = 0,36 Md€ par mois, de −0,4 (un mois) à −3,6 (dix mois).
# (3) Jours de carence de la fonction publique, valeur commune : IGF-IGAS, revue de dépenses relative à la réduction des absences dans la fonction
#     publique (juillet 2024), tableau 12 (Direction du budget, données de 2022, hors CAS « Pensions », sans effet de comportement), en M€ :
#     1 jour (situation actuelle) 113 (État et opérateurs) + 94 (territoriale) + 42 (hospitalière) = 249 ; passage à 2 jours 67 + 74 + 33 = 174 ;
#     passage à 3 jours 112 + 122 + 54 = 289. Les trois versants sont dans les administrations publiques : +0,17 (2 jours), +0,29 (3 jours),
#     −0,25 (suppression du jour actuel). Remplace 0,11 (216 − 108 M€, Public Sénat, État seul). Philippe (chomage) et Retailleau (etat) :
#     0,11 → 0,29, bornes par la même formule. Mélenchon : « Garantir le droit à l'arrêt maladie par l'indemnisation à 100 % du salaire, la
#     suppression des jours de carence et l'auto-déclaration pour les arrêts de courte durée » (programme du 6/11, « Construire la Sécurité
#     sociale intégrale ») : mesure générale, qui n'exclut pas les agents publics : appliquée à eux (décision du 24/11, voir (3c)), fiche
#     « carence » −0,25 − 0,9 ; partie privée
#     non comptée. Zemmour : trois jours de carence du programme de 2022, non reconfirmés, inchangé. Aucune autre mesure de carence dans la
#     fonction publique chez les 8. Simulateur inchangé ; aucun texte du quiz n'utilise 0,11.
IGFAB = 'https://www.igas.gouv.fr/sites/igas/files/2024-09/Rapport%20Igas-IGF%20Absent%C3%A9isme%20fonction%20publique%20(revue%20de%20d%C3%A9penses).pdf'
IGFAB_S = "IGF-IGAS, revue de dépenses relative à la réduction des absences dans la fonction publique (juillet 2024)"
IN_CAR = {"label": "Jours de carence de la fonction publique (valeur commune)",
          "value": ("Tableau 12 : passage de 1 à 3 jours : 112 M€ (État et opérateurs) + 122 M€ (territoriale) + 54 M€ (hospitalière) = 289 M€, soit +0,29 Md€ "
                    "(Direction du budget, données de 2022, hors CAS « Pensions », sans effet de comportement ; passage à 2 jours : +0,17 ; jour actuel : 0,25)"),
          "source": IGFAB_S, "url": IGFAB}
PSCAR = 'https://www.publicsenat.fr/actualites/economie/arrets-maladie-les-senateurs-augmentent-a-trois-jours-le-delai-de-carence-dans-la-fonction-publique'
# (1) Philippe : en-tête
t = C['philippe']['total']; assert t['claimed'] == "retraites ≈ +30 Md€/an à terme, déficit à 2 % du PIB en fin de mandat", t['claimed']
t['claimed'] = ("retraites ≈ +30 Md€/an à terme ; déficit sous 2,5 % du PIB en fin de quinquennat, « près de 150 milliards d'économies » "
                "(site de campagne, 18/11/2026)")
assert M('philippe', 'regle_or')['claimed'].startswith("Déficit sous 2,5 % du PIB en fin de quinquennat")
for c0 in D['candidates']:
    assert not re.search(r"déficit à 2 %|\b2 % du PIB", c0['total']['claimed'] + ' ' + (c0['total'].get('independent') or '')), c0['id']
# (2) Philippe : service national
PHDE = 'https://www.edouardphilippe.fr/programme/defense'; PHDE_S = "Site de campagne d'Édouard Philippe, programme « Défense » (mis à jour le 18/11/2026)"
CIT_PHSN = ("Le rétablissement d’un service national obligatoire et universel, avec le choix entre une option militaire et plusieurs options civiles, "
            "et 250 000 réservistes. » ; « Chaque jeune pourra l’effectuer soit dans des fonctions civiles, soit dans des fonctions militaires » ; "
            "« … la prise en charge de chaque classe d’âge, soit 600 000 jeunes par an.")
m = M('philippe', 'service_national'); k = m['claude']; assert k.get('nc') and (k['central'], k['low'], k['high']) == (0, 0, 0)
assert m['proposal'] == "Rétablir un service national obligatoire pour les jeunes, avec un volet environnemental." and m['estimates'] == []
m['proposal'] = ("Rétablir un service national obligatoire et universel pour chaque classe d'âge, avec le choix entre une option militaire et "
                 "plusieurs options civiles (600 000 jeunes par an).")
_ex = [i for i in k['inputs'] if i['label'] == 'Annonce']; assert len(_ex) == 1 and len(k['inputs']) == 2
k['inputs'] = [{"label": "Proposition (18/11/2026)", "value": "« " + CIT_PHSN + " »", "source": PHDE_S, "url": PHDE}] + _ex
m['estimates'] = [{"source": PHDE_S, "year": 2026, "value": "« " + CIT_PHSN + " »", "low_md": None, "high_md": None, "url": PHDE},
                  {"source": "L'Express via Orange Actu", "year": 2026, "value": _ex[0]['value'], "low_md": None, "high_md": None, "url": _ex[0]['url']}]
_a = "Par la loi ; capacités d'accueil et d'encadrement à bâtir pour environ 800 000 jeunes par an ; durée, forme et calendrier non publiés."
assert m['obstacle'] == _a, m['obstacle']
m['obstacle'] = "Par la loi ; capacités d'accueil et d'encadrement à bâtir pour 600 000 jeunes par an ; durée, rémunération et calendrier non publiés."
assert k['formula'] == "Non chiffrable : durée et forme non publiées"
k['formula'] = "Non chiffrable : durée et rémunération non publiées"
assert k['note'] == "Indicatif : de −0,5 (un mois) à −4,8 Md€ (dix mois) par an, mêmes calculs que pour Attal et Glucksmann ; montée en charge non publiée."
k['note'] = ("Indicatif : de −0,4 (un mois) à −3,6 Md€ (dix mois) par an : 600 000 jeunes par an (chiffre publié) × 605 € par mois (indemnité nette "
             "de l'État 504,98 € + tutorat 100 €), même formule par mois que l'engagement civique d'Attal et le service de Glucksmann, qui comptent "
             "790 000 jeunes (une génération) faute d'effectif publié ; montée en charge non publiée.")
for cid, mid in (('attal', 'engagement_civique'), ('glucksmann', 'service_civique')):
    assert "790 000 jeunes ×" in M(cid, mid)['claude']['formula'] and "605 €" in M(cid, mid)['claude']['formula'], cid
sj = C['philippe']['sim']['service_jeunes']; assert sj == {"note": "Service national obligatoire : durée, forme et indemnité non publiées, non calculé ici."}
sj['note'] = "Service national obligatoire et universel, militaire ou civil au choix (600 000 jeunes par an) : durée et indemnité non publiées, non calculé ici."
# (3a) Philippe : jours de carence
m = M('philippe', 'chomage'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (3.1, 1.1, 6.1)
_a = ("Chômage : entre iFRAP (≈1) et Unédic (≈6), ajusté des réductions déjà votées ≈ +3 ; carence de 1 à 3 jours dans la fonction publique : "
      "+0,1 (216 − 108 M€, même valeur que Retailleau) ≈ +3,1 Md€")
assert k['formula'] == _a, k['formula']
k['formula'] = ("Chômage : entre iFRAP (≈1) et Unédic (≈6), ajusté des réductions déjà votées ≈ +3 ; carence de 1 à 3 jours dans la fonction publique, "
                "trois versants : +0,29 (valeur commune, revue de dépenses IGF-IGAS 2024, tableau 12 ; même valeur que Retailleau) ≈ +3,3 Md€ ; "
                "bornes : iFRAP 1 + 0,29 ≈ 1,3 ; Unédic 6 + 0,29 ≈ 6,3")
k.update(central=3.3, low=1.3, high=6.3)
_i = [n for n, i in enumerate(k['inputs']) if i['url'] == PSCAR]; assert len(_i) == 1; k['inputs'][_i[0]] = IN_CAR
# (3b) Retailleau : jours de carence
m = M('retailleau', 'etat'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (9.0, 5.3, 13.5)
_a = " + 3 jours de carence 0,11 ≈ +9,0 Md€."; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, (" + 3 jours de carence dans la fonction publique, trois versants : 0,29 (valeur commune, revue de dépenses IGF-IGAS "
                                         "2024, tableau 12 ; même valeur que Philippe) ≈ +9,2 Md€."))
_a = "agences 0 à 1,06 ; d'où 5,3 à 13,5"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, "agences 0 à 1,06 ; carence 0,29 dans les deux bornes ; d'où 5,5 à 13,7")
k.update(central=9.2, low=5.5, high=13.7)
_i = [n for n, i in enumerate(k['inputs']) if i['url'] == PSCAR]; assert len(_i) == 1; k['inputs'][_i[0]] = IN_CAR
_a = "carence : 3 Md€ annoncés, 0,11 Md€ comptés (216 − 108 M€, Public Sénat ; même valeur que Philippe)"; assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, ("carence : 3 Md€ annoncés, 0,29 Md€ comptés (trois versants de la fonction publique, revue de dépenses IGF-IGAS 2024, "
                                   "tableau 12 ; même valeur que Philippe)"))
_s = json.dumps(D['candidates'], ensure_ascii=False); assert PSCAR not in _s and not re.search(r"carence[^.;]{0,40}0,11|0,11[^.;]{0,40}carence|216 − 108", _s)
# (3c) Mélenchon : arrêts maladie payés à 100 % et fin des jours de carence (programme du 6/11). Décision du 24/11 (coordination de la revue,
#      règle commune) : la mesure est générale et n'exclut pas les agents publics : elle s'applique à eux, même règle que les baisses de
#      cotisations annoncées pour « les salariés » sans exclure le public (Attal, Retailleau : appliquées aux agents, hypothèse écrite dans la
#      note). Fiche « carence » (thème travail, comme la fiche de Philippe) : fin du jour de carence des agents −0,25 (valeur commune, tableau
#      12) + retour au plein traitement en congé de maladie ordinaire −0,9 (même revue, tableau 1 : 300 M€ par versant, FPE, FPT, FPH, données
#      2022, hors CAS « Pensions », à absentéisme constant ; passage à 90 % en vigueur depuis le 1er mars 2025 : loi de finances pour 2025,
#      art. 189, modifiant l'article L. 822-3 du code général de la fonction publique, et décrets n° 2025-197 et 2025-198 du 27/02/2025 pour les
#      contractuels et les autres corps, réponse ministérielle publiée au JO le 27/05/2025). Bornes : ±0, comme les jours de carence de
#      Philippe et de Retailleau (valeurs sans effet de comportement ; les scénarios d'absentéisme de ±10 à ±50 % des tableaux 14 à 16 ne sont
#      pas des estimations). Verdict « faisable » (loi). Partie privée (indemnités journalières à 100 %, fin des trois jours de carence de la
#      Sécurité sociale) : coût non publié, aucun chiffrage officiel ouvert, reste listée non comptée. Simulateur : note inchangée.
LVCAR = 'https://melenchon2027.fr/programme/livre/mettre-en-securite-sociale/chapitre1'
LVCAR_S = "La France insoumise, « L'Avenir en commun », programme publié le 6/11/2026, « Mettre en sécurité sociale », chapitre 1"
CIT_LVCAR = "Garantir le droit à l'arrêt maladie par l'indemnisation à 100 % du salaire, la suppression des jours de carence et l'auto-déclaration pour les arrêts de courte durée"
QE6283 = 'https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE6283'
ADD('melenchon', {'id': 'carence', 'theme': 'travail', 'title': 'Arrêts maladie des agents publics payés à 100 %',
  'proposal': ("Arrêts maladie indemnisés à 100 % du salaire, sans jour de carence, et auto-déclaration des arrêts de courte durée ; pour les "
               "agents publics : fin du jour de carence et retour au plein traitement pendant le congé de maladie ordinaire (90 % aujourd'hui "
               "les trois premiers mois)."),
  'claimed': 'Non chiffré', 'claimed_md': None,
  'estimates': [{"source": LVCAR_S, "year": 2026, "value": "« " + CIT_LVCAR + " »", "low_md": None, "high_md": None, "url": LVCAR},
                {"source": IGFAB_S, "year": 2024,
                 "value": "Tableaux 12 et 1 : jour de carence des agents : 249 M€ (113 État et opérateurs, 94 territoriale, 42 hospitalière) ; taux de remplacement à 90 % au lieu du plein traitement : 300 M€ par versant, 900 M€ (données de 2022, à absentéisme constant)",
                 "low_md": None, "high_md": None, "url": IGFAB}],
  'consensus': 'isolé', 'verdict': 'faisable',
  'obstacle': ("Par la loi (code général de la fonction publique, art. L. 822-3 ; loi de finances pour 2018, art. 115, pour le jour de carence) "
               "et par décret pour les contractuels ; " + FNP + "."),
  'claude': {'id': 'carence', 'central': -1.15, 'low': -1.15, 'high': -1.15, 'method': 'ascendant',
    'formula': ("Agents publics, trois versants : fin du jour de carence −0,25 (valeur commune : 249 M€, revue de dépenses IGF-IGAS 2024, "
                "tableau 12) + retour au plein traitement en congé de maladie ordinaire −0,9 (valeur commune : 300 M€ par versant, même revue, "
                "tableau 1) ≈ −1,15 Md€ ; bornes égales à la valeur centrale, comme les jours de carence de Philippe et de Retailleau "
                "(chiffrages sans effet de comportement)"),
    'inputs': [{"label": "Proposition (6/11/2026)", "value": "« " + CIT_LVCAR + " »", "source": LVCAR_S, "url": LVCAR},
               {"label": "Jour de carence des agents (valeur commune)", "value": "Tableau 12 : 1 jour (situation actuelle) : 113 M€ (État et opérateurs) + 94 M€ (territoriale) + 42 M€ (hospitalière) = 249 M€, soit 0,25 Md€ (Direction du budget, données de 2022, hors CAS « Pensions »)", "source": IGFAB_S, "url": IGFAB},
               {"label": "Plein traitement en congé de maladie (valeur commune)", "value": "Tableau 1 : « Mise en place d'un taux de remplacement à 90 % de la rémunération en arrêt maladie en lieu et place du plein traitement » : 300 M€ par versant (FPE, FPT, FPH), 900 M€ au total, à absentéisme constant, hors CAS « Pensions »", "source": IGFAB_S, "url": IGFAB},
               {"label": "Droit en vigueur (90 % depuis le 1er mars 2025)", "value": "« l'article 189 de la loi n° 2025-127 du 14 février 2025 de finances pour 2025 a modifié l'article L. 822-3 du code général de la fonction publique pour y préciser que, désormais, les fonctionnaires en congé de maladie ordinaire perçoivent pendant trois mois, 90 % de leur traitement » ; contractuels et autres corps : décrets n° 2025-197 et 2025-198 du 27 février 2025 ; entrée en vigueur le 1er mars 2025", "source": "Assemblée nationale, réponse ministérielle à la question écrite n° 6283 (JO du 27/05/2025)", "url": QE6283}],
    'note': ("Hypothèse : la mesure ne distingue pas le public du privé ; elle est appliquée aux agents publics (même règle que les baisses de "
             "cotisations annoncées pour « les salariés » sans exclure le public, chez Attal et Retailleau). Partie privée (indemnités journalières "
             "de la Sécurité sociale à 100 % du salaire, fin des trois jours de carence du régime général) : coût non publié, aucun chiffrage "
             "officiel ouvert, listée non comptée. Auto-déclaration des arrêts de courte durée : durée non publiée, non chiffrée. Les deux valeurs "
             "sont calculées à absentéisme constant (données de 2022) ; la revue note que sa méthode « a tendance à surestimer l'impact "
             "financier » du taux de 90 % et que l'économie budgétaire dépend de l'évolution de l'absentéisme.")}})
t = C['melenchon']['claude_total']
_a = "arrêts maladie payés à 100 %, fin des jours de carence et auto-déclaration des arrêts de courte durée (durée non publiée)"; assert t['missing'].count(_a) == 1
t['missing'] = t['missing'].replace(_a, ("arrêts maladie payés à 100 % et fin des jours de carence dans le secteur privé (indemnités journalières à 100 % et fin "
    "des trois jours de carence de la Sécurité sociale ; la partie agents publics est comptée dans la fiche « Arrêts maladie des agents publics "
    "payés à 100 % ») et auto-déclaration des arrêts de courte durée (durée non publiée)"))
k = M('melenchon', 'secu100')['claude']; _a = "Arrêts maladie payés à 100 % et fin des jours de carence : coût non publié, non comptés."
assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, ("Arrêts maladie payés à 100 % et fin des jours de carence : partie agents publics comptée dans la fiche « Arrêts maladie "
                                   "des agents publics payés à 100 % » ; partie privée : coût non publié, non comptée."))
assert C['melenchon']['sim']['carence_note'].startswith("Arrêts maladie payés à 100 % et fin des jours de carence")
D['asof'] = '24 novembre 2026'

# --- review 60 : audit du 24/11 (24/11/2026)
# Audit indépendant des 8 candidats du 24/11 (cinq relevés, chaque erreur avec sa preuve, revérifiée avant correction : calculs refaits, sources
# rouvertes le 24/11). Décisions du 24/11 (délégation du porteur, règles communes appliquées aux faits vérifiés), registre S377 et suivants ;
# une erreur non confirmée va au registre (« a_verifier ») sans correction. Chaque correction vaut pour toutes les fiches du même type chez les 8.
# (1) Prisons (Le Pen, Philippe, Lisnard, Retailleau, Zemmour) : coût annuel d'un détenu = chiffre officiel le plus récent du ministère de la
#     Justice (réponse à la question écrite n° 13927, JO du 26/05/2026 : « En 2024, le coût moyen d'une journée de détention s'élevait à 129,33
#     euros, dont 95,48 euros de dépenses de personnel et 33,86 euros de dépenses d'exploitation » ; 129,33 × 365 ≈ 47,2 k€, fonctionnement,
#     hors investissement : même champ que la valeur centrale « construction exclue ») au lieu de 32 k€ (Terra Nova, conférence de consensus,
#     source secondaire et ancienne). Montée en charge : la règle écrite de la méthode (« 70 % du plan en 2030 s'il est sans date, la
#     construction en borne, comme les places de prison ») s'applique aux places de prison (la review 58 les comptait en entier) : plan sans
#     calendrier = 70 % en 2030 ; plan daté (Zemmour, « 100 000 places de prison en 24 mois », site de campagne) = places ouvertes en entier en
#     2030. Bornes par la même formule que les places d'accueil du jeune enfant : basse = valeur centrale + construction (370 k€ la place sur
#     5 ans) ; haute = moitié des places ouvertes en 2030.
# (2) Peines planchers : la base des 0,13 de Retailleau est la loi de 2007 (peines minimales des récidivistes) : ≈ 4 000 années
#     d'emprisonnement ferme de plus par an (Infostat Justice n° 118, octobre 2012, cité par Terra Nova), × coût d'un détenu = 0,19. Même valeur
#     pour chaque candidat qui propose de rétablir des peines minimales générales, reconfirmées en 2026 : Le Pen (« des peines minimales et la
#     comparution immédiate des interpellés », pétition du RN, octobre 2026), Lisnard (« rétablir les peines planchers pour les récidivistes »,
#     programme « Sécurité »), Zemmour (« Peines plancher », site de campagne, relu le 24/11 ; RCF, 21/11), Retailleau. Philippe vise les seules
#     violences contre les dépositaires de l'autorité publique et les professeurs : la base, propre à la loi de 2007, ne s'y applique pas ;
#     listée non comptée.
QE13927 = 'https://questions.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE13927.pdf'
QE13927_S = "Ministère de la Justice, réponse à la question écrite n° 13927 (JO du 26/05/2026)"
CNAPE_TN = 'https://www.cnape.fr/documents/pour-en-finir-avec-les-peines-plancher'
DET = 47.205  # k€ par détenu et par an (129,33 € × 365)
IN_DET = {"label": "Coût d'un détenu (valeur commune)",
          "value": ("« En 2024, le coût moyen d'une journée de détention s'élevait à 129,33 euros, dont 95,48 euros de dépenses de personnel et "
                    "33,86 euros de dépenses d'exploitation » : 129,33 € × 365 ≈ 47 200 € par an (fonctionnement, hors investissement)"),
          "source": QE13927_S, "url": QE13927}
IN_PP = {"label": "Peines planchers de 2007 (valeur commune)",
         "value": ("« L'accroissement du niveau moyen d'emprisonnement ferme aurait provoqué une augmentation de près de 4% du total des années "
                   "prononcées sur cette période de 3 ans, soit 12000 années d'emprisonnement ferme (4000 années supplémentaires par an) » "
                   "(Infostat Justice n° 118, octobre 2012) : 4 000 × 47,2 k€ ≈ 0,19 Md€ par an"),
         "source": "Terra Nova, « Pour en finir avec les peines plancher » (document hébergé par la CNAPE)", "url": CNAPE_TN}
PP_VAL = round(4000 * DET / 1e6, 2)  # 0,19
def _fr(x, d=1): return f"{x:.{d}f}".replace('.', ',')
PRIS_OB0 = ("Capacités à bâtir (places et surveillants) : le programme de 15 000 places lancé en 2018 en a livré 7 684 brutes (5 711 nettes) ; "
            "63 303 places opérationnelles pour 90 173 détenus au 10/09/2026.")
PRIS_N = ("Valeur centrale au seul coût de fonctionnement (coût annuel d'un détenu, ministère de la Justice, 2024), construction en borne basse ; "
          "plan sans calendrier publié : 70 % des places ouvertes en 2030, plan daté : selon son calendrier (même règle que les plans de "
          "recrutement et les places d'accueil du jeune enfant), la même pour les cinq candidats qui proposent des places. Verdict « sous "
          "conditions » pour toutes les fiches prisons (capacités à bâtir).")
def _prison(cid, mid, n, pp, daté, extra_f=''):
    m = M(cid, mid); k = m['claude']
    part = 1.0 if daté else 0.7
    pl = n * DET * part / 1e6; half = n * DET * 0.5 / 1e6; cons = n * 370 / 5 / 1e6
    c = round(pl + (PP_VAL if pp else 0), 1); lo = round(pl + cons + (PP_VAL if pp else 0), 1); hi = round(half + (PP_VAL if pp else 0), 1)
    ns = f"{n:,}".replace(',', ' ')
    f = ("Règle commune des places de prison (Le Pen, Philippe, Lisnard, Retailleau, Zemmour), construction exclue : coût annuel d'un détenu "
         "47,2 k€ (ministère de la Justice : 129,33 € par jour en 2024, fonctionnement) ; "
         + ("plan daté (« en 24 mois ») : places ouvertes en entier en 2030, " if daté else "plan sans calendrier publié : 70 % des places ouvertes en 2030, ")
         + f"{ns} × 47,2 k€" + ("" if daté else " × 70 %") + f" ≈ {_fr(pl, 2)}"
         + (f" ; peines planchers : 4 000 années de détention de plus par an (loi de 2007, Infostat Justice) × 47,2 k€ ≈ {_fr(PP_VAL, 2)}" if pp else "")
         + extra_f + f" → −{_fr(c)} ; borne basse avec la construction : 370 k€ la place (Sénat, cité par Montaigne) × {ns} sur 5 ans ≈ {_fr(cons, 2)} "
         f"de plus → −{_fr(lo)} ; borne haute : moitié des places ouvertes en 2030 ({_fr(half, 2)}"
         + (f" + peines planchers {_fr(PP_VAL, 2)}" if pp else "") + f") → −{_fr(hi)}")
    k.update(central=-c, low=-lo, high=-hi, formula=f)
    _i = [n0 for n0, i in enumerate(k['inputs']) if i['label'] in ("Coût d'un détenu",)]; assert len(_i) == 1, (cid, mid)
    k['inputs'][_i[0]] = IN_DET
    if pp and not any(i['label'] == IN_PP['label'] for i in k['inputs']): k['inputs'].insert(_i[0] + 1, IN_PP)
    assert 'CNAPE' not in json.dumps([i for i in k['inputs'] if i['label'] != IN_PP['label']], ensure_ascii=False), (cid, mid)
    return m, k
_old = {(c0, m0): M(c0, m0)['claude']['central'] for c0, m0 in (('le-pen', 'prisons'), ('philippe', 'prisons'), ('lisnard', 'prisons'), ('retailleau', 'securite'), ('zemmour', 'prisons'))}
assert _old == {('le-pen', 'prisons'): -1.0, ('philippe', 'prisons'): -1.0, ('lisnard', 'prisons'): -0.6, ('retailleau', 'securite'): -1.4, ('zemmour', 'prisons'): -3.2}, _old
# Le Pen : 30 000 places et peines minimales
RNPET = 'https://rassemblementnational.fr/petition/face-au-chaos-la-france-en-ordre'
RNPET_S = "Rassemblement national, pétition « Face au chaos, la France en ordre » (octobre 2026)"
m, k = _prison('le-pen', 'prisons', 30000, True, False)
assert m['proposal'] == "Construire 30 000 places de prison."
m['proposal'] = "Construire 30 000 places de prison ; peines minimales et comparution immédiate des interpellés."
m['title'] = "30 000 places de prison, peines minimales"
m['estimates'].append({"source": RNPET_S, "year": 2026, "value": "« Un sursaut pénal : des peines minimales et la comparution immédiate des interpellés »", "low_md": None, "high_md": None, "url": RNPET})
k['inputs'].append({"label": "Peines minimales (octobre 2026)", "value": "« Un sursaut pénal : des peines minimales et la comparution immédiate des interpellés »", "source": RNPET_S, "url": RNPET})
k['note'] = ("Calendrier non publié (le camp inscrit 1,0 Md€ en 2027). " + PRIS_N + " Peines minimales : même valeur que les peines planchers de "
             "Retailleau, Lisnard et Zemmour (loi de 2007) ; par la loi (dispositif de 2007 jugé conforme, le juge pouvant y déroger).")
# Philippe : 30 000 places (peines planchers ciblées non comptées)
m, k = _prison('philippe', 'prisons', 30000, False, False)
k['note'] = ("Calendrier non publié. " + PRIS_N + " Loi d'accélération des prisons : contenu non publié (voie juridique : loi ordinaire). Peines "
             "planchers pour les violences contre les dépositaires de l'autorité publique et les professeurs : champ plus étroit que la loi de 2007 "
             "(base de la valeur commune des peines planchers), non comptées.")
MISS_ADD('philippe', "peines planchers pour les violences contre les dépositaires de l'autorité publique et les professeurs (champ plus étroit que la "
         "loi de 2007, base de la valeur commune des peines planchers de Le Pen, Lisnard, Retailleau et Zemmour : aucune base officielle ouverte de ce champ)")
# Lisnard : 20 000 places et peines planchers des récidivistes
NESEC = 'https://www.unenouvelleenergie.fr/notre-programme/securite/'; NESEC_S = "Nouvelle Énergie, programme « Sécurité »"
m, k = _prison('lisnard', 'prisons', 20000, True, False)
assert m['proposal'] == "Construire 20 000 places de prison supplémentaires."
m['proposal'] = "Construire 20 000 places de prison supplémentaires ; rétablir les peines planchers pour les récidivistes."
m['title'] = "20 000 places de prison, peines planchers"
m['estimates'].append({"source": NESEC_S, "year": 2026, "value": "« rétablir les peines planchers pour les récidivistes »", "low_md": None, "high_md": None, "url": NESEC})
k['inputs'].append({"label": "Peines planchers (programme)", "value": "« rétablir les peines planchers pour les récidivistes »", "source": NESEC_S, "url": NESEC})
k['note'] = ("Calendrier non publié. " + PRIS_N + " Peines planchers des récidivistes : même champ que la loi de 2007, même valeur que Le Pen, "
             "Retailleau et Zemmour ; par la loi.")
# Retailleau : 40 000 places et peines minimales (pacte constitutionnel)
m, k = _prison('retailleau', 'securite', 40000, True, False)
k['note'] = ("Calendrier non publié. " + PRIS_N + " 40 000 places depuis le 12/11/2026 (franceinfo et BFMTV ; 10 000 dans le plan du 12/10). "
             "Places de prison : capacités à bâtir, comme dans les autres fiches prisons : " + PRIS_OB0[len("Capacités à bâtir (places et surveillants) : "):-1]
             + ". Cette partie relève de « sous conditions » ; le verdict de la fiche suit l'obstacle le plus fort, le pacte constitutionnel. "
             "Peines minimales : même valeur que Le Pen, Lisnard et Zemmour (loi de 2007).")
_t = [e for e in m['estimates'] if e['source'] == "Terra Nova (via CNAPE)"]; assert len(_t) == 1
# Zemmour : 100 000 places en 24 mois et peines planchers
PRIO_Z = 'https://www.ericzemmour.fr/priorites'; PRIO_ZS = "Site de campagne d'É. Zemmour, « Nos priorités pour les Français » (relu le 24/11/2026)"
CIT_ZPR = "Prélèvements des amendes sur les salaires et les aides sociales, construction de 100 000 places de prison en 24 mois."
m, k = _prison('zemmour', 'prisons', 100000, True, True)
assert m['proposal'].startswith("Recruter 40 000 gardiens de prison et construire très rapidement 100 000 places de prison supplémentaires, en préfabriqué.")
m['proposal'] = ("Recruter 40 000 gardiens de prison et construire 100 000 places de prison supplémentaires en 24 mois, en préfabriqué ; rétablir "
                 "les peines planchers.")
m['title'] = "100 000 places de prison, peines planchers"
m['estimates'].insert(0, {"source": PRIO_ZS, "year": 2026, "value": "« " + CIT_ZPR + " » ; « Peines plancher et loi anti-casseurs. »", "low_md": None, "high_md": None, "url": PRIO_Z})
k['inputs'].insert(0, {"label": "Proposition (site de campagne)", "value": "« " + CIT_ZPR + " » ; « Peines plancher et loi anti-casseurs. »", "source": PRIO_ZS, "url": PRIO_Z})
m['obstacle'] = ("Capacités à bâtir (places et surveillants) : 100 000 places annoncées en 24 mois, quand le programme de 15 000 places lancé en "
                 "2018 en a livré 7 684 brutes (5 711 nettes) ; 63 303 places opérationnelles pour 90 173 détenus au 10/09/2026.")
k['note'] = (PRIS_N + " Calendrier publié : 100 000 places « en 24 mois » (site de campagne, relu le 24/11/2026) : places ouvertes en entier "
             "en 2030 ; borne basse : construction étalée sur le mandat si le calendrier glisse. 40 000 gardiens de prison (franceinfo, 12/11/2026) : "
             "ils servent les places du même plan ; le coût annuel d'un détenu (47,2 k€, la même valeur pour les cinq candidats) comprend le "
             "personnel : au barème des recrutements publics, 40 000 × 61,6 k€ ≈ 2,5 Md€, compris dans les 4,7 Md€ comptés pour 100 000 places, "
             "sans ajout (pas de double compte). Redit à Toulon le 21/11/2026 (100 000 places et « le rétablissement des peines planchers », RCF) ; "
             "le chiffre de 200 000 donné par des directs du 12/11 n'est pas redit : 100 000 gardés. Peines planchers : même valeur que Le Pen, "
             "Lisnard et Retailleau (loi de 2007) ; par la loi.")
for cid, mid in (('le-pen', 'prisons'), ('philippe', 'prisons'), ('lisnard', 'prisons'), ('retailleau', 'securite'), ('zemmour', 'prisons')):
    assert not re.search(r"32 000|32 k€|quatre candidats", json.dumps(M(cid, mid)['claude'], ensure_ascii=False)), (cid, mid)
    if cid != 'retailleau': assert M(cid, mid)['verdict'] == 'sous_conditions'
# (3) Inflation commune : une seule prévision officielle pour toutes les mesures qui en dépendent (gels, années blanches, désindexations,
#     indexations ; fiches et simulateur) : la plus récente, celle du projet de loi de finances pour 2027 (rapport économique, social et
#     financier, publié le 6/10/2026, après les projections de la Banque de France du 15/09/2026) : prix à la consommation hors tabac (indice
#     des revalorisations) +2,1 % en 2026, +1,7 % en 2027, +1,75 % par an de 2028 à 2030 (tableau « Principaux indicateurs du scénario
#     macroéconomique 2025-2030 »). Attal (année blanche de 2028, revalorisations calculées sur 2027 : 1,7 % ; médiane des chiffrages ramenés
#     à cette inflation), Lisnard (gel d'un an, IPP calculé pour +2,5 % au 1/01/2027 : ramené à 1,7 %), Mélenchon (point d'indice indexé :
#     2028, 2029 et désormais 2030, la prévision de 2029 étant publiée), simulateur (1,7 % au lieu de 1,8 %).
RESF = 'https://www.tresor.economie.gouv.fr/Articles/03454e04-445d-4ce6-832b-cff601a11485/files/56839f98-37fc-48d8-b502-81cac5a48cad'
RESF_S = "Projet de loi de finances pour 2027, rapport économique, social et financier (6/10/2026)"
IN_INF = {"label": "Inflation prévue (valeur commune)",
          "value": ("Prix à la consommation hors tabac : +2,1 % en 2026, +1,7 % en 2027, +1,75 % par an de 2028 à 2030 (tableau « Principaux "
                    "indicateurs du scénario macroéconomique 2025-2030 »)"),
          "source": RESF_S, "url": RESF}
INF27 = 1.7
# Attal : année blanche de 2028
m = M('attal', 'annee_blanche'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (5.0, 1.8, 6.0)
assert k['formula'].startswith("Chiffrages 2026 (3,6 et 4,3 Md€ pour ≈1,3 % d'inflation) rapportés à 1,8 % d'inflation")
_a, _b = 3.6 * INF27 / 1.3, 4.3 * INF27 / 1.3
k['formula'] = ("Chiffrages 2026 (3,6 et 4,3 Md€ pour ≈ 1,3 % d'inflation) rapportés à l'inflation de 2027 qui fixe les revalorisations de 2028, "
                f"1,7 % (valeur commune, projet de loi de finances pour 2027) : {_fr(_a, 2)} et {_fr(_b, 2)}, médiane ≈ +{_fr((_a + _b) / 2)} Md€ ; borne haute "
                f"{_fr(_b)} ; borne basse : prestations hors pensions seules (1,3 × 1,7/1,3 = 1,7), si la plupart des pensions sont exemptées")
k.update(central=round((_a + _b) / 2, 1), low=1.7, high=round(_b, 1))
assert k['central'] == 5.2 and k['high'] == 5.6
k['inputs'].append(IN_INF)
k['note'] = k['note'].replace("Dépend de l'inflation en 2028 et du seuil des petites retraites.", "Dépend de l'inflation de 2027 (1,7 % prévus) et du seuil des petites retraites.")
s = C['attal']['sim']; assert s['gel_pct'] == 1.8; s['gel_pct'] = INF27
assert s['gel_note'].count("(inflation prévue 1,8 %)") == 1
s['gel_note'] = s['gel_note'].replace("(inflation prévue 1,8 %)", "(inflation prévue pour 2027 : 1,7 %, projet de loi de finances pour 2027)")
# Lisnard : gel d'un an des pensions au-delà de 2 200 €
m = M('lisnard', 'gel_pensions'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (2.5, 1.2, 5.0)
_r = INF27 / 2.5; _c = (2.8 - 0.2 * 1.6) * _r
k['formula'] = ("IPP (note n° 129, 28/09/2026) : désindexation pour un an des pensions de base des retraités dont la retraite brute totale dépasse "
                "2 000 € ≈ 2,8 Md€ ; au-delà de 3 000 € ≈ 1,2 ; seuil de 2 200 € brut par interpolation ≈ 2,48, pour une revalorisation évitée de "
                f"2,5 % (hypothèse de l'IPP au 1/01/2027) ; ramené à l'inflation commune (1,7 %, projet de loi de finances pour 2027) : × 1,7/2,5 ≈ +{_fr(_c)} "
                "(un an de gel, effet durable sur le niveau des pensions en 2030, même lecture que l'année blanche d'Attal) ; borne haute : gel "
                f"renouvelé une 2e année (+1,75 %) ≈ +{_fr(2.48 * (1.7 + 1.75) / 2.5)} ; borne basse : seuil de 3 000 € (seuil net ou gel limité à la part au-delà "
                f"du seuil) ≈ +{_fr(1.2 * _r)}")
k.update(central=round(_c, 1), low=round(1.2 * _r, 1), high=round(2.48 * (1.7 + 1.75) / 2.5, 1))
assert (k['central'], k['low'], k['high']) == (1.7, 0.8, 3.4), (k['central'], k['low'], k['high'])
k['inputs'].append(IN_INF)
IPP129 = 'https://www.ipp.eu/wp-content/uploads/2026/09/Note_contribution_retraites_129.pdf'
k['inputs'].append({"label": "Hypothèse d'inflation de l'IPP", "value": "« revalorisés comme l'inflation prévue (+2,5 % au 1er janvier 2027) » ; seuil : retraités « dont la retraite brute totale (tous régimes) » dépasse 2 000 ou 3 000 €", "source": "IPP, note n° 129 (septembre 2026)", "url": IPP129})
s = C['lisnard']['sim']; assert s['gel_pct'] == 1.8 and s['gel_min'] == 2200
s['gel_pct'] = INF27
s['gel_min'] = 2000
s['gel_note'] = ("Pensions au-dessus de 2 200 € brut par mois (≈ 2 000 € net au taux normal de CSG, seuil lu en brut comme dans la fiche) non "
                 "revalorisées pendant un an (inflation prévue pour 2027 : 1,7 %, projet de loi de finances pour 2027 ; durée non publiée)")
# Mélenchon : point d'indice indexé (2028, 2029, 2030)
m = M('melenchon', 'point_indice'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-33.3, -33.3, -22.0)
_cum = (1.017 * 1.0175 * 1.0175 - 1) * 100; _ix = 2.4 * 1.1 * _cum
k['formula'] = ("+1 % de la valeur du point = 2,4 Md€ par an (Gouvernement, juillet 2026) ; +10 % (publié, immédiat) ≈ −24,0 Md€ ; indexation sur "
                "l'inflation ensuite (programme du 6/11/2026), par rapport au droit en vigueur (point non indexé) : 2,4 × 1,1 par point d'inflation "
                "cumulée, inflation commune (projet de loi de finances pour 2027, prix hors tabac : 1,7 % en 2027, 1,75 % en 2028 et en 2029) "
                f"appliquée en 2028, 2029 et 2030, soit +{_fr(_cum, 2)} % : ≈ −{_fr(_ix)} ; total ≈ −{_fr(24.0 + _ix)} Md€ ; borne haute : chiffre du camp pour "
                f"les +10 % (17) et une seule année d'indexation (1,7 % : −{_fr(2.64 * 1.7)}), soit −{_fr(17 + 2.64 * 1.7)} ; repères plus anciens : Montaigne "
                "2024 (20), OFCE 2024 (23), Cour des comptes 2022 (20,7)")
k.update(central=-round(24.0 + _ix, 1), low=-round(24.0 + _ix, 1), high=-round(17 + 2.64 * 1.7, 1))
assert (k['central'], k['high']) == (-38.0, -21.5), (k['central'], k['high'])
k['inputs'] = [IN_INF if i['label'] == "Prévisions d'inflation (IPCH)" else i for i in k['inputs']]
assert IN_INF in k['inputs']
# (4) Retailleau, revenu d'incitation à l'activité (fiche « travail ») : le barème écrit du candidat (avecretailleau.fr, mesure 03.03 : « Sans
#     activité ni revenu : 300 euros par mois, complétés par 250 euros dès quinze heures […] Dès la reprise d'un emploi, l'allocation devient un
#     complément diminué de 30 % du salaire. […] L'allocation s'annule au-delà de 1 833 euros ») prime sur la paraphrase de Public Sénat (« Il
#     réduit au passage l'allocation de 30 % »), comme au simulateur (S255). Le chiffrage d'une baisse uniforme de 30 % de la dépense (+5,5) ne
#     correspond pas à ce barème ; aucune base officielle ouverte ne donne la distribution des allocataires du RSA, de la prime d'activité et de
#     l'ASS par revenu d'activité et par foyer qui permettrait un calcul ascendant : non chiffrable, fourchette indicative en note, même règle que
#     les allocations uniques d'Attal et de Lisnard (même type). Textes du plan du 12/10 (fiches presse, PDF rouvert) : niveaux annuels de 2032
#     (colonne « Md€ 2032 ») repris dans les « claimed » et entrées d'avant cette lecture.
_RFP_S = "Fiches presse du camp (12/10/2026)"
m = M('retailleau', 'travail'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (5.5, 3.6, 7.4)
assert m['proposal'] == "RSA, prime d'activité et ASS fusionnés avec 15 h d'activité ; aides plafonnées à 70 % du SMIC."
m['proposal'] = ("RSA, prime d'activité et ASS fusionnés dans un revenu d'incitation à l'activité (300 € par mois, 550 € dès 15 heures d'activité, "
                 "puis complément diminué de 30 % du salaire, nul au-delà de 1 833 €) ; aides plafonnées à 70 % du SMIC.")
k.update(central=0, low=0, high=0, nc=True, method='nc',
         formula=("Non chiffrable : barème écrit du revenu d'incitation à l'activité (300 € par mois, 550 € dès 15 heures d'activité, complément "
                  "diminué de 30 % du salaire, nul au-delà de 1 833 €) sans distribution officielle ouverte des allocataires du RSA, de la prime "
                  "d'activité et de l'ASS par revenu d'activité et par foyer ; plafond à 70 % du SMIC : modalités non publiées ; même règle que les "
                  "allocations uniques d'Attal et de Lisnard"))
_i = [i for i in k['inputs'] if i['label'] == "Objectif du camp, chômage et prestations"]; assert len(_i) == 1
_i[0].update(value="30 Md€ par an en 2032 (fiche 8 : assurance chômage 14, compte social unique 10, impôt sur les sociétés 4, revenu d'incitation à l'activité 2)",
             source=_RFP_S + ", fiche 8", url=RFP)
_i = [i for i in k['inputs'] if i['label'] == "Allocation fusionnée"]; assert len(_i) == 1
_i[0]['label'] = "Allocation fusionnée (paraphrase de presse)"
assert k['note'].startswith("Plafond à 70 % du SMIC non compté")
k['note'] = ("Indicatif : jusqu'à +7,4 Md€ si la dépense de RSA, de prime d'activité et d'ASS (24,7 Md€) baissait de 30 % (+3,6 sur le seul RSA), "
             "lecture de Public Sénat (7/01/2026) qui ne correspond pas au barème écrit : les 30 % y sont un taux de dégressivité sur le salaire, pas "
             "une baisse uniforme (l'exemple du même article, de 1 486 à 1 153 € pour une mère seule, fait −22 %) ; le camp chiffre le revenu "
             "d'incitation à l'activité à 2 Md€ en 2032 (fiche 8 du plan). Le simulateur applique le barème écrit. " + k['note'].replace(
             "seule la part chiffrable indépendamment est comptée (assurance chômage : fiche à part) TF1", "seule la part chiffrable indépendamment est comptée (assurance chômage : fiche à part). TF1"))
MISS_ADD('retailleau', "revenu d'incitation à l'activité (barème écrit : 300 € par mois, 550 € dès 15 heures d'activité, complément diminué de 30 % "
         "du salaire, nul au-delà de 1 833 € ; 2 Md€ en 2032 selon le camp ; aucune distribution officielle ouverte des allocataires par revenu "
         "d'activité et par foyer) et plafond des aides à 70 % du SMIC (10 Md€ en 2032 selon le camp ; modalités non publiées)")
# claimed et textes du plan du 12/10 (niveaux annuels de 2032)
m = M('retailleau', 'fin_maprimerenov')
assert m['claimed'] == "Bloc d'≈23 Md€ cumulés, non isolé" and m['proposal'].endswith(", dans un bloc d'≈23 Md€ avec l'aide au développement et l'audiovisuel public.")
m['claimed'] = "2 Md€ par an en 2032 (plan du 12/10/2026, fiche 4)"; m['claimed_md'] = 2.0
m['proposal'] = "Supprimer MaPrimeRénov' (« Transition : MaPrimeRénov' » : 2 Md€ en 2032 dans le plan du 12/10/2026), avec un relais dont la forme n'est pas publiée."
k = m['claude']; k['inputs'].append({"label": "Ligne du plan (fiche 4)", "value": "« Transition : MaPrimeRénov' 2,0 » (Md€ 2032)", "source": _RFP_S + ", fiche 4", "url": RFP})
k['note'] = (k.get('note') or '') + (" Le même plan finance un « relais de MaPrimeRénov' » (fiche 14, avec la TVA sur les certificats : 3 Md€), compté "
             "dans la fiche « Baisses d'impôts des ménages » (−2,1) ; forme du relais non publiée.")
m = M('retailleau', 'energie'); assert m['claimed'] == "Inclus dans un bloc de ~23 Md€"
m['claimed'] = "4 Md€ par an en 2032 (« Énergies intermittentes subventionnées », plan du 12/10/2026, fiche 4)"
m = M('retailleau', 'ame'); assert m['claimed'] == "Inclus dans le volet immigration"
m['claimed'] = "0,7 Md€ par an en 2032 (« AME réduite aux soins essentiels et aux mineurs », plan du 12/10/2026, fiche 9)"
m = M('retailleau', 'menages'); assert m['claimed'] == "21 Md€ (plan du 12/10/2026, annuels ou cumulés non précisés)"
m['claimed'] = "21 Md€ par an en 2032 (plan du 12/10/2026, fiche 14)"
m = M('retailleau', 'transmission'); assert m['claimed'] == "Non chiffré"
m['claimed'] = "Non isolé : ligne « Familles et transmission d'entreprises » de 3 Md€ en 2032 (plan du 12/10/2026, fiche 14)"
k = M('retailleau', 'cee')['claude']; _a = "retirée de la fiche « Baisses d'impôts des ménages » (−18 → −17,1, total inchangé)"; assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, "retirée de la fiche « Baisses d'impôts des ménages » (ligne de 3 Md€ ramenée à 2,1 pour le relais de MaPrimeRénov')")
# seuil « zéro cotisation » : bornes sur les valeurs non arrondies (4,3 × 1,5 × 0,825 ; 4,3 × 0,5 × 0,8)
k = M('retailleau', 'seuil_zero_cotisation')['claude']; assert (k['low'], k['high']) == (-5.4, -1.8)
_a = "±50 %, nets de l'impôt récupéré (17,5 % et 20 %) : −5,4 et −1,8"; assert k['formula'].endswith(_a)
k['formula'] = k['formula'][:-len(_a)] + "±50 %, nets de l'impôt récupéré (17,5 % et 20 %) : 4,3 × 1,5 × 0,825 ≈ −5,3 et 4,3 × 0,5 × 0,8 ≈ −1,7"
k.update(low=-5.3, high=-1.7)
# plan IA : les deux montants cumulés convertis par la même règle (3,5/15)
k = M('retailleau', 'ia')['claude']; assert (k['central'], k['low'], k['high']) == (-2.9, -4.4, -1.5)
_a = "2 Md€ sur le quinquennat selon le camp, qui les dit autofinancées par l'arrivée de talents (effet de comportement non compté) → 0,4/an ; total ≈ −2,9"
assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, ("2 Md€ sur le quinquennat selon le camp, qui les dit autofinancées par l'arrivée de talents (effet de comportement non "
                                         "compté) → 3,5/15 en 2030 (même règle) ≈ 0,47 ; total ≈ −3,0"))
k.update(central=-3.0, low=-4.5, high=-1.5)
# (5) Zemmour, fraude sociale : la ligne 5 du plan repris par le candidat (budget2027.fr, relue le 24/11 : « Lutte contre la fraude sociale et
#     retrait des aides sociales pour les délinquants et criminels. 2 à 3 Md€ ») a un champ : la fraude sociale. Règle commune (leviers du CAE
#     selon le champ de la mesure, plafonnés au chiffre du camp), comme Retailleau pour le même champ (cotisations 0,36 + prestations hors
#     assurance maladie 0,25 + assurance maladie 0,23 = 0,84) et Le Pen (prestations) ; plafond : 70 % du bas de la fourchette du camp (1,4), non
#     atteint ; borne basse : moitié, comme les trois autres fiches. Retrait des aides des délinquants : aucune base officielle, non compté.
B27 = 'https://www.budget2027.fr/'; B27_S = "Plan budget2027.fr (S. Knafo, repris par É. Zemmour le 17/09/2026)"
_rf = M('retailleau', 'fraude'); _cae = [i for i in _rf['claude']['inputs'] if i['label'] == "Leviers de lutte contre la fraude"]; assert len(_cae) == 1
ADD('zemmour', {'id': 'fraude', 'theme': _rf['theme'], 'title': 'Lutte contre la fraude sociale',
  'proposal': "Lutter contre la fraude sociale et retirer les aides sociales aux délinquants et criminels.",
  'claimed': "2 à 3 Md€ (plan budget2027.fr, ligne 5)", 'claimed_md': 2.0,
  'estimates': [{"source": B27_S, "year": 2026, "value": "budget2027.fr, ligne 5 : « Lutte contre la fraude sociale et retrait des aides sociales pour les délinquants et criminels. 2 à 3 Md€ »", "low_md": 2.0, "high_md": 3.0, "url": B27},
                [e for e in M('le-pen', 'fraude')['estimates'] if e['source'] == "CAE (via La Grande Conversation)"][0]],
  'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': "Par la loi et des moyens de contrôle à bâtir ; rendement lié aux contrôles effectivement menés.",
  'claude': {'id': 'fraude', 'central': 0.84, 'low': 0.42, 'high': 0.84, 'method': 'mediane',
    'formula': ("Leviers du CAE dans le champ de la mesure (fraude sociale), même champ et même calcul que Retailleau : cotisations 0,36 + prestations "
                "hors assurance maladie 0,25 + assurance maladie 0,23 ≈ +0,84 Md€, sous le plafond du chiffre du camp (2 à 3 Md€ ; 70 % en 2030 : 1,4) ; "
                "borne basse : moitié, comme Le Pen, Mélenchon et Retailleau"),
    'inputs': _cae + [{"label": "Ligne 5 du plan", "value": "« Lutte contre la fraude sociale et retrait des aides sociales pour les délinquants et criminels. » 2 à 3 Md€", "source": B27_S, "url": B27}],
    'note': "Retrait des aides sociales aux délinquants et criminels : nombre de personnes concernées sans base officielle ouverte, non compté."}})
MISS('zemmour', "fraude 2 à 3 (champ non publié : leviers du CAE impossibles à rapporter à la mesure), ", "")
# (6) Aides réservées : une seule règle d'actualisation de l'étude de l'Institut Montaigne pour les quatre fiches (Le Pen, Lisnard, Retailleau,
#     Zemmour) : seule la part des étrangers est mise à jour, montants inchangés (règle déjà écrite chez Le Pen et appliquée chez Lisnard et
#     Retailleau) ; Zemmour : (1 465 + 1 894 + 2 216 + 1 184) × 8,2/7,6 = 7,29 (valeur centrale inchangée), borne haute × 9,1/7,6 = 8,1, borne
#     basse 2,6 × 8,2/7,8 = 2,7 (même variante que Le Pen et Retailleau). Sources : le site de campagne, qui énonce la mesure, en premier.
CIT_ZAI = "Réserver les aides sociales non-contributives, les allocations familiales et le logement social aux Français."
m = M('zemmour', 'aides'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (7.3, 2.6, 7.8)
k['formula'] = ("Montaigne 2022 actualisé avec la même règle que Le Pen, Lisnard et Retailleau (seule la part des étrangers est mise à jour, montants "
                "inchangés) : (RSA 1 465 + aides au logement 1 894 + allocations familiales 2 216 + ASPA 1 184) × 8,2/7,6 (part des étrangers 2023) "
                "= 7,29 → 7,3 Md€ ; borne haute avec la part provisoire 2025 (9,1 %) : × 9,1/7,6 = 8,1 ; borne basse : variante restreinte (Montaigne "
                "2024) 2,6 × 8,2/7,8 = 2,7, comme chez Le Pen et Retailleau")
k.update(central=7.3, low=2.7, high=8.1)
k['note'] = ("Reconfirmée le 17/09/2026 et sur le site de campagne ; comptée « si la révision passe ». Montants non actualisés (même règle pour les "
             "quatre fiches d'aides réservées ; allocataires en baisse : 5,6 M et 4,7 M selon la Cnaf ; montants unitaires revalorisés) ; part de "
             "2023 retenue car l'Insee signale une rupture de série en 2024. Le site et le plan disent « aux Français » (ressortissants de l'UE compris), "
             "plus large que la version chiffrée.")
m['estimates'].insert(0, {"source": PRIO_ZS, "year": 2026, "value": "« " + CIT_ZAI + " »", "low_md": None, "high_md": None, "url": PRIO_Z})
k['inputs'].insert(0, {"label": "Proposition (site de campagne)", "value": "« " + CIT_ZAI + " »", "source": PRIO_ZS, "url": PRIO_Z})
m = M('zemmour', 'ame'); CIT_ZAM = "Supprimer l'AME qui soigne les clandestins avec votre argent."
m['estimates'].insert(0, {"source": PRIO_ZS, "year": 2026, "value": "« " + CIT_ZAM + " »", "low_md": None, "high_md": None, "url": PRIO_Z})
m['claude']['inputs'].insert(0, {"label": "Proposition (site de campagne)", "value": "« " + CIT_ZAM + " »", "source": PRIO_ZS, "url": PRIO_Z})
# (7) Zemmour, Ademe : aides déjà accordées à payer = contrats en cours, « sous conditions » (règle des verdicts ; même lecture que les
#     renouvelables, contrats signés maintenus, et l'Anah, dossiers engagés) ; voie juridique en tête de l'obstacle.
V('zemmour', 'ademe', 'faisable', 'sous_conditions', "Par la loi ; aides déjà accordées à payer (2,9 Md€ d'engagements fin 2023, surtout des restes à payer).")
# (8) Simulateur et textes (paramètres publiés les plus récents ; aucune mesure non reconfirmée présentée comme proposition)
s = C['zemmour']['sim']; assert s['etr'] == {'af': 'hors', 'minima': 'hors', 'apl': 'hors'}
s['etr'] = {'af': 'fr', 'minima': 'fr', 'apl': 'fr'}
assert s['etrangers'].startswith("Hors UE : perte des aides non contributives,")
s['etrangers'] = s['etrangers'].replace("Hors UE : perte des aides non contributives,", "Étrangers, Européens compris : perte des aides non contributives (réservées « aux Français », site de campagne) ; hors UE :")
assert s['accise_carburant']['note'].count("(site du candidat ; unité non écrite, lue par litre et TVA comprise)") == 1
s['accise_carburant']['note'] = s['accise_carburant']['note'].replace("(site du candidat ; unité non écrite, lue par litre et TVA comprise)", "(« 40 centimes par litre », JDD, 15/11/2026 ; lue TVA comprise)")
s = C['retailleau']['sim']; assert s['etr'] == {'af': 'lt5w', 'minima': 'lt5w', 'apl': 'lt5w'}
s['etr']['aspa'] = 'aucune'
assert s['etrangers'] == "Revenu familial, aides familiales et hébergement d'urgence soumis à 5 ans de résidence et d'activité."
s['etrangers'] = ("Allocations familiales, aides au logement, RSA et prime d'activité après 5 ans de séjour régulier et de travail, revenu familial "
                  "soumis à la même condition ; minimum vieillesse : dix ans de titre de séjour déjà exigés hors UE, maintenus ; hébergement "
                  "d'urgence fermé aux étrangers en situation irrégulière (livret « Reprendre le contrôle de l'immigration », 12/11/2026).")
_a = "Fin de MaPrimeRénov' : plus d'aide de l'État pour isoler un logement ou changer de chauffage."; assert s['tous'].count(_a) == 1
s['tous'] = [("MaPrimeRénov' supprimée, remplacée par un relais dont la forme n'est pas publiée : non calculé ici." if x == _a else x) for x in s['tous']]
s = C['le-pen']['sim']; _a = " ; petites retraites revalorisées ;"; assert s['retraites_actuels'].count(_a) == 1
s['retraites_actuels'] = s['retraites_actuels'].replace(_a, " ;")
k = M('le-pen', 'ticpe')['claude']; _a = " Dans le simulateur : baisse par litre de 6,33 c€ HT sur le gazole, 3,22 c€ HT sur l'essence, 4,50 c€ HT sur le fioul, TVA en plus."
assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, " Dans le simulateur : baisse par litre de 6,33 c€ HT sur le gazole et de 3,22 c€ HT sur l'essence, TVA en plus (fioul domestique : non calculé ici, le simulateur ne demande pas la consommation de fioul).")
s = C['melenchon']['sim']; _a = "Pensions indexées sur les salaires ;"; assert s['retraites_actuels'].startswith(_a)
s['retraites_actuels'] = s['retraites_actuels'].replace(_a, "Pensions indexées sur l'inflation (note du 14/10/2026 : « l'inflation, sur laquelle nous indexerons toutes les pensions ») ;")
MISS('melenchon', "indexation des pensions sur les salaires, ", "")
s = C['glucksmann']['sim']['retraite']
assert s['carriere_longue'] == "Départ plus tôt, jusqu'à 60 ans, pour les carrières hachées et métiers pénibles ; plus tard pour les cadres."
s['carriere_longue'] = "Départ plus tôt pour les métiers les plus pénibles, plus tard pour ceux qui le peuvent (17/11/2026) : paramètres non publiés."
assert s['regle'] == "Abrogation de la réforme 2023, retour à 62 ans, modulé selon l'espérance de vie en bonne santé."
s['regle'] = "Abrogation de la réforme 2023, âge de référence à 62 ans (17/11/2026)."
s = C['glucksmann']['sim']
assert s['etrangers'] == "Régularisation des travailleurs sans papiers ; abrogation de la loi immigration 2024 ; vote aux élections locales pour les non-Européens."
s['etrangers'] = ("Régularisation d'environ 300 000 travailleurs sans papiers (28/10/2026) ; abrogation de la loi immigration de 2024 et vote aux "
                  "élections locales pour les non-Européens (2025, non reconfirmés).")
s = C['lisnard']['sim']; assert s['jeunes'] == "Âge limite de l'apprentissage abaissé."; del s['jeunes']
s = C['philippe']['sim']; assert s['cfe_suppr'] is True
del s['cfe_suppr']; del s['cfe_note']
assert s['independants'].startswith("Suppression des impôts de production (dont la CFE) contre 50 Md€ d'aides aux entreprises en moins ;")
s['independants'] = s['independants'].replace("Suppression des impôts de production (dont la CFE) contre 50 Md€ d'aides aux entreprises en moins ;",
    "50 Md€ d'impôts de production en moins contre 50 Md€ d'aides aux entreprises en moins (site de campagne, 18/11/2026 : impôts supprimés non nommés, effet sur la CFE non calculé ici) ;")
# (9) Le Pen, immigration : un seul millésime du tableau Insee (06/07/2026) pour les deux années
m = M('le-pen', 'immigration'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (8.3, 1.9, 14.3)
_a = "prestations familiales 3,8 × 13,7 % (naissances de deux parents étrangers, 2025) / 11,7 % (2022) = 4,4"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, ("prestations familiales 3,8 × 13,66 % (naissances de deux parents étrangers, 2025 : 87 936 / 643 905) / 11,55 % (2022, "
                                        "même tableau : 83 820 / 725 997) = 4,5")).replace("asile 1,2 → 8,3 Md€", "asile 1,2 → 8,4 Md€")
assert "8,4 Md€" in k['formula']; k['central'] = 8.4
# (10) Philippe : immigration (site de campagne en première source) ; armées (service militaire volontaire non reconfirmé, S374)
PHIM = 'https://www.edouardphilippe.fr/programme/immigration'; PHIM_S = "Site de campagne d'Édouard Philippe, programme « Immigration » (mis à jour le 18/11/2026)"
CIT_PHIM = ("Diviser l’immigration légale par deux, pour la ramener au niveau d’il y a 15 ans. » ; « Un moratoire sur le regroupement familial. » ; « La "
            "dénonciation de l’accord franco-algérien de 1968. » ; « … de suspendre le regroupement familial pendant le quinquennat et de choisir l’immigration de travail par des quotas.")
m = M('philippe', 'immigration')
_a = "regroupement familial restreint (moratoire annoncé le 8/10)"; assert m['proposal'].count(_a) == 1
m['proposal'] = m['proposal'].replace(_a, "moratoire sur le regroupement familial pendant tout le quinquennat (site, 18/11/2026), quotas pour l'immigration de travail")
m['estimates'].insert(0, {"source": PHIM_S, "year": 2026, "value": "« " + CIT_PHIM + " »", "low_md": None, "high_md": None, "url": PHIM})
m['claude']['inputs'].insert(0, {"label": "Proposition (18/11/2026)", "value": "« " + CIT_PHIM + " »", "source": PHIM_S, "url": PHIM})
m['claude']['note'] = (m['claude'].get('note') or '') + " Cible « largement inférieure à 200 000 » titres par an et protocole CEDH : entretien au Point (27/10/2026), absents de la page du programme."
CIT_PHRES = "Il veut aussi porter le nombre de réservistes de 45 000 à 250 000."
m = M('philippe', 'armees'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-0.8, -1.2, -0.5)
m['title'] = "Réservistes"; m['proposal'] = "Porter les réservistes de 45 000 à 250 000 (nouvelle loi de programmation militaire)."
m['estimates'].insert(0, {"source": PHDE_S, "year": 2026, "value": "« " + CIT_PHRES + " »", "low_md": None, "high_md": None, "url": PHDE})
k['inputs'].insert(0, {"label": "Proposition (18/11/2026)", "value": "« " + CIT_PHRES + " »", "source": PHDE_S, "url": PHDE})
k['formula'] = ("Échéance non publiée : fin du quinquennat supposée, 70 % du plan en 2030 (règle commune). Réservistes : 45 000 + 70 % × 205 000 = "
                "188 500 en 2030, contre 80 000 prévus par la LPM 2024-2030, soit +108 500 × 5 000 € (LPM : 200 M€ pour 40 000 réservistes à 37 jours) "
                "≈ −0,54 Md€ ; borne basse : plan complet dès 2030 (+170 000 × 5 000 € ≈ −0,85) ; borne haute : valeur centrale")
k.update(central=-0.54, low=-0.85, high=-0.54)
k['note'] = ("Service militaire volontaire porté de 3 000 à 50 000 places par an (page « Défense » du 12/11/2026) : absent de la page mise à jour le "
             "18/11, qui le remplace par le service national obligatoire et universel (fiche à part, non chiffrable) ; non reconfirmé, non compté "
             "(règle des mesures non reconfirmées, jugée mesure par mesure). Échéance non publiée : règle commune par défaut (fin du quinquennat, 70 % en 2030).")
# (11) Mélenchon, niches : source des niches citées en octobre (LCP, 14/10/2026)
LCPNI = 'https://lcp.fr/actualites/contre-budget-lfi-propose-1064-milliards-d-euros-de-recettes-supplementaires-et-817'
M('melenchon', 'niches')['estimates'].append({"source": "LCP, contre-budget de LFI (14/10/2026)", "year": 2026,
    "value": "« La France insoumise propose aussi de raboter les principales niches fiscales » : crédit d'impôt recherche, pacte Dutreil et crédit d'impôt pour l'emploi à domicile (« Cisap »), « ce qui pourrait rapporter, selon les chiffres présentés, 22 milliards d'euros. »",
    "low_md": None, "high_md": None, "url": LCPNI})
# (12) Aide au développement (Mélenchon, Glucksmann) : point de départ = APD 2025 de l'OCDE (0,42 % du RNB, données préliminaires,
#     Development Co-operation Profiles, France ; PDF rouvert le 24/11, déjà source du constat du quiz de Zemmour) au lieu de 2023 (0,50 %) ;
#     règle des objectifs en niveau (écart en 2030 avec le droit en vigueur, part constante, 70 % sans date) ; verdict « faisable » pour les
#     deux (décision S223 : une échéance non publiée ne change pas le verdict).
OECD_APD = 'https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/06/development-co-operation-profiles_02ffa45c/france_c200dc7f/b991b2e4-en.pdf'
IN_APD = {"label": "APD 2025 (données préliminaires)", "value": "« France provided USD 14.5 billion (preliminary data) of ODA in 2025 (USD 13.8 billion in constant terms), representing 0.42% of GNI » (−10,9 % en volume sur un an)",
          "source": "OCDE, Development Co-operation Profiles, France", "url": OECD_APD}
for cid in ('melenchon', 'glucksmann'):
    m = M(cid, 'aide_developpement'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-4.5, -6.3, -4.5), cid
    k['inputs'] = [IN_APD] + [i for i in k['inputs'] if not i['label'].startswith("APD 2023")] + [i for i in k['inputs'] if i['label'].startswith("APD 2023")]
    k.update(central=-6.2, low=-8.9, high=-4.5)
    _f = ("APD 2025 = 0,42 % du RNB (OCDE, données préliminaires) ; droit en vigueur : aucune trajectoire programmée après 2022 (la loi de 2021 "
          "visait 0,7 % « en 2025 », sans crédits au-delà de 2022) → part constante ; écart 0,28 point ; sans date → 70 % en 2030 : 0,196 point × "
          "≈ 3 187 Md€ (RNB ≈ PIB) ≈ −6,2 ; borne basse : objectif atteint en entier en 2030 (0,28 point : −8,9) ; borne haute : APD revenue à son "
          "niveau de 2023 (0,50 %, 14,2 Md€), écart 0,20 point à 70 % : −4,5")
    k['formula'] = _f if cid == 'melenchon' else "Indicatif, hors total, même calcul que Mélenchon : " + _f[0].lower() + _f[1:]
    if cid == 'glucksmann': V(cid, 'aide_developpement', 'sous_conditions', 'faisable', "Par la loi de finances ; échéance non publiée ; " + FNP + ".")
assert M('melenchon', 'aide_developpement')['verdict'] == 'faisable'
# (13) Plans de postes, borne basse (règle commune : un départ à la retraite sur trois non remplacé sur 3,5 ans dans les secteurs visés) :
#     Philippe (« fonctions de bureau ») et Lisnard (« fonctions administratives et de support ») : part des agents hors secteurs épargnés
#     faute de part publiée des secteurs visés, la même que Zemmour (62,7 %) ; Attal : obstacle sur les sorties, même forme que les autres.
for cid, mid, c in (('philippe', 'fonction', "+5,2"), ('lisnard', 'fonction', "+5,2")):
    k = M(cid, mid)['claude']; assert k['low'] == 5.2, cid
    _a = "basse, un départ à la retraite sur trois non remplacé (144 000 par an, DGAFP 2025) sur 3,5 ans" + (" : 168 000 postes × 30,8 k€ ≈ +5,2" if cid == 'philippe' else " ≈ +5,2")
    assert k['formula'].count(_a) == 1, (cid, _a)
    k['formula'] = k['formula'].replace(_a, ("basse, un départ à la retraite sur trois non remplacé (144 000 par an, DGAFP 2025) sur 3,5 ans, rapporté aux agents "
        "hors secteurs épargnés faute de part publiée des secteurs visés (même part que Zemmour : (5,9 − 2,2)/5,9 ≈ 62,7 %) : 168 000 × 62,7 % ≈ "
        "105 400 postes × 30,8 k€ ≈ +3,2"))
    k['low'] = 3.2
    m = M(cid, mid); _a = "(dont ≈ 720 000 départs à la retraite ; DGAFP) ;"; assert m['obstacle'].count(_a) == 1, cid
    m['obstacle'] = m['obstacle'].replace(_a, "(dont ≈ 720 000 départs à la retraite ; DGAFP), dont environ 37 % dans les secteurs épargnés (enseignants, soignants, policiers et militaires : 2,2 millions d'agents sur 5,9) ;")
m = M('attal', 'fonctionnaires')
assert m['obstacle'] == ("Non-remplacement de départs et départs volontaires indemnisés, sans licenciement possible : 100 000 postes sur ≈ 2,8 millions d'agents "
                         "de l'État hors ministères épargnés et des collectivités ; collectivités et hôpitaux hors du contrôle direct de l'État."), m['obstacle']
m['obstacle'] = ("Non-remplacement de départs et départs volontaires indemnisés, sans licenciement possible : 100 000 postes en 5 ans ; sorties de la "
                 "fonction publique civile ≈ 2,4 millions en 5 ans (dont ≈ 720 000 départs à la retraite ; DGAFP), dont environ 48 % dans l'État hors "
                 "ministères épargnés et les collectivités ; collectivités hors du contrôle direct de l'État.")
# (14) Mélenchon : chiffrages indépendants oubliés (règle « médiane des chiffrages crédibles ») et double compte du SMIC
IM24G = 'https://www.institutmontaigne.org/legislatives-2024/nouveau-front-populaire/proposer-la-gratuite-integrale-a-lecole-cantine-scolaire-fournitures-transports-activites-periscolaires'
m = M('melenchon', 'cantine'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-7.2, -10.0, -6.9)
k['formula'] = ("Règle des dépenses : médiane des chiffrages indépendants de la même mesure, sur le champ de l'enseignement public : Institut Montaigne "
                "(2022, programme de 2022 du candidat) 7,2 Md€ (fournitures 0,67 ; manuels 0,07 ; cantine 3,86 ; transport 0,33 ; périscolaire 2,24) et "
                "Institut Montaigne (2024, programme du Nouveau Front populaire) 11,8 Md€ (« estimation basse », enseignement public seul) → médiane "
                "≈ −9,5 Md€ ; bornes : −11,8 et −7,2 ; chiffre du camp hors médiane : « une dizaine de milliards » (groupe LFI, 1/09/2026, cantine comprise)")
k.update(central=-9.5, low=-11.8, high=-7.2)
k['note'] = k['note'].replace("Base 2022, non projetée.", "Bases 2022 et 2023 (dépenses des familles), non projetées.")
k['inputs'].insert(1, {"label": "Gratuité intégrale à l'école (2024)", "value": "« Nous aboutissons à un coût de 13 Md€ » : 11,8 Md€ pour l'enseignement public seul (83 % des élèves, estimation basse), 14,3 Md€ avec le privé sous contrat (estimation haute)", "source": "Institut Montaigne (2024)", "url": IM24G})
m['estimates'].append({"source": "Institut Montaigne (2024)", "year": 2024, "value": "Gratuité intégrale (cantine, fournitures, transports, périscolaire) : 13 Md€ (médiane) ; 11,8 Md€ pour le seul public ; 14,3 Md€ avec le privé sous contrat", "low_md": -14.3, "high_md": -11.8, "url": IM24G})
IM22PE = 'https://www.institutmontaigne.org/presidentielle-2022/jean-luc-melenchon/creer-un-service-public-de-la-petite-enfance-et-ouvrir-500-000-places-en-creche/'
m = M('melenchon', 'petite_enfance'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-5.2, -10.2, -3.9)
k['formula'] = ("Règle des dépenses : chiffrage indépendant de la même mesure, Institut Montaigne (présidentielle 2022, même candidat, 500 000 places) : "
                "coût public de fonctionnement en 5e année, plan complet, avec participation des familles (part publique ≈ 56 %), 4,3 Md€ ; plan "
                "progressif sans date → 70 % en 2030 : 3,0 ; + gratuité des crèches publiques existantes, hors du champ de l'étude : participations des "
                "familles aux crèches financées par la prestation de service unique 1,252 Md€ (2022) × 55 % des places gérées par les collectivités "
                "(2024) ≈ 0,69, en entier en 2030 ; total ≈ −3,7 Md€ (montants non projetés). Borne basse avec la construction, comme les places de "
                "prison : investissement de l'étude (17,5 Md€ sur le quinquennat, 3,5 par an) → −7,2 ; borne haute : coût net des économies sur le "
                "complément de libre choix du mode de garde chiffrées par l'étude (2,06 Md€ en 5e année, 70 %) + 0,69 → −2,1. Contrôle ascendant "
                "(500 000 places × 13 000 € de coût public annuel d'une place, Cour des comptes 2024, 70 %) : 4,55, au-dessus de l'étude")
k.update(central=-3.7, low=-7.2, high=-2.1)
_a = "Aucun chiffrage indépendant publié."; assert k['note'].endswith(_a)
k['note'] = k['note'][:-len(_a)] + ("Chiffrage indépendant : Institut Montaigne (2022), 28,5 Md€ sur le quinquennat (17 à 40), dont 17,5 d'investissement et 11 de "
             "fonctionnement ; 7,7 Md€ par an en 5e année avec la gratuité totale des places nouvelles (non retenue : le programme de 2026 garantit "
             "la gratuité des crèches publiques, part des 500 000 places non publiée).")
k['inputs'].insert(2, {"label": "Chiffrage de la même mesure (2022)", "value": "Coût annuel en année 5 : 4,3 Md€ avec participation des familles (part publique ≈ 56 %), 2,06 Md€ après économies sur le CMG, 7,7 Md€ en gratuité totale ; 28,5 Md€ sur 5 ans (investissement 17,5, fonctionnement 11)", "source": "Institut Montaigne (présidentielle 2022)", "url": IM22PE})
m['estimates'].append({"source": "Institut Montaigne (présidentielle 2022)", "year": 2022, "value": "500 000 places en crèche : 28,5 Md€ sur le quinquennat (17 à 40) ; 4,3 Md€ par an en 5e année (part publique ≈ 56 %), 7,7 Md€ en gratuité totale", "low_md": -7.7, "high_md": -2.1, "url": IM22PE})
IM22CL = 'https://www.institutmontaigne.org/presidentielle-2022/jean-luc-melenchon/reduire-les-effectifs-a-19-eleves-par-classe'
CIT_19 = "Réduire partout les effectifs sous la moyenne européenne de 19 élèves par classe, priorité aux maternelles et aux réseaux d'éducation prioritaire (REP)"
LVFUT2 = 'https://melenchon2027.fr/programme/livre/le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre2'
ADD('melenchon', {'id': 'classes19', 'theme': 'social', 'title': '19 élèves par classe',
  'proposal': "Réduire les effectifs à 19 élèves par classe au plus (moyenne européenne) en un mandat, priorité aux maternelles et à l'éducation prioritaire.",
  'claimed': 'Non chiffré en 2026 ; 10 000 enseignants pour la première année (note LFI du 14/10/2026)', 'claimed_md': None,
  'estimates': [{"source": "La France insoumise, « L'Avenir en commun », programme publié le 6/11/2026", "year": 2026, "value": "« " + CIT_19 + " »", "low_md": None, "high_md": None, "url": LVFUT2},
                {"source": "Institut Montaigne (présidentielle 2022)", "year": 2022, "value": "Réduire les effectifs à 19 élèves par classe : 6,8 Md€ à l'horizon 2027 (4,6 à 11) ; 49 228 classes à créer dans le premier degré", "low_md": -11.0, "high_md": -4.6, "url": IM22CL}],
  'consensus': 'isolé', 'verdict': 'sous_conditions', 'obstacle': "Capacités d'accueil (classes) et recrutements d'enseignants à bâtir ; " + FNP + ".",
  'claude': {'id': 'classes19', 'central': -4.8, 'low': -6.8, 'high': -3.2, 'method': 'mediane',
    'formula': ("Règle des dépenses : chiffrage indépendant de la même mesure, Institut Montaigne (présidentielle 2022, même candidat) : 6,8 Md€ par an "
                "une fois l'objectif atteint (4,6 à 11) ; objectif « en un mandat », sans calendrier : 70 % en 2030 (règle des plans de recrutement et des "
                "objectifs de fin de mandat) ≈ −4,8 ; borne basse : objectif atteint en entier en 2030 (−6,8) ; borne haute : bas de la fourchette de "
                "l'étude, 70 % (−3,2)"),
    'inputs': [{"label": "Proposition (6/11/2026)", "value": "« " + CIT_19 + " »", "source": "La France insoumise, « L'Avenir en commun », programme publié le 6/11/2026", "url": LVFUT2},
               {"label": "Chiffrage de la même mesure (2022)", "value": "6,8 Md€ à l'horizon 2027 (4,6 à 11) ; plus de 49 000 classes dans le premier degré et plus de 72 000 dans le second", "source": "Institut Montaigne (présidentielle 2022)", "url": IM22CL}],
    'note': ("Les 10 000 enseignants de la note du 14/10/2026 (« pour l'année prochaine ») sont la première marche de cet objectif : compris ici, ils "
             "ne sont plus listés à part. Montant de 2022, non projeté (même règle que la gratuité de l'école).")}})
_t = C['melenchon']['claude_total']; _a = "10 000 enseignants (règle des recrutements publics : 10 000 × 61,6 k€ = 0,62 Md€, 70 % en 2030 : 0,4 Md€, sous 1 Md€), "
assert _nb(_t['missing']).count(_a) == 1; _t['missing'] = _nb(_t['missing']).replace(_a, "")
# SMIC : l'étude de l'Institut Montaigne compte la masse salariale publique (−3,7 Md€ pour +13,2 %) ; le point d'indice relevé de 10 % est compté à
# part : règle du plancher (traitement d'un agent = le plus élevé des deux, jamais la somme, comme au simulateur) : la part des agents couverte par
# les +10 % du point est retirée de la fiche SMIC (3,7 × 15,0/13,2 = 4,2, dont 10/15 couverts par le point : 2,8).
m = M('melenchon', 'smic'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-21.6, -23.9, -19.4)
k['formula'] += (" ; dont masse salariale publique 3,7 × 15,0/13,2 ≈ 4,2 (agents au SMIC ou juste au-dessus, tableau de l'étude), déjà couverte aux "
                 "deux tiers par les +10 % du point d'indice comptés dans leur propre fiche (règle du plancher : traitement d'un agent = le plus élevé "
                 "du SMIC relevé et du traitement relevé par le point, jamais la somme) : 4,2 × 10/15 ≈ 2,8 retirés → −18,8 ; bornes décalées d'autant")
k.update(central=-18.8, low=-21.1, high=-16.6)
k['inputs'][0] = dict(k['inputs'][0], value="19 Md€ pour +13,2 % de brut : allègements généraux −21,5 ; « Masse salariale du secteur public » −3,7 ; prélèvements obligatoires +6 (« Bilan coût administrations publiques »)")
# (15) Mélenchon, AAH : montant maximal en vigueur (valeur commune 1 041,59 € depuis le 1/04/2026) ; dépense du PAP 2026 (PAP 2027 du programme 157
#      non ouvert le 24/11 : registre)
m = M('melenchon', 'aah'); k = m['claude']; assert (k['central'], k['high']) == (-9.5, -6.3)
k['formula'] = ("Dépense d'AAH (projet de loi de finances pour 2026) : 14 681 M€ ; montant maximal en vigueur 1 041,59 € (valeur commune, depuis le "
                "1/04/2026) ; porté à 1 700 € (SMIC net du programme), +63,2 % : 14,681 × 0,632 ≈ −9,3 Md€ ; borne haute au SMIC net actuel "
                "(1 477,93 €, +41,9 %) : −6,1")
k.update(central=-9.3, low=-9.3, high=-6.1)
# (16) Mélenchon, annulation de la dette détenue par l'Eurosystème : borne haute tirée de dettedelafrance.fr (site faible) retirée, comme
#      francebudget.fr chez Le Pen ; aucune source reconnue ne chiffre un gain (iFRAP : aucun gain réel) : bornes 0 et 0, chiffrée à 0 (pas
#      « non chiffrable »).
m = M('melenchon', 'dette'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (0, 0, 15)
k.update(high=0, zero=True, formula="Les intérêts versés à l'Eurosystème reviennent déjà à l'État (iFRAP : aucun gain réel) : effet net ≈ 0 ; bornes 0 et 0")
k['inputs'] = [i for i in k['inputs'] if 'dettedelafrance' not in i['url']]
k['note'] = "Hausse des taux possible non chiffrée. Le site dettedelafrance.fr (12 à 15 Md€ d'intérêts évités) ne sert plus de borne (site faible), comme francebudget.fr chez Le Pen."
# (17) Glucksmann : CSG progressive (fiche « héritages ») : barème du 4/11/2026, baisse dégressive selon le seul salaire, dispositif proche de ceux
#      censurés en 2000 (décision n° 2000-437 DC, cons. 9 : la réduction de CSG « ne tient compte ni des revenus du contribuable autres que ceux
#      tirés d'une activité » ni des charges de famille, « disparité manifeste contraire à l'article 13 »), 2014 et 2015 : règle de la décision
#      S167 (argument gardé pour une baisse dégressive) et des verdicts (« censure probable : décisions sur des dispositifs proches ») : « très
#      difficile ». Aucune autre baisse de CSG dégressive chez les 8 (Lisnard, Zemmour : baisses uniformes ; Attal : suppression du taux sur les
#      salaires, même taux pour tous).
CC2000 = 'https://www.conseil-constitutionnel.fr/decision/2000/2000437DC.htm'
m = M('glucksmann', 'heritages'); k = m['claude']
V('glucksmann', 'heritages', 'faisable', 'tres_difficile',
  ("CSG progressive : baisse dégressive selon le seul salaire, proche des dispositifs censurés en 2000 (décision n° 2000-437 DC : « disparité "
   "manifeste », faute de tenir compte des autres revenus et des charges de famille), 2014 et 2015 ; taxe sur les héritages : par la loi de finances, "
   "taux et assiette (pacte Dutreil, assurance-vie) non publiés ; rendement dépendant des comportements (départs, optimisation)."))
k['inputs'].append({"label": "Baisse dégressive de CSG censurée (2000)", "value": "la réduction de CSG « ne tient compte ni des revenus du contribuable autres que ceux tirés d'une activité, ni des revenus des autres membres du foyer, ni des personnes à charge au sein de celui-ci » : « disparité manifeste contraire à l'article 13 de la Déclaration de 1789 » (cons. 9)", "source": "Conseil constitutionnel, décision n° 2000-437 DC du 19/12/2000", "url": CC2000})
for f in ('formula', 'note'):
    if k.get(f): k[f] = k[f].replace("la part non déductible restant à 2,8 % dans toutes les tranches, toute la baisse porte sur la CSG déductible",
                                     "la part non déductible (2,4 points en droit actuel ; 2,8 selon le simulateur de la campagne, qui écrit 6,4 points déductibles) restant inchangée, toute la baisse porte sur la CSG déductible")
assert "2,8 % dans toutes les tranches" not in k['formula']
# (18) Glucksmann, défense européenne : seule source, le projet « Acte I » de 2025 ; aucune reconfirmation de 2026 trouvée (site, livret du 9/11,
#      entretiens ; Public Sénat du 24/08/2026 sur ses propositions n'en parle pas ; newsletter du candidat du 31/03/2025) : « à confirmer », hors
#      total, comme l'aide au développement tirée du même document. Obstacles européens : même forme que les autres candidats, sans nom de pays.
m = M('glucksmann', 'defense'); m['a_confirmer'] = True
m['obstacle'] = "Emprunt commun : décision du Conseil de l'UE à l'unanimité et ratification par les États membres (décision relative aux ressources propres)."
m['claude']['note'] = ("Projet « Acte I » de Place publique (2025) non repris en 2026 (site, livret du 9/11/2026, entretiens) : hors total, comme l'aide au "
                       "développement tirée du même document. Durée de remboursement supposée (10 à 20 ans) ; part française de 17,5 % : ordre de grandeur de "
                       "la part de la France dans le budget de l'UE, à sourcer si la mesure est reconfirmée.")
OB('glucksmann', 'industrie', "Politique commerciale de compétence de l'UE (majorité qualifiée au Conseil) ; règles de l'OMC sur les marchés publics.")
# (19) Glucksmann : textes (en-tête, service civique, chèque énergie, retraites)
t = C['glucksmann']['total']; assert t['claimed'].startswith("aucun chiffrage global ; 15 Md€ d'héritages redistribués")
t['claimed'] = ("200 Md€ d'investissement public sur le quinquennat, financés en partie par une contribution exceptionnelle de 50 Md€ (une seule année) ; "
                "« stabilisation de la dette à l'horizon 2032 » ; 15 Md€ d'héritages redistribués (livret du 9/11/2026)")
PSG24 = 'https://www.publicsenat.fr/actualites/politique/fiscalite-ecole-immigration-ce-que-propose-raphael-glucksmann'
CIT_GSC = "Tous les jeunes Français et toutes les jeunes Françaises consacreront dix mois de leur vie à la nation."
m = M('glucksmann', 'service_civique'); k = m['claude']
m['estimates'] = [{"source": "Public Sénat, propositions de R. Glucksmann (24/08/2026)", "year": 2026, "value": "« " + CIT_GSC + " » (livre du candidat)", "low_md": None, "high_md": None, "url": PSG24}] + [e for e in m['estimates'] if not e['source'].startswith("Calcul")]
k['inputs'].insert(0, {"label": "Proposition (24/08/2026)", "value": "« " + CIT_GSC + " »", "source": "Public Sénat, propositions de R. Glucksmann (24/08/2026)", "url": PSG24})
k['formula'] += " ; borne basse : + 5 Md€ d'accueil collectif (haut de la fourchette du SNU généralisé, Cour des comptes) → −9,8 ; borne haute : indemnité seule (504,98 €) ≈ −4,0"
m = M('glucksmann', 'cheque_energie'); assert m['claimed'] == "≈ 4 Md€ (candidat, BFMTV, 19/09/2026)"
m['claimed'] = "≈ 4 Md€ par an pour la version de septembre (chèque triplé, candidat, BFMTV, 19/09/2026) ; versement unique de 5,0 Md€ au calcul des paramètres du livret du 9/11/2026"
k = M('glucksmann', 'retraites')['claude']; assert (k['low'], k['high']) == (-12.3, -8.6)
# (20) Retour à 62 ans (Le Pen, Mélenchon, Glucksmann) : même fourchette de la composante commune, tirée des trois chiffrages de la valeur commune
#      pour 2030 (11,8 à 14,1, moins 1,8) : −12,3 à −10,0 (le 10,4 de la Cour des comptes, chiffre de 2035, ne sert plus) ; suspension (1,8 Md€)
#      sourcée par le COR (rapport annuel 2026, synthèse) dans toutes les fiches qui l'utilisent.
COR26 = 'https://www.cor-retraites.fr/sites/default/files/2026-06/Synth%C3%A8se_RA_2026.pdf'
IN_SUSP = {"label": "Coût de la suspension de la réforme de 2023 (valeur commune)", "value": "« coût de 1,8 milliard d'euros en moyenne en année pleine jusqu'en 2032 »", "source": "COR, rapport annuel de juin 2026, synthèse", "url": COR26}
k.update(low=-12.3, high=-10.0)
k['formula'] += " ; bornes : chiffrages de la valeur commune pour 2030 moins 1,8 : 14,1 − 1,8 = −12,3 et 11,8 − 1,8 = −10,0 (même fourchette de la composante chez Le Pen et Mélenchon)"
k['note'] = k['note'].replace("Départs anticipés pour pénibilité non chiffrés Le Grand enjeu", "Départs anticipés pour pénibilité non chiffrés. Le Grand enjeu")
for cid in ('le-pen', 'melenchon'):
    k = M(cid, 'retraites')['claude']; assert k['high'] == -11.8, cid
    k['high'] = -10.0
    k['formula'] += " ; borne haute de la composante « 62 ans » : 11,8 − 1,8 = 10,0 (bas des chiffrages de la valeur commune, même fourchette chez Le Pen, Mélenchon et Glucksmann)"
for c0 in D['candidates']:
    for m0 in c0['measures']:
        if m0['id'] == 'retraites' and m0.get('claude'):
            k0 = m0['claude']; _t0 = (k0.get('formula') or '') + (k0.get('note') or '')
            if 'suspension' in _t0:
                k0['inputs'] = [i for i in k0.get('inputs', []) if 'uspension' not in i['label']] + [IN_SUSP]
# (21) Valeurs communes : taxe Zucman = médiane réelle des chiffrages cités (1,25 ; 5 ; 5,5 ; 20 → 5,25) ; poste public : source primaire
ZU2 = "Taxe Zucman : valeur commune +5,25 Md€ (médiane des chiffrages cités : 20 selon Zucman, 5 et 5,5 selon les critiques, 1,25 si IS imputé)"
k = M('glucksmann', 'zucman')['claude']; assert k['formula'] == ZU; k.update(formula=ZU2, central=5.25)
k = M('melenchon', 'fiscalite')['claude']; assert k['formula'] == "ISF climatique 4 + Zucman 5 (valeur commune) + héritages 9 + fin de la flat tax 3,4 = +21,4 Md€"
k.update(formula="ISF climatique 4 + Zucman 5,25 (valeur commune, médiane des chiffrages cités) + héritages 9 + fin de la flat tax 3,4 = +21,65 Md€", central=21.65)
CCMS = 'https://www.ccomptes.fr/sites/default/files/2026-09/20260921-note-structurelle-Masse-salariale_0.pdf'
IN_POST2 = {"label": "Masse salariale et effectifs publics", "value": ("362,1 Md€ : « la masse salariale brute des administrations publiques » en 2024 (244,6 Md€ de salaires et "
            "traitements bruts et 117,6 Md€ de cotisations employeurs) ; 5,88 millions d'agents de la fonction publique au 31/12/2024 (personnes physiques, hors contrats aidés)"),
            "source": "Cour des comptes, note sur la masse salariale publique (21/09/2026)", "url": CCMS}
_np = 0
for c0 in D['candidates']:
    for m0 in c0['measures']:
        for i, x in enumerate((m0.get('claude') or {}).get('inputs', [])):
            if x.get('url') == 'https://www.journaldeleconomie.fr/?p=49417' and x['label'] in ("Masse salariale et effectifs publics", "Effectifs"):
                m0['claude']['inputs'][i] = IN_POST2 if x['label'] != "Effectifs" else dict(IN_POST2, label="Effectifs")
                _np += 1
assert _np >= 8, _np
# (22) Lisnard
#  - succession : part de la ligne directe lue sur l'annexe 7 du rapport de la Cour des comptes déjà cité (micro-simulation DG Trésor : 13,4 Md€ de
#    droits, dont enfants 7,1 ; frères et sœurs 2,3 ; neveux et nièces 1,1 ; autres membres de la famille 1,2 ; non-parents 1,4 ; autres 0,4) :
#    7,1/13,4 = 53 % (les « 35 % » de la page 2 visent la seule ligne collatérale ; les non-parents ne sont pas en ligne directe).
#  - CSG et CRDS déductibles : revenus de remplacement comptés avec la base du même tableau de la DSS (CSG sur les revenus de remplacement
#    28 089 M€ ; CRDS sur les revenus d'activité et de remplacement 8 302 M€, dont 6,0 sur les revenus d'activité) et la même règle (11,0 %, borne
#    20,9 %, taux des revenus de remplacement de l'évaluation préalable du PLF 2018) ; ventilation par taux non publiée : part au taux de 8,3 %
#    tirée du taux moyen de la CSG (6,1 % sur l'assiette de la CRDS), le reste au taux de 3,8 %, entièrement déductible.
#  - dépense : économies non ventilées : contenu non publié, ne change pas le verdict (règle des verdicts, S223) : « faisable ».
#  - cotisations : gain publié le plus récent (« entre 200 et 400 euros » pour 2 200 € net, 3-4/11/2026) partout ; −27,8 (fiche CSG des actifs).
#  - quotient : central = médiane des chiffrages du seul doublement, pas un « plancher ».
CCSUC = 'https://www.vie-publique.fr/files/rapport/pdf/295513.pdf'
m = M('lisnard', 'succession'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-10.4, -16.0, -10.4)
k['formula'] = ("Droits de succession 2024 exécutés : 16,0 Md€ (Voies et moyens) ; ligne directe : 53 % (Cour des comptes 2024, annexe 7 : enfants 7,1 Md€ "
                "sur 13,4 Md€ de droits ; collatéraux 4,6 ; non-parents 1,4) → 16,0 × 53 % ≈ −8,5 ; borne basse −16,0 (suppression totale, base de "
                "Zemmour) ; borne haute −8,5")
k.update(central=-8.5, high=-8.5)
_i = [i for i in k['inputs'] if i['label'] == "Part de la ligne collatérale"]; assert len(_i) == 1
_i[0].update(label="Droits par lien de parenté (annexe 7)", value=("13,4 Md€ de droits (micro-simulation DG Trésor) : enfants 7,1 ; frères et sœurs 2,3 ; neveux et nièces 1,1 ; "
             "autres membres de la famille 1,2 ; non-parents 1,4 ; autres 0,4 : ligne directe 53 % (7,1/13,4), ligne collatérale ≈ 35 %"), url=CCSUC)
CIT_DSS = ("CSG sur les revenus de remplacement (art. L 136-1 à L 136-5 CSS) : 28 089 M€ (2025) ; CRDS sur les revenus d'activité et de remplacement : "
           "8 302 M€ (2025)")
m = M('lisnard', 'csg_deductible'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-3.8, -6.0, -3.2)
_crds = 8.302 - 0.5 * 110.386 / 9.2; _base = _crds / 0.005; _tm = 28.089 / _base * 100; _s = (_tm - 3.8) / 4.5
_csg = 0.024 * _s * _base; _rr = _csg + _crds
k['formula'] += (f" ; revenus de remplacement (même tableau de la DSS) : CRDS {_fr(8.302)} − 0,5 point × {_fr(110.386 / 9.2)} (revenus d'activité) ≈ {_fr(_crds)} Md€, "
                 f"assiette ≈ {_fr(_base, 0)} Md€ ; CSG 28,1 Md€, taux moyen {_fr(_tm)} % : part au taux de 8,3 % (2,4 points non déductibles) ≈ {_fr(_s * 100, 0)} %, le "
                 f"reste au taux de 3,8 %, déjà entièrement déductible (ventilation par taux non publiée) → CSG non déductible ≈ {_fr(_csg)} ; {_fr(_rr)} Md€ rendus "
                 f"déductibles × 11,0 % ≈ {_fr(_rr * 0.11, 2)} ; total ≈ −{_fr(3.83 + _rr * 0.11)} ; borne basse : 17,1 % sur les revenus d'activité et 20,9 % "
                 f"(taux des revenus de remplacement de l'évaluation préalable du PLF 2018) sur les revenus de remplacement → −{_fr(5.95 + _rr * 0.209)} ; borne "
                 f"haute : CSG seule (2,4 points), à 11,0 % → −{_fr(3.17 + _csg * 0.11)}")
k.update(central=-round(3.83 + _rr * 0.11, 1), low=-round(5.95 + _rr * 0.209, 1), high=-round(3.17 + _csg * 0.11, 1))
assert -5.0 < k['central'] < -4.3, k['central']
k['note'] = ("Revenus de remplacement comptés sur la base publiée par la DSS (CSG 28,1 Md€, CRDS déduite du total activité et remplacement) ; "
             "ventilation par taux non publiée : estimation par le taux moyen. Le simulateur compte déjà la mesure pour les retraités. Une loi de finances suffit.")
k['inputs'].append({"label": "Revenus de remplacement (2025)", "value": CIT_DSS, "source": "DSS, PLFSS 2025, annexe 3 (même tableau que la CSG sur les revenus d'activité)", "url": 'https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/PLFSS/2025/PLFSS2025-Annexe03.pdf'})
k = M('lisnard', 'csg_actifs')['claude']; _a = "(fiche « CSG et CRDS déductibles », −3,8, comptée à part)"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, "(fiche « CSG et CRDS déductibles », dont −3,8 sur les revenus d'activité, comptée à part)")
V('lisnard', 'depense', 'sous_conditions', 'faisable',
  "Par les lois de finances et de financement de la Sécurité sociale ; ventilation des économies non publiée : chaque poste identifié est chiffré dans sa propre fiche ; 80 % restitués en baisses de prélèvements.")
m = M('lisnard', 'cotisations'); k = m['claude']
_a = "250 à 400 € net par mois selon les interventions."; assert m['proposal'].endswith(_a)
m['proposal'] = m['proposal'][:-len(_a)] + "200 à 400 € net par mois pour un salaire de 2 200 € net (3/11/2026)."
_a = "(31,2 Md€ de CSG en moins, −29,2 sur le solde)"; assert k['formula'].count(_a) == 1; k['formula'] = k['formula'].replace(_a, "(31,2 Md€ de CSG en moins, −27,8 sur le solde)")
_a = "Le gain promis (250 à 400 € net par mois)"; assert k['note'].count(_a) == 1; k['note'] = k['note'].replace(_a, "Le gain promis (200 à 400 € net par mois pour 2 200 € net)")
_a = "Au simulateur, même règle que le gain publié d'Attal : montant minimal de la fourchette"; assert k['note'].count(_a) == 1
k['note'] = k['note'].replace(_a, "Au simulateur, règle commune des gains publiés en un point (montant minimal d'une fourchette, au prorata en dessous) : montant minimal de la fourchette")
k = M('lisnard', 'quotient')['claude']
_a = "→ central −2,2 (plancher) ; borne haute −1,0 (bas de l'iFRAP)"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, "→ central −2,2 (médiane des chiffrages du seul doublement, minimum probable du déplafonnement intégral) ; borne haute −1,0 (bas de l'iFRAP pour le seul doublement)")
k['formula'] = k['formula'].replace("il coûte au moins le doublement du plafond", "il coûte au moins autant que le doublement du plafond")
k['note'] = k['note'].replace("Central = plancher (coût du seul doublement)", "Central = médiane des chiffrages du seul doublement")
t = C['lisnard']['total']; assert t['independent'].startswith("aucun chiffrage global ; postes vérifiables")
t['independent'] = "aucun chiffrage global"
# (23) Attal : engagement civique, enseignants (et la même règle de bornes chez Retailleau)
k = M('attal', 'engagement_civique')['claude']; assert k['low'] == -5.0
_a = "borne basse : SNU généralisé de 12 jours, 3,5 à 5 Md€/an (Cour des comptes), si le mois se fait en séjour collectif"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, ("borne basse : indemnisation + 5 Md€ d'accueil collectif (haut de la fourchette du SNU généralisé de 12 jours, Cour des comptes), "
                                         "si le mois se fait en séjour collectif, même règle que Glucksmann et Mélenchon : −5,5"))
k['low'] = -5.5
# Hausses des enseignants en euros par mois : bornes au barème commun (3,9 Md€ par +10 % du salaire net moyen de 3 190 €), 70 % en 2030 : borne
# haute = montant publié le plus bas appliqué à tous, borne basse = montant le plus haut appliqué à tous ; même règle chez Attal et Retailleau.
k = M('attal', 'profs')['claude']; assert (k['central'], k['low'], k['high']) == (-1.9, -2.8, -1.7)
_a = "borne basse : ≈ 4 Md€ si les 500 € concernent une large part des enseignants, 70 % = −2,8"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, "borne basse : montant le plus haut publié appliqué à tous, +500 € net = +15,7 % → 6,1 Md€ au barème commun, 70 % = −4,3 (même règle que Retailleau)")
k['low'] = -4.3
k['note'] = k['note'].replace("borne haute = part explicite au barème commun, 70 % en 2030.", "borne haute = part explicite au barème commun, 70 % en 2030 ; borne basse = montant le plus haut publié au barème commun (hausses en euros par mois : Attal, Retailleau).")
m = M('retailleau', 'profs'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-2.1, -3.2, -1.1)
_a = "bornes ±50 %."; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, ("bornes au barème commun, même règle qu'Attal (3,9 Md€ par +10 % du salaire net moyen de 3 190 €, 70 % en 2030) : borne haute, montant "
                                         "le plus bas publié appliqué à tous, +135 € net = +4,2 % → 1,65 Md€, −1,2 ; borne basse, montant le plus haut publié appliqué à "
                                         "tous, ≈ +300 € net = +9,4 % → 3,67 Md€, −2,6."))
k.update(low=-2.6, high=-1.2)
k['inputs'].append([i for i in M('attal', 'profs')['claude']['inputs'] if i['label'].startswith("Salaire net moyen des enseignants en 2024")][0])
k['note'] = k['note'].replace("(+200 € pour tous, jusqu'à +500 € : 2,5 à 3 Md€ selon son camp, −1,9)", "(+200 € pour tous, jusqu'à +500 € : 2,5 à 3 Md€ selon le candidat, −1,9)")
# +20 % de Philippe et de Lisnard : toute la hausse est publiée : borne haute = part explicite (la hausse entière) au barème commun, 70 % en 2030,
# égale à la valeur centrale (la borne de −2,7, 70 % d'une hausse de 10 %, ne suivait d'aucune règle écrite)
for cid in ('philippe', 'lisnard'):
    k = M(cid, 'profs')['claude']; assert (k['central'], k['low'], k['high']) == (-5.5, -7.8, -2.7), cid
    k['formula'] += " ; borne basse : hausse entière dès 2030 (−7,8) ; borne haute : part explicite au barème commun (toute la hausse est publiée), 70 % en 2030, égale à la valeur centrale (même règle qu'Attal, Retailleau et Glucksmann)"
    k['high'] = -5.5
# (24) Philippe : jeunes parents (±50 % comme les autres fiches au chiffre du camp), ingénieurs (une valeur et un libellé par référence)
k = M('philippe', 'jeunes_parents')['claude']; assert (k['low'], k['high']) == (-4.5, -2)
k['high'] = -1.5; k['formula'] = k['formula'].replace("fourchette ±50 %", "fourchette ±50 % (−4,5 et −1,5, même largeur que les autres fiches au chiffre du camp)")
k = M('philippe', 'ingenieurs')['claude']; _u = [i for i in M('melenchon', 'universites')['claude']['inputs'] if i['label'].startswith("Dépense moyenne par étudiant")]; assert len(_u) == 1
k['inputs'] = [(_u[0] if i['label'] == "Coût d'une année d'étude à l'université" else i) for i in k['inputs']]
# (25) En-têtes : total.independent = chiffrage global indépendant publié, sinon « aucun chiffrage global » (même règle pour les 8, S375)
t = C['glucksmann']['total']; assert 'agrégation de travail' in t['independent']; t['independent'] = "aucun chiffrage global"
t = C['philippe']['total']; assert t['independent'].startswith("aucun chiffrage global ;"); t['independent'] = "aucun chiffrage global"
t = C['melenchon']['total']; assert t['independent'].startswith("aucun chiffrage 2027 ;")
t['independent'] = t['independent'].replace("aucun chiffrage 2027 ;", "aucun chiffrage global de 2027 ;")
t = C['zemmour']['total']; assert t['independent'] == "Montaigne 2022 : −145,8 Md€/an pour le programme complet"
t['independent'] = "aucun chiffrage global de 2027 ; programme de 2022 : −145,8 Md€/an (Institut Montaigne)"
for c0 in D['candidates']:
    assert not re.search(r"agrégation|postes vérifiables|selon les mesures connues", c0['total'].get('independent') or ''), c0['id']
# (26) Citations coupées en plein mot (données d'origine tronquées à 120 caractères pour une source, 200 pour une valeur, ou au milieu d'une
#      parenthèse) : coupées à la fin du dernier mot entier, guillemets et parenthèses refermés, « … » ajouté. Contrôle : plus aucune source ni
#      valeur qui finit au milieu d'un mot à ces longueurs.
def _coupe(s):
    if s.endswith("tableau « Postes d'écono"): return s + "mies et de dépenses »"  # titre connu du tableau (contre-budget du groupe RN)
    s0 = s.rstrip()
    if re.search(r"[.!?»)\]…]$", s0): return s
    s1 = re.sub(r"\s+\S*$", "", s0).rstrip(" ,;:(«–-")
    if s1.count('«') > s1.count('»'): s1 += ' […] »'
    elif s1.count('(') > s1.count(')'): s1 += ' […])'
    else: s1 += ' […]'
    return s1
_nc = 0
for c0 in D['candidates']:
    for m0 in c0['measures']:
        for lst, longueurs in ((m0.get('estimates', []), {'source': (120,), 'value': (200,)}), ((m0.get('claude') or {}).get('inputs', []), {'source': (120,), 'value': (160, 200)})):
            for e in lst:
                for f, ns in longueurs.items():
                    v = e.get(f)
                    # « porte-parole » : mot entier en fin de valeur (citation complète)
                    if isinstance(v, str) and len(_nb(v)) in ns and not _nb(v).endswith("porte-parole"):
                        e[f] = _coupe(_nb(v)); _nc += 1
assert _nc >= 10, _nc

# --- review 61 : coût d'un poste public sur un même champ (24/11/2026)
# Registre S389 (arbitrage du 24/11, délégation du porteur ; règle « numérateur et dénominateur du même champ, source officielle la plus
# récente ») : la valeur commune du poste public, 61,6 k€ (362,1 Md€ de masse salariale des administrations publiques / 5,88 millions d'agents
# des trois fonctions publiques en personnes physiques : deux champs différents), devient 58,7 k€ par emploi en équivalent temps plein :
# rémunération des salariés des administrations publiques (S13, D1) en 2024, 363,038 Md€ (Insee, comptes nationaux annuels, base 2020,
# campagne 2025 publiée en mai 2026, tableau 7.301) / emploi intérieur des administrations publiques en 2024, 6 189,8 milliers d'ETP (tableau
# 1.109) ; fichiers ouverts le 24/11 (campagne 2024 pour comparaison : 362,149 / 6 197,9 = 58,4). Coût complet employeur (cotisations, y compris
# imputées), comme avant. Recoupements : salaire brut moyen en EQTP de l'ensemble de la fonction publique en 2024, 3 382 € par mois (Insee
# Première n° 2100, figure 1) × (1 + 47,8 % de cotisations employeurs des administrations publiques : D12/D11 du tableau 7.301) ≈ 60,0 k€ ;
# État : 151,598 Md€ / 2 002,6 milliers d'ETP ≈ 75,7 k€ (tableaux 7.303 et 1.109), cohérent avec le « coût annuel moyen d'un fonctionnaire »
# de 75 000 € du rapport d'information de l'Assemblée nationale n° 3066 (15/07/2026).
# Les constantes POST, REC, IN_POST, IN_POST2 et les fiches des blocs précédents restent écrites à 61,6 k€ (leurs contrôles datés en dépendent) :
# chaque fiche, note et liste « non comptée » qui les utilise est recalculée ici avec les mêmes règles (suppressions : moitié rendue aux
# agents, 70 % du plan en 2030, bornes de la règle des plans de postes ; recrutements : coût complet, 70 % si plan étalé ou sans date, bornes
# plan entier en 2030 et chiffre du camp) et les mêmes arrondis. Contrôle final : plus aucun texte publié ne cite 61,6 k€ ni 30,8 k€.
POSTE = round(363.038e9 / 6189.8e3 / 1e3, 1); assert POSTE == 58.7  # k€ par emploi en équivalent temps plein
DEMI = POSTE / 2  # 29,35 k€ : moitié rendue aux agents (suppressions)
assert round(3382 * 12 * (1 + 117.452 / 245.586) / 1e3, 1) == 60.0 and round(151.598e9 / 2002.6e3 / 1e3, 1) == 75.7
INSEE_D1 = 'https://www.insee.fr/fr/statistiques/8988833'
INSEE_ETP = 'https://www.insee.fr/fr/statistiques/8988797'
IN_POSTE = [{"label": "Rémunération des salariés des administrations publiques (2024)",
             "value": ("363,038 Md€ (S13, D1) : salaires et traitements bruts 245,586 Md€, cotisations sociales à la charge des employeurs 117,452 Md€ "
                       "(y compris imputées)"),
             "source": "Insee, comptes nationaux annuels (base 2020), tableau 7.301, compte des administrations publiques (mai 2026)", "url": INSEE_D1},
            {"label": "Emploi des administrations publiques en équivalent temps plein (2024)",
             "value": ("6 189,8 milliers d'équivalents temps plein (emploi intérieur, S13) : 363,038 Md€ / 6 189 800 ≈ 58,7 k€ par emploi, coût complet "
                       "employeur (valeur commune du poste public)"),
             "source": "Insee, comptes nationaux annuels (base 2020), tableau 1.109, emploi intérieur par secteur institutionnel (mai 2026)", "url": INSEE_ETP}]
POST61 = ("Règle commune : 58,7 k€ par poste en équivalent temps plein (rémunération des salariés des administrations publiques rapportée à leur "
          "emploi en équivalent temps plein, Insee 2024), moitié rendue aux agents, 70 % du plan réalisé en 2030 (3,5 ans sur 5)")
REC61 = ("Règle commune des recrutements publics : 58,7 k€ par poste en coût complet (rémunération des salariés des administrations publiques "
         "rapportée à leur emploi en équivalent temps plein, Insee 2024 ; même valeur que les suppressions), sans la moitié rendue aux agents, qui ne "
         "vaut que pour les suppressions ; 70 % du plan en 2030 quand il est étalé sur le mandat ou sans date")
def _r61(cid, mid, field, pairs, k=None):
    k = k if k is not None else M(cid, mid)['claude']; s = _nb(k[field])
    for a, b in pairs:
        assert s.count(a) == 1, (cid, mid, field, a); s = s.replace(a, b)
    k[field] = s
def _md(n, frac, unit=DEMI): return n * frac * unit * 1e3 / 1e9  # Md€
# (1) Suppressions de postes : Philippe, Lisnard, Attal, Retailleau, Zemmour ; note indicative de Le Pen (nombre non publié, hors total)
_bas = _md(105400, 1); assert round(_bas, 1) == 3.1  # un départ à la retraite sur trois non remplacé sur 3,5 ans, hors secteurs épargnés (62,7 %)
k = M('philippe', 'fonction')['claude']; assert (k['central'], k['low'], k['high']) == (5.4, 3.2, 7.7)
_c, _h = _md(250000, 0.7), _md(250000, 1)
_r61('philippe', 'fonction', 'formula', [(POST, POST61), ("250 000 postes × 70 % × 30,8 k€ ≈ +5,4 Md€", f"250 000 postes × 70 % × 29,35 k€ ≈ +{_fr(_c)} Md€"),
     ("105 400 postes × 30,8 k€ ≈ +3,2", f"105 400 postes × 29,35 k€ ≈ +{_fr(_bas)}"), ("250 000 × 30,8 k€ ≈ +7,7", f"250 000 × 29,35 k€ ≈ +{_fr(_h)}")])
k.update(central=round(_c, 1), low=round(_bas, 1), high=round(_h, 1)); assert (k['central'], k['low'], k['high']) == (5.1, 3.1, 7.3)
k = M('lisnard', 'fonction')['claude']; assert (k['central'], k['low'], k['high']) == (9.4, 3.2, 14.9)
_p, _h = _md(425000, 0.7), _md(450000, 1)
_r61('lisnard', 'fonction', 'formula', [(POST, POST61), ("× 70 % × 30,8 k€ = 9,16", f"× 70 % × 29,35 k€ = {_fr(_p, 2)}"),
     ("≈ +9,4 Md€", f"≈ +{_fr(round(_p, 2) + 0.26)} Md€"), ("105 400 postes × 30,8 k€ ≈ +3,2, agences 0", f"105 400 postes × 29,35 k€ ≈ +{_fr(_bas)}, agences 0"),
     ("450 000 × 30,8 k€ ≈ +13,9, + agences 1,06 = 14,9", f"450 000 × 29,35 k€ ≈ +{_fr(_h)}, + agences 1,06 = {_fr(_h + 1.06)}")])
k.update(central=round(round(_p, 2) + 0.26, 1), low=round(_bas, 1), high=round(_h + 1.06, 1)); assert (k['central'], k['low'], k['high']) == (9.0, 3.1, 14.3)
k = M('attal', 'fonctionnaires')['claude']; assert (k['central'], k['low'], k['high']) == (2.2, 2.2, 3.1)
_c, _b, _h = _md(100000, 0.7), _md(81200, 1), _md(100000, 1)
_r61('attal', 'fonctionnaires', 'formula', [(POST, POST61), ("100 000 postes × 70 % × 30,8 k€ ≈ +2,2 Md€", f"100 000 postes × 70 % × 29,35 k€ ≈ +{_fr(_c)} Md€"),
     ("81 200 postes × 30,8 k€ ≈ +2,5, plafonné à la valeur centrale : +2,2", f"81 200 postes × 29,35 k€ ≈ +{_fr(_b)}, plafonné à la valeur centrale : +{_fr(_c)}"),
     ("100 000 × 30,8 k€ ≈ +3,1", f"100 000 × 29,35 k€ ≈ +{_fr(_h)}")])
k.update(central=round(_c, 1), low=min(round(_c, 1), round(_b, 1)), high=round(_h, 1)); assert (k['central'], k['low'], k['high']) == (2.1, 2.1, 2.9)
k = M('retailleau', 'etat')['claude']; assert (k['central'], k['low'], k['high']) == (9.2, 5.5, 13.7)
_p, _b, _h = _md(400000, 0.7), _md(168000, 1), _md(400000, 1)
_r61('retailleau', 'etat', 'formula', [(POST, POST61), ("400 000 postes × 70 % × 30,8 k€ = 8,62", f"400 000 postes × 70 % × 29,35 k€ = {_fr(_p, 2)}"),
     ("≈ +9,2 Md€", f"≈ +{_fr(round(_p, 2) + 0.26 + 0.29)} Md€"), ("sur 3,5 ans (5,17)", f"sur 3,5 ans ({_fr(_b, 2)})"),
     ("réalisé en 2030 (12,3)", f"réalisé en 2030 ({_fr(_h)})"),
     ("d'où 5,5 à 13,7", f"d'où {_fr(round(_b, 2) + 0.29)} à {_fr(_h + 1.06 + 0.29)}")])
k.update(central=round(round(_p, 2) + 0.26 + 0.29, 1), low=round(round(_b, 2) + 0.29, 1), high=round(_h + 1.06 + 0.29, 1))
assert (k['central'], k['low'], k['high']) == (8.8, 5.2, 13.1)
k = M('zemmour', 'fonctionnaires')['claude']; assert (k['central'], k['low'], k['high']) == (17.2, 3.2, 24.6)
_c, _h = _md(800000, 0.7), _md(800000, 1)
_r61('zemmour', 'fonctionnaires', 'formula', [
     ("Règle commune : 61,6 k€ par poste, moitié rendue aux agents, 70 % du plan en 2030 : 800 000 × 70 % × 30,8 k€ = +17,2 Md€",
      f"Règle commune : 58,7 k€ par poste en équivalent temps plein (Insee 2024), moitié rendue aux agents, 70 % du plan en 2030 : 800 000 × 70 % × 29,35 k€ = +{_fr(_c)} Md€"),
     ("105 400 postes × 30,8 k€ ≈ +3,2", f"105 400 postes × 29,35 k€ ≈ +{_fr(_bas)}"), ("800 000 × 30,8 k€ ≈ +24,6", f"800 000 × 29,35 k€ ≈ +{_fr(_h)}")])
k.update(central=round(_c, 1), low=round(_bas, 1), high=round(_h, 1)); assert (k['central'], k['low'], k['high']) == (16.4, 3.1, 23.5)
_c, _h = _md(200000, 0.7), _md(200000, 1)
_r61('le-pen', 'etat', 'note', [("≈ +4,3 Md€ en 2030 (200 000 × 70 % × 30,8 k€), jusqu'à +6,2", f"≈ +{_fr(_c)} Md€ en 2030 (200 000 × 70 % × 29,35 k€), jusqu'à +{_fr(_h)}")])
assert (_fr(_c), _fr(_h)) == ("4,1", "5,9")
# (2) Recrutements publics : plan santé de Mélenchon (hôpital, médico-social et EHPAD à 79,2 % de part publique, psychologues)
k = M('melenchon', 'hopitaux')['claude']; assert (k['central'], k['low'], k['high']) == (-14.7, -20.9, -3.0)
hop, ms, psy = _md(100000, 1, POSTE), _md(300000, PUB, POSTE), _md(2500, 1, POSTE)
_t = round(hop, 2) + round(ms, 2) + round(psy, 2)
_r61('melenchon', 'hopitaux', 'formula', [(REC, REC61), ("hôpital : 100 000 × 61,6 k€ = 6,16 Md€", f"hôpital : 100 000 × 58,7 k€ = {_fr(hop, 2)} Md€"),
     ("300 000 × 61,6 k€ × 79,2 %", "300 000 × 58,7 k€ × 79,2 %"), ("= 14,63 ; 2 500 psychologues : 0,15", f"= {_fr(ms, 2)} ; 2 500 psychologues : {_fr(psy, 2)}"),
     ("(6,16 + 14,63 + 0,15) × 0,7 ≈ −14,7 Md€", f"({_fr(hop, 2)} + {_fr(ms, 2)} + {_fr(psy, 2)}) × 0,7 ≈ −{_fr(_t * 0.7)} Md€"),
     ("plan entier en 2030 (−20,9,", f"plan entier en 2030 (−{_fr(_t)},")])
k.update(central=-round(_t * 0.7, 1), low=-round(_t, 1)); assert (k['central'], k['low'], k['high']) == (-14.0, -20.0, -3.0)
# (3) Mesures sous 1 Md€ listées « non comptées » et notes : même valeur
for cid, a, b in (('melenchon', "10 000 × 61,6 k€ × 70 % ≈ 0,43 Md€", f"10 000 × 58,7 k€ × 70 % ≈ {_fr(_md(10000, 0.7, POSTE), 2)} Md€"),
                  ('glucksmann', "1 588 × 61,6 k€ ≈ 0,1 Md€", f"1 588 × 58,7 k€ ≈ {_fr(_md(1588, 1, POSTE))} Md€"),
                  ('attal', "1 588 × 61,6 k€ ≈ 0,1 Md€", f"1 588 × 58,7 k€ ≈ {_fr(_md(1588, 1, POSTE))} Md€"),
                  ('attal', "3 000 × 61,6 k€ × 70 % ≈ 0,13 Md€", f"3 000 × 58,7 k€ × 70 % ≈ {_fr(_md(3000, 0.7, POSTE), 2)} Md€"),
                  ('zemmour', "1 000 × 61,6 k€ ≈ 0,06 Md€", f"1 000 × 58,7 k€ ≈ {_fr(_md(1000, 1, POSTE), 2)} Md€")):
    MISS(cid, a, b)
assert round(_md(470, 0.7, POSTE), 2) == 0.02  # 235 juges des enfants et 235 greffiers de Mélenchon : ≈ 0,02 Md€, inchangé
_r61('zemmour', 'prisons', 'note', [("40 000 × 61,6 k€ ≈ 2,5 Md€", f"40 000 × 58,7 k€ ≈ {_fr(_md(40000, 1, POSTE))} Md€")])
# (4) Sources : les deux tableaux de l'Insee remplacent, dans les 7 fiches qui l'utilisent, l'entrée tirée de la note de la Cour des comptes
#     (362,1 Md€ ; 5,88 millions d'agents) et son doublon « Effectifs » de Zemmour, même traitement pour toutes : les effectifs en personnes
#     servant aux bornes ont déjà leur propre source (Attal : Insee, effectifs par versant, 5 878 200 ; Philippe, Lisnard, Zemmour : agents des
#     secteurs épargnés, 2,2 M sur 5,9 M) ; la note de la Cour reste citée dans les chiffrages de la fiche de Zemmour.
_n61 = 0
for c0 in D['candidates']:
    for m0 in c0['measures']:
        k0 = m0.get('claude') or {}; ins = k0.get('inputs', [])
        if any(i['label'] == "Masse salariale et effectifs publics" for i in ins):
            out = []
            for i in ins:
                if i['label'] == "Masse salariale et effectifs publics": out += IN_POSTE
                elif not (i['label'] == "Effectifs" and i.get('url') == CCMS): out.append(i)
            k0['inputs'] = out; _n61 += 1
assert _n61 == 7, _n61
assert not any(i.get('url') == CCMS for c0 in D['candidates'] for m0 in c0['measures'] for i in (m0.get('claude') or {}).get('inputs', []))
# Contrôle : plus aucune ancienne valeur dans les fiches, notes, obstacles ni listes publiées
for c0 in D['candidates']:
    _s = _nb(json.dumps([c0['measures'], c0['claude_total'], c0.get('total'), c0.get('sim')], ensure_ascii=False))
    assert not re.search(r"61,6 k€|30,8 k€|362,1 Md€ / 5,88|61\.6e3|30\.8e3", _s), c0['id']

# --- review 62 : revue du 26/11 (26/11/2026) ; registre S063, S106, S138, S159, S161, S205, S208, S214, S268, S270, S271, S274, S279, S285, S299, S300, S303, S307, S312, S315, S321, S331, S337, S361, S404 (mis à jour), S422 et suivants
# Décisions du 26/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 23/11 au soir au 26/11, sources ouvertes
# le 26/11). Aucun total ne change. Hors de ce bloc : la valeur commune du SMIC (décret n° 2026-1082 du 25/11/2026 paru : changement fait à
# part, registre S274 et S299) et la Vie quotidienne (aucun ajout dans cette passe, life.py inchangé).
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 26/11 ; la vague Cluster17 pour Politico (9-10/11, notice 10368) sort,
#     son terrain s'étant achevé 16 jours avant le 26/11 ; cinq instituts (OpinionWay, Elabe, Ifop, YouGov, Toluna Harris Interactive), scores
#     inchangés ; notices 10395 à 10399, sans intentions de vote au 1er tour, dans « exclus » ; liste des notices relue le 26/11 : aucune
#     notice d'intentions de vote après la 10393. Ordre des candidats inchangé.
# (2) Constats du quiz (data/quiz_effets.json) mis au dernier chiffre officiel, le même texte pour les propositions du même type : réussite en
#     licence en 3 ou 4 ans (Attal : 42,4 % des bacheliers 2021, SIES, Note Flash n° 31) ; passage en 2e année (Mélenchon, Glucksmann,
#     Retailleau, Le Pen : 50,6 % à la session 2025, contre 49,1 % à la session 2024, même champ : 2e année de licence ou de formation de
#     santé) ; entrée en 6e (Retailleau, Attal, Lisnard, Zemmour : évaluations de septembre 2026, 28,7 % en français, 33,0 % en
#     mathématiques) ; salariés concernés par la hausse du SMIC (Glucksmann, Mélenchon : 11,8 % au 1/01/2026, Dares). Les cas et les
#     arguments qui citent la même série passent à la même note, le même texte pour toutes les entrées (bacheliers 2021 : 42,4 % ; 15,9 %
#     des bacheliers technologiques, 7,9 % des professionnels ; 70,8 % avec mention très bien ; 10,1 % de réorientés et 13,8 % de
#     non-réinscrits après la 1re année, soit 23,9 %) : Mélenchon (deux entrées), Glucksmann, Retailleau, Le Pen, Attal ; niveaux de
#     preuve inchangés. La Note Flash n° 29 ne reste citée que pour les 46,9 % des bacheliers 2018 (constat d'Attal). Repères « Où en est
#     la France » (data/baseline.json) alignés sur les mêmes chiffres : entrée en 6e (2026) et salariés concernés par la hausse du SMIC.
# (3) Le Pen :
#     - impôt sur les sociétés progressif à cinq tranches (LCI, 25/11, AFP citée par BFM Business) : taux et seuils non publiés : fiche non
#       chiffrable, hors total (règle : paramètre clé non publié) ; chiffres du camp pour les très petites entreprises (−3,2 Md€) et les PME
#       (−3,0 Md€), effet de la tranche supérieure et de la fin de la surtaxe non publié : ni total ni fourchette indicative. Le taux
#       d'impôt sur les sociétés récupéré dans ses autres fiches reste 20 % (la règle ne l'ajuste que si le changement de taux du
#       programme est compté). Pas d'entrée au quiz, rien au simulateur.
#     - même type chez les autres (règle n° 1) : Mélenchon propose aussi un barème progressif de l'impôt sur les sociétés (programme du
#       6/11/2026, « Partager les richesses »), sans taux ni seuils ; il était listé non compté depuis la base d'origine (« IS progressif »),
#       sans source ni chiffre. Même forme pour les deux : fiche non chiffrable, hors total, avec les chiffres de chaque camp (Mélenchon :
#       3 Md€ de recettes, budget de La France insoumise du 14/10/2026, p. 14, relu le 26/11) ; la ligne sort de sa liste non comptée.
#       « Financement non précisé » seulement pour la baisse annoncée (Le Pen), pas pour la recette annoncée (Mélenchon) : règle commune.
#       Lisnard (« is20 ») baisse le taux normal : chiffrable, inchangé. Aucun autre barème progressif chez les 8.
#     - fiche « etat » : « fin des intercommunalités et métropoles », texte hérité de la base, remplacé par la réforme territoriale
#       présentée par la candidate le 24/11 (La République du Centre avec l'AFP, citations directes) : la candidate elle-même, en 2026,
#       citée par un média reconnu, prime sur le texte hérité. Verdict (« sous conditions ») et chiffrage inchangés.
#     - registre seulement : exonération des hausses de salaire « pendant cinq ans » (une dépêche sans citation et un site non reconnu),
#       abattement de 10 % des retraités (engagement conditionnel au vote du budget 2027), étude de Terra Nova du 24/11 sur les retraites
#       (sans chiffre), condamnation pénale des employeurs de travailleurs en situation irrégulière (intention, thème plein).
# (4) Mélenchon, plans « féminisme » (https://melenchon2027.fr/programme/plans-thematiques/feminisme, page sans date) et « mer »
#     (https://melenchon2027.fr/programme/plans-thematiques/mer, présenté le 25/11), lus le 26/11 :
#     - petite enfance : calendrier publié (« dans les cinq ans ») : cinq ans = fin du mandat, 70 % en 2030, comme le plan sans date :
#       chiffrage inchangé ; violences sexistes et sexuelles (3 Md€ « dès la première année de mandat ») et violences faites aux enfants
#       (2 Md€ redits) : notes ; congé d'accueil : prestation partagée d'éducation de l'enfant revalorisée, sans montant : note ;
#     - le reste des deux plans, sans coût publié : liste non comptée, même règle que le plan « pauvreté » du 16/11 (fiche seulement avec
#       un paramètre et une base officielle d'au moins 1 Md€) ; prime compensatoire : à la charge de l'employeur ; nationalisations :
#       opérations financières.
# (5) Philippe (LCI, 24/11, cité par TF1 Info) : un départ à la retraite sur trois non remplacé sur 750 000, 250 000 postes : reconfirmation,
#     source et note, chiffrage inchangé. Vaccination contre les papillomavirus et programme « Santé » du 26/11 : registre (prochaine passe).
# (6) Attal (comptes rendus du site de campagne des 23 et 24/11) : doublons entre collectivités estimés à 10 Md€ par an (chiffre du camp,
#     non compté : économie sans chiffrage indépendant ni paramètre publié, comme la ligne « collectivités » de Retailleau) ; banque
#     nationale d'investissement dans le logement : mécanisme précisé ; soutien à l'apprentissage « rétabli » : montant et champ non publiés
#     (même lecture que l'aide de 6 000 € de Retailleau et les chèques apprentissage de Le Pen) ; formation à l'IA « dans les 3 ans » :
#     note ; classes de moins de vingt élèves : source de 2026 (page de mesure du site, annonce du 25/08/2026), aucun recrutement publié.
# (7) Glucksmann, Lisnard, Retailleau, Zemmour, situation de départ (loi logement, budgets, SMIC) : registre seulement.
BFMIS = 'https://www.bfmtv.com/economie/entreprises/marine-le-pen-promet-un-ballon-d-oxygene-de-6-milliards-d-euros-aux-tres-petites-entreprises-la-candidate-du-rn-a-la-presidentielle-veut-reformer-l-impot-sur-les-societes-en-instaurant-un-bareme-progressif_AD-202611260195.html'
BFMIS_S = "BFM Business avec l'AFP, M. Le Pen face aux petits patrons sur LCI (25/11/2026, article du 26/11)"
CIT_IS5 = "Marine Le Pen a promis mercredi un impôt sur les sociétés progressif, à cinq tranches comme l'impôt sur le revenu"
CIT_IS5N = "Mais elle n'a précisé ni les taux, ni les seuils des barèmes envisagés."
LAREP = 'https://www.larep.fr/france-monde/actualites/face-au-millefeuille-territorial-a-la-fois-inefficace-et-couteux-marine-le-pen-presente-ses-solutions-pour-la-presidentielle_15090792/'
LAREP_S = "La République du Centre avec l'AFP, réforme territoriale de M. Le Pen (24/11/2026)"
CIT_LPT = ("nous rendrons aux maires la liberté d’y adhérer ou non et d’en sortir s’ils le souhaitent » ; « engager immédiatement le rapprochement » "
           "des départements et des régions ; « le principe du conseiller territorial » ; « un scrutin proportionnel à un tour, assorti d’une prime "
           "majoritaire » ; « Cette “première étape” pourrait donc être effective dès les élections locales de 2028 » ; « une grande loi-cadre sur la "
           "démétropolisation au cours des premiers mois du mandat")
PFEM = 'https://melenchon2027.fr/programme/plans-thematiques/feminisme'
PFEM_S = "La France insoumise, plan thématique « Comment nous allons construire une société féministe et émancipatrice » (site de campagne, lu le 26/11/2026)"
TF1PH = 'https://www.tf1info.fr/politique/elections/presidentielle/en-direct-presidentielle-2027-crise-sociale-crise-lyceenne-de-nombreux-candidats-de-villepin-lisnard-riner-glucksmann-le-pen-melenchon-se-pressent-au-congres-des-maires-de-france-les-dernieres-informations-de-ce-mardi-24-novembre-2026-2477741.html'
TF1PH_S = "TF1 Info, entretien d'É. Philippe sur LCI (24/11/2026)"
ATHV = 'https://attalpresident.fr/actualites/gabriel-attal-heure-de-verite-temps-d-avance-france'
ATHV_S = "attalpresident.fr, compte rendu de L'Heure de vérité du 19/11 (24/11/2026)"
# (3a) Le Pen : impôt sur les sociétés à cinq tranches (non chiffrable, hors total)
assert not any(m['id'] == 'is_progressif' for m in C['le-pen']['measures']) and M('le-pen', 'production')['theme'] == 'fiscalite'
ADD('le-pen', {'id': 'is_progressif', 'theme': 'fiscalite', 'title': 'Impôt sur les sociétés à cinq tranches',
  'proposal': ("Barème progressif de l'impôt sur les sociétés à cinq tranches, « comme l'impôt sur le revenu » ; pour les plus grandes entreprises, "
               "une tranche supérieure au taux actuel, en échange de la suppression de leur surtaxe (LCI, 25/11/2026) ; taux et seuils non publiés."),
  'claimed': "Impôt des très petites entreprises de 14 à 10,8 Md€, des PME de 19,2 à 16,2 Md€ (chiffres de la candidate, 25/11/2026)", 'claimed_md': None,
  'estimates': [{"source": BFMIS_S, "year": 2026, "value": "« " + CIT_IS5 + " » ; « " + CIT_IS5N + " »", "low_md": None, "high_md": None, "url": BFMIS}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi de finances ; taux et seuils non publiés ; " + FNP + ".",
  'claude': {'id': 'is_progressif', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'nc': True,
    'formula': "Non chiffrable : taux et seuils des cinq tranches non publiés",
    'inputs': [{"label": "Proposition (25/11/2026)", "value": "« " + CIT_IS5 + " » ; « " + CIT_IS5N + " »", "source": BFMIS_S, "url": BFMIS},
               {"label": "Effets annoncés par la candidate", "value": "« l'impôt payé par les très petites entreprises passerait de 14 à 10,8 milliards d'euros, et celui des PME de 19,2 à 16,2 milliards »", "source": BFMIS_S, "url": BFMIS},
               {"label": "Grandes entreprises", "value": "« elle a reconnu qu'elles auraient \"une tranche qui est supérieure à celle qui existe actuellement\". En échange, elle promet de supprimer la surtaxe d'impôt sur les sociétés des grands groupes »", "source": BFMIS_S, "url": BFMIS},
               {"label": "Droit en vigueur", "value": "« Hors surtaxe, l'impôt sur les sociétés est pour l'heure de 25%, avec un taux réduit de 15% sur les 42.500 premiers euros de bénéfice des entreprises de moins de 10 millions d'euros de chiffre d'affaires. »", "source": BFMIS_S, "url": BFMIS}],
    'note': ("Chiffres du camp : −3,2 Md€ pour les très petites entreprises (de 14 à 10,8 Md€) et −3,0 Md€ pour les PME (de 19,2 à 16,2 Md€) ; "
             "l'effet de la tranche supérieure au taux actuel pour les plus grandes entreprises et celui de la fin de leur surtaxe ne sont pas publiés : "
             "aucun total annoncé, donc aucune fourchette indicative. La suppression de la CFE, que la candidate ajoute à cette réforme pour annoncer "
             "6 Md€ aux très petites entreprises, est comptée dans la fiche « Fin des impôts de production ».")}})
# (3a, suite) Mélenchon : même type de mesure, même forme (fiche non chiffrable, hors total ; la ligne « IS progressif » sort de la liste)
LFIB = 'https://melenchon2027.fr/wp-content/uploads/2026/10/Comment-nous-allons-remettre-de-l-ordre-dans-les-comptes-publics.pdf'
LFIB_S = "La France insoumise, « Comment nous allons remettre de l'ordre dans les comptes publics » (note budgétaire pour 2027)"
CIT_ISM = ("Refonder l’impôt sur les sociétés pour établir l’égalité devant l’impôt entre petites et moyennes entreprises (PME) et grands groupes ; "
           "instaurer un barème progressif et moduler l’impôt selon l’usage des bénéfices afin d’encourager leur réinvestissement plutôt que la "
           "distribution de dividendes")
CIT_ISMT = "Le taux implicite d’imposition à l’impôt sur les sociétés est de près de 24 % pour les PME contre 14,7 % pour les grandes entreprises."
CIT_ISMB = "Nous reviendrons sur cette injustice, et cette perte de recettes de l’État, via une réforme de l’impôt sur les sociétés (3 milliards)"
assert not any(m['id'] == 'is_progressif' for m in C['melenchon']['measures']) and M('melenchon', 'niches')['theme'] == 'fiscalite'
ADD('melenchon', {'id': 'is_progressif', 'theme': 'fiscalite', 'title': 'Impôt sur les sociétés progressif',
  'proposal': ("Barème progressif de l'impôt sur les sociétés, pour « l'égalité devant l'impôt » entre PME et grands groupes ; impôt modulé selon "
               "l'usage des bénéfices, pour encourager leur réinvestissement plutôt que la distribution de dividendes (programme du 6/11/2026) ; "
               "taux et seuils non publiés."),
  'claimed': "+3 Md€ (budget de La France insoumise, 14/10/2026)", 'claimed_md': 3,
  'estimates': [{"source": SRC_LV, "year": 2026, "value": "« " + CIT_ISM + " »", "low_md": None, "high_md": None, "url": LV_ECO2},
                {"source": LFIB_S, "year": 2026, "value": "« " + CIT_ISMB + " »", "low_md": None, "high_md": None, "url": LFIB}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Par la loi de finances ; taux et seuils non publiés.",
  'claude': {'id': 'is_progressif', 'central': 0, 'low': 0, 'high': 0, 'method': 'nc', 'nc': True,
    'formula': "Non chiffrable : taux et seuils du barème non publiés",
    'inputs': [LVIN("Proposition (programme du 6/11/2026)", CIT_ISM, LV_ECO2),
               {"label": "Constat du camp (14/10/2026)", "value": "« " + CIT_ISMT + " »", "source": LFIB_S, "url": LFIB},
               {"label": "Recette annoncée par le camp (14/10/2026)", "value": "« " + CIT_ISMB + " »", "source": LFIB_S, "url": LFIB}],
    'note': ("Chiffre du camp : +3 Md€ de recettes (budget du 14/10/2026) ; ni taux ni seuils publiés, dans ce budget comme dans le programme : "
             "aucune fourchette indicative. Une recette n'est comptée qu'avec un chiffrage indépendant ou un paramètre publié (règle commune).")}})
MISS('melenchon', "IS progressif, pension minimale au niveau du SMIC", "pension minimale au niveau du SMIC")
assert not re.search(r"\bIS progressif\b", _nb(C['melenchon']['claude_total']['missing']))
assert [(c, m['verdict'], m['claude']['nc'], m['claude']['formula'].startswith("Non chiffrable : taux et seuils")) for c in ('le-pen', 'melenchon')
        for m in [M(c, 'is_progressif')]] == [('le-pen', 'faisable', True, True), ('melenchon', 'faisable', True, True)]
# (3b) Le Pen : réforme territoriale (fiche « etat »)
m = M('le-pen', 'etat'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (0.26, 0, 1.06) and m['verdict'] == 'sous_conditions'
_a = "fin des intercommunalités et métropoles."; assert m['proposal'].endswith(", " + _a), m['proposal']
m['proposal'] = m['proposal'][:-len(_a)] + ("intercommunalités au libre choix des maires (adhésion et sortie), conseiller territorial commun aux départements et "
                                            "aux régions dès les élections locales de 2028, loi-cadre de « démétropolisation » (discours du 24/11/2026).")
_a = "Fin des intercommunalités et des métropoles : libre administration des collectivités"; assert m['obstacle'].startswith(_a + " ; agences :"), m['obstacle']
m['obstacle'] = m['obstacle'].replace(_a, "Intercommunalités au libre choix des maires et conseiller territorial : par la loi ; effectifs des collectivités : décidés par elles (libre administration)")
m['estimates'].append({"source": LAREP_S, "year": 2026, "value": "« " + CIT_LPT + " »", "low_md": None, "high_md": None, "url": LAREP})
k['inputs'].append({"label": "Réforme territoriale (24/11/2026)", "value": "« " + CIT_LPT + " »", "source": LAREP_S, "url": LAREP})
k['note'] += (" Réforme territoriale présentée par la candidate le 24/11/2026 (discours devant des maires, cité par l'AFP) : les maires libres d'adhérer à "
              "une intercommunalité ou d'en sortir, conseiller territorial commun aux départements et aux régions, élu au scrutin proportionnel à un tour "
              "avec prime majoritaire, dès les élections locales de 2028, loi-cadre de « démétropolisation » dans les premiers mois du mandat ; aucun "
              "montant publié : chiffrage inchangé.")
assert not re.search(r"[Ff]in des intercommunalités|intercommunalités et métropoles", json.dumps([C['le-pen']['measures'], C['le-pen']['claude_total'], C['le-pen']['total'], C['le-pen']['sim']], ensure_ascii=False))
assert (k['central'], k['low'], k['high']) == (0.26, 0, 1.06) and m['verdict'] == 'sous_conditions'
# (4a) Mélenchon : petite enfance, calendrier publié
CIT_PE5 = "Créer un service public unique d’accueil de la petite enfance et ouvrir 500 000 places en crèche et modes de garde adaptés dans les cinq ans"
m = M('melenchon', 'petite_enfance'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-3.7, -7.2, -2.1)
_a = "ouverture progressive de 500 000 places d'accueil"; assert m['proposal'].count(_a) == 1
m['proposal'] = m['proposal'].replace(_a, "ouverture de 500 000 places d'accueil dans les cinq ans")
_a = "plan progressif sans date → 70 % en 2030 : 3,0"; assert k['formula'].count(_a) == 1
k['formula'] = k['formula'].replace(_a, ("plan « dans les cinq ans » (plan « féminisme », lu le 26/11/2026), soit la fin du mandat → 70 % en 2030, comme un plan "
                                         "sans date (règle commune) : 3,0"))
m['estimates'].append({"source": PFEM_S, "year": 2026, "value": "« " + CIT_PE5 + " »", "low_md": None, "high_md": None, "url": PFEM})
k['inputs'].insert(2, {"label": "Calendrier publié (plan « féminisme »)", "value": "« " + CIT_PE5 + " »", "source": PFEM_S, "url": PFEM})
assert (k['central'], k['low'], k['high']) == (-3.7, -7.2, -2.1) and 'sans date →' not in k['formula']
# (4b) Mélenchon : violences sexistes et sexuelles, violences faites aux enfants (calendrier, montants inchangés)
CIT_VSS = ("Dès la première année de mandat, dans le cadre du budget rectificatif, nous allouerons a minima les 3 milliards d’euros de budget demandés "
           "par les associations.")
CIT_VE = "Nous y allouerons les 2 milliards d’euros de budget complémentaires pour lutter contre les violences faites aux enfants."
m = M('melenchon', 'vss'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-2.6, -2.6, -2.1) and not k.get('note')
m['estimates'].append({"source": PFEM_S, "year": 2026, "value": "« " + CIT_VSS + " »", "low_md": None, "high_md": None, "url": PFEM})
k['note'] = ("Plan « féminisme » (site de campagne, lu le 26/11/2026) : les 3 Md€ sont alloués « dès la première année de mandat, dans le cadre du budget "
             "rectificatif », avec une loi de lutte contre le sexisme et les violences faites aux femmes et aux enfants ; montant et chiffrage inchangés.")
m = M('melenchon', 'violences-enfants'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-2.0, -2.0, -2.0)
m['estimates'].append({"source": PFEM_S, "year": 2026, "value": "« " + CIT_VE + " »", "low_md": None, "high_md": None, "url": PFEM})
k['note'] += (" Plan « féminisme » (site de campagne, lu le 26/11/2026) : les 2 Md€ sont redits, dans la loi de lutte contre le sexisme et les violences "
              "faites aux femmes et aux enfants ; montant et chiffrage inchangés.")
# (4c) Mélenchon : congé d'accueil de l'enfant
CIT_CA = ("Remplacer les congés paternité et congés maternité actuels par un congé d’accueil de l’enfant identique et obligatoire pour les deux parents, "
          "d’une durée de 20 semaines par parent et revaloriser la Prestation partagée d’éducation de l’enfant (PreParE)")
m = M('melenchon', 'conge_accueil'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-4.0, -4.0, -4.0)
m['estimates'].append({"source": PFEM_S, "year": 2026, "value": "« " + CIT_CA + " »", "low_md": None, "high_md": None, "url": PFEM})
k['note'] += (" Plan « féminisme » (site de campagne, lu le 26/11/2026) : congé de 20 semaines par parent redit ; prestation partagée d'éducation de "
              "l'enfant (PreParE) revalorisée, sans montant publié : non comptée.")
# (4d) Mélenchon : le reste des plans « féminisme » et « mer », sans coût publié (même règle que le plan « pauvreté » du 16/11)
_t = _nb(C['melenchon']['claude_total']['missing'])
assert _t.count("allocation de soutien familial déconjugalisée et revalorisée, pensions alimentaires défiscalisées") == 1 and _t.count("nationalisations et retours sur privatisations") == 1
MISS_ADD('melenchon', "plan « féminisme » (site de campagne, lu le 26/11/2026), coûts non publiés : aide financière d'urgence aux victimes de violences "
         "conjugales portée à 1 337 € par mois au moins, IVG, contraception et protections périodiques gratuites, arrêt menstruel avec maintien du "
         "salaire, majoration des allocations familiales rétablie à 14 ans, aide médicale d'État intégrée au régime général de la Sécurité sociale "
         "(allocation de soutien familial et pensions alimentaires redites, déjà listées) ; prime compensatoire d'au moins 10 % du salaire brut "
         "quand l'employeur ne prouve pas l'égalité salariale : à la charge de l'employeur, sans dépense publique publiée ; plan « mer » (25/11/2026), "
         "coûts non publiés : électrification de tous les quais des ports d'ici 2030, flotte stratégique d'environ 1 million de tonnes (contrats "
         "garantis de 15 ans, aides remboursables), fonds national « érosion côtière », au moins 150 M€ de recettes du marché carbone européen "
         "réaffectés à la décarbonation du transport maritime dès 2027 (recette réaffectée, sous 1 Md€) ; nationalisations de l'atelier de "
         "réparation navale de Brest et, « si nécessaire », d'activités de GE Vernova : opérations financières")
# (5) Philippe : un départ à la retraite sur trois non remplacé, redit par le candidat
CIT_PHF = ("Mon objectif est d’intervenir au niveau des 750.000 fonctionnaires qui vont partir à la retraite au cours du prochain quinquennat, afin de "
           "ne recruter que deux fonctionnaire sur trois et donc faire disparaître un poste sur trois » ; « En enlevant 250.000 personnes dans la "
           "fonction publique, on sera au niveau quasiment de 2018.")
m = M('philippe', 'fonction'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (5.1, 3.1, 7.3)
m['estimates'].append({"source": TF1PH_S, "year": 2026, "value": "« " + CIT_PHF + " »", "low_md": None, "high_md": None, "url": TF1PH})
k['inputs'].append({"label": "Objectif redit (24/11/2026)", "value": "« " + CIT_PHF + " »", "source": TF1PH_S, "url": TF1PH})
k['note'] += (" LCI (24/11/2026, cité par TF1 Info) : un départ à la retraite sur trois non remplacé sur 750 000 départs au cours du quinquennat, soit "
              "250 000 postes, pour revenir « au niveau quasiment de 2018 » : objectif redit par le candidat, chiffrage inchangé.")
assert (k['central'], k['low'], k['high']) == (5.1, 3.1, 7.3)
# (6) Attal : lignes non comptées précisées, formation à l'IA
MISS('attal', "classes de moins de 20 élèves, ",
     "classes de moins de vingt élèves en moyenne en primaire d'ici cinq ans, en commençant par l'éducation prioritaire et le CP-CE1-CE2, avec les "
     "moyens libérés par la baisse du nombre d'élèves (site de campagne, mesure annoncée le 25/08/2026 : aucun recrutement publié, non compté), ")
MISS('attal', "suppression d'un échelon de collectivité territoriale (échelon et économie non publiés ; comptée par le camp avec les 100 000 postes)",
     "suppression d'un échelon de collectivité territoriale (échelon non nommé ; le candidat estime le coût des doublons entre collectivités à "
     "10 Md€ par an, site de campagne, 24/11/2026 : chiffre du camp, économie sans chiffrage indépendant ni paramètre publié, non comptée, comme la "
     "ligne « collectivités » du plan de Retailleau ; comptée par le camp avec les 100 000 postes)")
MISS('attal', "aux côtés de l'acquéreur, sa part étant rachetée ou remboursée à la revente (franceinfo, 12/11/2026 ; entretien à Sud Ouest, 11/11/2026 :",
     "aux côtés de l'acquéreur : la banque détient l'autre moitié du bien, que le propriétaire peut acquérir une fois son premier emprunt remboursé "
     "(site de campagne, 23/11/2026 ; part rachetée ou remboursée à la revente selon l'entretien à Sud Ouest du 11/11/2026 ; franceinfo, 12/11/2026 :")
MISS_ADD('attal', "soutien à l'apprentissage « rétabli » (site de campagne, 23/11/2026 : montant et champ non publiés ; même lecture que l'aide de 6 000 € "
         "par apprenti de Retailleau et les chèques apprentissage de Le Pen)")
assert "collectivités 10" in _nb(C['retailleau']['claude_total']['missing']) and "chèques apprentissage" in _nb(C['le-pen']['claude_total']['missing'])
CIT_AIA = "Je veux qu’on se dise que dans les 3 ans qui viennent, on va former 30 millions de Français à l’intelligence artificielle."
m = M('attal', 'ia'); k = m['claude']; assert k.get('nc') and (k['central'], k['low'], k['high']) == (0, 0, 0)
m['estimates'].append({"source": ATHV_S, "year": 2026, "value": "« " + CIT_AIA + " »", "low_md": None, "high_md": None, "url": ATHV})
_a = "sans coût publié, non compté."; assert k['note'].endswith(_a)
k['note'] += (" Horizon publié le 24/11/2026 (site de campagne, citation du candidat) : « dans les 3 ans qui viennent, on va former 30 millions de Français "
              "à l'intelligence artificielle » ; toujours sans coût publié.")
D['asof'] = '26 novembre 2026'

# --- review 63 : SMIC au 1er décembre 2026, valeur commune (26/11/2026) ; registre S274, S299 (résolus)
# Décret n° 2026-1082 du 25/11/2026 (service-public.gouv.fr, actualité du 26/11/2026, relue le 26/11) : +1,6 % au 1/12/2026 ; 12,51 € brut de l'heure
# (12,31), 1 897,35 € brut par mois (1 867,02), 1 501,94 € net (1 477,93). Règle écrite au registre : la valeur commune change pour les 8 le même
# jour, à la parution du décret. Tout ce qui en dépend est recalculé ici avec les mêmes formules (la valeur de data/statu_quo.json reste celle de
# juin 2026 : les blocs précédents s'y réfèrent) :
# (1) situation de départ et simulateur : SMIC net 1 501,94 € ; le SMIC porté à 1 700 € net (Mélenchon, Glucksmann) rapporte 198 € par mois au lieu
#     de 222 ; plafond des aides à 70 % du SMIC (Retailleau) et calculs au prorata sous le SMIC : au nouveau montant, par le simulateur ;
#     exonération des moins de 30 ans jusqu'à 4 SMIC (Le Pen) : 6 008 € par mois au lieu de 5 912 ; quiz : « environ +200 € par mois au niveau du
#     SMIC » au lieu de « +220 € » (data/quiz_plain.json, même texte pour les deux candidats) ;
# (2) Mélenchon, SMIC à 1 700 € net : +13,2 % au lieu de +15,0 % → 19 × 13,2/13,2 = −19,0 (bornes de l'étude, 17 à 21, dans la même proportion) ;
#     masse salariale publique 3,7, dont 10/13,2 couverts par les +10 % du point d'indice (règle du plancher) : 2,8 retirés → −16,2 (−18,2 ; −14,3) ;
# (3) Glucksmann, SMIC à 1 700 € net « CSG réformée comprise » (2 039,7 € brut, inchangé) : +7,50 % de brut au lieu de +9,25 % → 19 × 7,5/13,2 =
#     −10,8 ; bornes dans les mêmes proportions que Mélenchon ;
# (4) Mélenchon, bornes « au SMIC net actuel » : service citoyen −11,4 (−11,2), AAH −6,5 (−6,1) ; valeurs centrales inchangées (SMIC du programme).
# Rien d'autre ne dépend du montant du SMIC dans les fiches (contrôle sur les données publiées : seuils « 2 SMIC », « 3 SMIC », « 75 % du SMIC »
# cités sans montant).
SMICD = 'https://www.service-public.gouv.fr/particuliers/actualites/A17008'
SMICD_S = "Service-public.gouv.fr, « Quelle revalorisation pour le Smic à compter du 1er décembre ? » (26/11/2026)"
SMIC_IN = {"label": "SMIC au 1er décembre 2026", "value": "12,51 € brut de l'heure ; 1 897,35 € brut et 1 501,94 € net par mois (décret n° 2026-1082 du 25 novembre 2026)",
           "source": SMICD_S, "url": SMICD}
assert SQ['smic_net'] == 1477.93
SQ['smic_net'] = 1501.94; SQ['smic_url'] = SMICD
SMIC_BRUT = 1897.35
# (1) Le Pen, simulateur : exonération des moins de 30 ans jusqu'à 4 SMIC
spl = C['le-pen']['sim']; assert spl['ir_exempt_max'] == 5912
spl['ir_exempt_max'] = round(4 * SQ['smic_net']); assert spl['ir_exempt_max'] == 6008
# (2) Mélenchon, SMIC à 1 700 € net
m = M('melenchon', 'smic'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-18.8, -21.1, -16.6) and C['melenchon']['sim']['smic_net'] == 1700
pm = round((1700 / SQ['smic_net'] - 1) * 100, 1); gm = round(-19 * pm / 13.2, 1); gl, gh = round(gm * 23.9 / 21.6, 1), round(gm * 19.4 / 21.6, 1)
pub = round(3.7 * pm / 13.2, 1); cv = round(pub * 10 / pm, 1); assert (pm, gm, gl, gh, pub, cv) == (13.2, -19.0, -21.0, -17.1, 3.7, 2.8), (pm, gm, gl, gh, pub, cv)
k.update(central=round(gm + cv, 1), low=round(gl + cv, 1), high=round(gh + cv, 1)); assert (k['central'], k['low'], k['high']) == (-16.2, -18.2, -14.3)
k['formula'] = ("Base SMIC au 1/12/2026 (1 501,94 € net, décret du 25/11/2026) : 1 700 € = +13,2 % ; Montaigne ≈ 19 Md€ pour +13,2 % → 19 × 13,2/13,2 = "
                "−19,0 Md€ ; dont masse salariale publique 3,7 (agents au SMIC ou juste au-dessus, tableau de l'étude), déjà couverte aux trois quarts par "
                "les +10 % du point d'indice comptés dans leur propre fiche (règle du plancher : traitement d'un agent = le plus élevé du SMIC relevé et du "
                "traitement relevé par le point, jamais la somme) : 3,7 × 10/13,2 ≈ 2,8 retirés → −16,2 ; bornes : fourchette de l'étude (17 à 21 Md€) dans "
                "la même proportion, −21,0 et −17,1, décalées d'autant")
_i = [i for i, e in enumerate(k['inputs']) if e['label'] == "SMIC au 1er juin 2026"]; assert len(_i) == 1; k['inputs'][_i[0]] = dict(SMIC_IN)
# (3) Glucksmann, SMIC à 1 700 € net « CSG réformée comprise »
m = M('glucksmann', 'smic'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-13.3, -14.7, -11.9) and C['glucksmann']['sim']['smic_net'] == 1700
sb = round((2039.7 / SMIC_BRUT - 1) * 100, 2); sc = round(-19 * sb / 13.2, 1); assert (sb, sc) == (7.5, -10.8), (sb, sc)
k.update(central=sc, low=round(sc * 23.9 / 21.6, 1), high=round(sc * 19.4 / 21.6, 1)); assert (k['low'], k['high']) in ((-11.9, -9.7), (-12.0, -9.7)), (k['low'], k['high'])
_a = ("Base SMIC juin 2026 : 1 867,02 € brut (1 477,93 € net) ; 1 700 € net « CSG réformée comprise » = 2 039,7 € brut (formule de la campagne), soit "
      "+9,25 % de salaire brut ; Montaigne ≈ 19 Md€ pour +13,2 % → 19 × 9,25/13,2 ≈ −13,3 Md€ (même calcul que Mélenchon, 1 700 € net sans baisse de "
      "CSG : +15,0 %) ; bornes dans les mêmes proportions que Mélenchon"); assert _nb(k['formula']) == _a, k['formula']
k['formula'] = ("Base SMIC au 1/12/2026 : 1 897,35 € brut (1 501,94 € net, décret du 25/11/2026) ; 1 700 € net « CSG réformée comprise » = 2 039,7 € brut "
                "(formule de la campagne), soit +7,50 % de salaire brut ; Montaigne ≈ 19 Md€ pour +13,2 % → 19 × 7,50/13,2 ≈ −10,8 Md€ (même calcul que "
                "Mélenchon, 1 700 € net sans baisse de CSG : +13,2 %) ; bornes dans les mêmes proportions que Mélenchon")
_i = [i for i, e in enumerate(k['inputs']) if e['label'] == "SMIC au 1er juin 2026"]; assert len(_i) == 1; k['inputs'][_i[0]] = dict(SMIC_IN)
# (4) Mélenchon, bornes « au SMIC net actuel » : service citoyen, AAH (valeurs centrales au SMIC du programme, inchangées)
m = M('melenchon', 'service_citoyen'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-12.8, -17.8, -11.2)
sh = round(-790000 * 9 * (SQ['smic_net'] + 100) / 1e9, 1); assert sh == -11.4, sh
_a = "borne haute : SMIC net actuel (1 477,93 €) → −11,2"; assert _nb(k['formula']).count(_a) == 1
k['formula'] = _nb(k['formula']).replace(_a, "borne haute : SMIC net actuel (1 501,94 € au 1/12/2026) → −11,4"); k['high'] = sh
m = M('melenchon', 'aah'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-9.3, -9.3, -6.1)
ap = round((SQ['smic_net'] / 1041.59 - 1) * 100, 1); ah = round(-14.681 * (SQ['smic_net'] / 1041.59 - 1), 1); assert (ap, ah) == (44.2, -6.5), (ap, ah)
_a = "borne haute au SMIC net actuel (1 477,93 €, +41,9 %) : −6,1"; assert _nb(k['formula']).count(_a) == 1
k['formula'] = _nb(k['formula']).replace(_a, "borne haute au SMIC net actuel (1 501,94 € au 1/12/2026, +44,2 %) : −6,5"); k['high'] = ah
# contrôle : plus aucune fiche ni aucun réglage du simulateur ne cite l'ancien montant
_blob = _nb(json.dumps([[c0['measures'], c0['sim'], c0['claude_total']] for c0 in D['candidates']], ensure_ascii=False))
assert not re.search(r"1 477,93|1477\.93|1 867,02|SMIC juin 2026|1er juin 2026|\b5912\b", _blob), re.search(r"1 477,93|1477\.93|1 867,02|SMIC juin 2026|1er juin 2026|\b5912\b", _blob)

# --- review 64 : revue du 27/11 (27/11/2026) ; registre S426, S427, S429 (résolus), S279, S317, S422, S425, S428, S432 (mis à jour), S433 à S437
# Décisions du 27/11 (délégation du porteur, règles communes appliquées aux faits vérifiés ; veille du 26/11 après-midi au 27/11, sources
# ouvertes du 26 au 27/11). Aucun total ne change. Vie quotidienne et quiz : life.py (review 61).
# (1) Sondages (data/sondages.json, règle de « review 19 ») : moyenne au 27/11 ; OpinionWay pour CNews (25-26/11, notice 10400, une seule
#     hypothèse) remplace la vague du 10 au 12/11 (notice 10371) ; notice 10401 (Odoxa pour Backbone et Le Figaro, comparaison de deux
#     personnalités, sans intentions de vote) dans « exclus ». Glucksmann et Philippe à égalité exacte (10,65) : l'ordre suit la liste de départ
#     (tri stable), règle non écrite, point à trancher au registre (S433).
# (2) Philippe, programme « Santé » (site de campagne, 26/11) : aucune ligne chiffrable d'au moins 1 Md€ avec un paramètre et une base
#     officielle (même règle que les plans de Mélenchon du 16 et du 26/11) : liste non comptée ; obligation de solidarité et vaccinations :
#     sans dépense publique publiée ; agences sanitaires divisées par deux : missions reprises, 0 (règle commune des agences) ; recettes d'autres
#     branches réaffectées à l'Assurance maladie : transfert entre administrations, sans effet sur le solde public.
# (3) Zemmour, « Objectif Élysée 2027 » (CNews et Europe 1, 26/11 ; compte rendu d'Europe 1, citations directes) :
#     - retraites : 64 ans puis 65 ans à partir de 2032 (le texte « non tranché » est remplacé) ; capitalisation pour les personnes nées après
#       1980, « en 20 ou 30 ans » : part des cotisations transférée et coût de transition non publiés, rien de plus compté (même règle que
#       Lisnard) ; chiffrage inchangé (65 ans après 2030) ;
#     - assurance chômage (12 mois au lieu de 18, 75 % puis 50 % du salaire, trois mois de travail pour un mois d'indemnisation, ruptures
#       conventionnelles exclues ; « 30 milliards » selon le candidat) : nouvelle fiche à chiffrer avec les sources de l'Unédic, comme celles de
#       Philippe et de Retailleau (S434) ; suppression des droits de « transmissions par voie directe » (« 8 milliards ») : champ plus étroit que la
#       fiche « Fin des droits de succession » (16,0), à recalculer sur une base officielle de la ligne directe (S435) ; registre, prochaine passe.
# (4) Attal (silence de l'administration valant accord, recours limités à 18 mois) : sans coût ; Vie quotidienne seulement.
# (5) Le Pen, Mélenchon, Glucksmann, Lisnard, Retailleau : registre seulement (aucune mesure nouvelle chiffrable ; Lisnard, entretien au Figaro
#     Magazine du 26/11 lu dans ses reprises, S436).
MISS_ADD('philippe', "programme « Santé » (site de campagne, 26/11/2026), coûts non publiés : 14 000 médecins formés par an, 20 000 assistants médicaux "
         "et 10 000 infirmiers en pratique avancée recrutés, bilans de santé mentale à l'école à six et à douze ans, centres d'intervention précoce "
         "pour les adolescents dans chaque région, au moins un centre mobile de dépistage du cancer du sein par région et deux fois plus de maisons "
         "des femmes, assistant médical fondé sur l'IA gratuit pour chaque Français, plan d'investissement hospitalier ; obligation de solidarité des "
         "médecins et vaccinations obligatoires : sans dépense publique publiée ; agences et opérateurs sanitaires (19) divisés par deux : missions "
         "reprises, 0 (règle commune des agences) ; recettes d'autres branches réaffectées à l'Assurance maladie : transfert entre administrations, "
         "sans effet sur le solde public")
E1Z = 'https://www.europe1.fr/politique/en-direct-primaire-pouvoir-dachat-fiscalite-ecole-ce-quil-faut-retenir-de-lemission-objectif-elysee-2027-avec-eric-zemmour-1245655'
E1Z_S = "Europe 1, « Objectif Élysée 2027 » avec É. Zemmour (CNews et Europe 1, 26/11/2026)"
CIT_ZR = ("Pour les gens nés avant 1980, ils ne passent jamais à la capitalisation, c'est trop tard. Ceux nés après 1980, on passe petit à petit à la "
          "capitalisation. On a un plan de baisse des dépenses et c'est comme ça qu'on va le financer.")
m = M('zemmour', 'retraites'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (1.8, 1.8, 5.8)
_a = "Âge légal à 64 ou 65 ans (non tranché), développement progressif de la capitalisation."; assert _nb(m['proposal']) == _a, m['proposal']
m['proposal'] = ("Âge légal à 64 ans, puis 65 ans à partir de 2032 ; passage progressif à la capitalisation, « en 20 ou 30 ans », pour les personnes nées "
                 "après 1980 (26/11/2026).")
_a = "âge retenu (64 ou 65 ans) non tranché ; "; assert _nb(m['obstacle']).count(_a) == 1, m['obstacle']
m['obstacle'] = _nb(m['obstacle']).replace(_a, "")
_a = "que l'âge retenu soit 64 ou 65 ans ; 65 ans après les 64 ans : effet à partir de 2032"; assert _nb(k['formula']).count(_a) == 1, k['formula']
k['formula'] = _nb(k['formula']).replace(_a, "65 ans à partir de 2032 (annoncé le 26/11/2026) : effet après 2030")
m['estimates'].append({"source": E1Z_S, "year": 2026, "value": "« il propose 64 ans puis 65 ans à partir de 2032 » (Europe 1) ; « " + CIT_ZR + " »",
                       "low_md": None, "high_md": None, "url": E1Z})
k['note'] += (" CNews et Europe 1 (26/11/2026) : 64 ans puis 65 ans à partir de 2032 ; passage « petit à petit » à la capitalisation pour les personnes nées "
              "après 1980, « en 20 ou 30 ans », financé par « un plan de baisse des dépenses » : part des cotisations transférée, calendrier et coût de "
              "transition non publiés, rien de plus compté (même règle que la capitalisation de Lisnard).")
assert (k['central'], k['low'], k['high']) == (1.8, 1.8, 5.8)
D['asof'] = '27 novembre 2026'

# --- review 65 : égalité des sondages, assurance chômage et succession de Zemmour (27/11/2026) ; registre S433, S434, S435 (résolus)
# (1) Sondages, départage d'une égalité exacte (décision du porteur du 27/11, S433) : l'ordre de la mise à jour précédente est gardé
#     (data/sondages.json, « ordre_precedent » = ordre affiché avant le changement de vagues, à recopier à chaque mise à jour). Au 27/11 :
#     Philippe et Glucksmann à 10,65, Philippe devant comme le 26/11.
# (2) Zemmour, assurance chômage (« Objectif Élysée 2027 », CNews et Europe 1, 26/11, citation directe) : 12 mois au plus au lieu de 18 ; trois
#     mois de travail pour un mois d'indemnisation ; 75 % du salaire au début, 50 % à la fin ; ruptures conventionnelles exclues ; « 30 milliards »
#     selon le candidat (chiffre du camp, hors calcul). Aucun chiffrage indépendant de cet ensemble : calcul ascendant sur les estimations de
#     l'Unédic, mêmes sources que Philippe et Retailleau :
#     - durée : aujourd'hui 0,75 jour indemnisé par jour travaillé (décret du 26/01/2023), demain 1/3 : −55,6 % pour chaque droit ; la baisse de
#       25 % de 2023 vaut 4,2 Md€ d'allocations par an en régime de croisière (Unédic, février 2023 ; les 0,3 Md€ de retraite complémentaire sont
#       un transfert, non comptés, comme chez Retailleau et Attal) → 4,2 × 55,6/25 ≈ 9,3 (période de référence de 24 mois inchangée : 8 mois au
#       plus) ; plancher : 18 → 12 mois seuls, ≈ 6 Md€ (Unédic, 2024, via Public Sénat, même source que Philippe) ; valeur centrale : milieu, 7,7,
#       à défaut de répartition publiée des durées d'affiliation ; borne basse 6,0 ; droits de 12 mois au plus : régime de croisière atteint avant
#       2030 pour une mise en œuvre en 2028 ;
#     - ruptures conventionnelles : 9,1 Md€ de dépenses en 2029 (Unédic, février 2026), réduites comme le reste (× (1 − 9,3/36) ; 36 Md€
#       d'allocations par an, 9 Md€ au 3e trimestre 2025, Unédic) ≈ 6,7, en borne haute seulement, avant tout report vers les licenciements (non
#       documenté) : même règle que Retailleau (borne haute 9,3 + 6,7 = 16,0) ;
#     - dégressivité (75 % puis 50 %, contre 57 %) : calendrier non publié, effet non compté ; ordre de grandeur en note.
#     Verdict et obstacle des autres fiches d'assurance chômage (convention agréée, décret faute d'accord, ou loi) : faisable. Quiz : mêmes
#     « Pour » et « Contre » que Philippe et Retailleau (même type). Simulateur : 12 mois au plus avant 53 ans, plus d'indemnisation après une
#     rupture conventionnelle ; la règle des trois mois et la dégressivité en note.
# (3) Zemmour, succession : « transmissions par voie directe » (Europe 1, 26/11) : même mesure que Lisnard, même calcul (Cour des comptes 2024,
#     annexe 7 : ligne directe 53 % des droits) : 16,0 × 53 % ≈ −8,5 ; borne basse −16,0 (suppression de tous les droits de succession, version
#     du site et du discours de Toulon) ; borne haute −8,5 ; donations en ligne directe : part non publiée, non comptées, comme chez Lisnard.
# 1
ORD = sorted(ORD, key=lambda i: (-round(MOY[i], 9), SG['ordre_precedent'].index(i)))
assert sorted(SG['ordre_precedent']) == sorted(ORD)
D['candidates'].sort(key=lambda c: ORD.index(c['id']))
# 2
CIT_ZCH = ("La réforme du chômage va rapporter 30 milliards. Au lieu de 18 mois d'indemnisation, on réduit à un an. Au lieu que ce soit 57% du salaire, "
           "on commence à 75 pour finir à 50. Et au lieu d'un mois de travail pour un mois de chômage, il faudra trois mois de travail pour un mois de "
           "chômage. Et enfin, nous supprimons la prise en compte par le chômage des ruptures conventionnelles.")
UN23 = 'https://www.unedic.org/storage/uploads/2023/07/19/Effets-de-ladaptation-des-rgles-dassurance-chmage--la-conjoncture---synthse_uid_64b7e3c56ad39.pdf'
UN23_S = "Unédic, « Effets de l'adaptation des règles d'assurance chômage à la conjoncture », synthèse (février 2023)"
PS_UN = 'https://www.publicsenat.fr/actualites/emploi/assurance-chomage-la-reforme-pourrait-affecter-jusqua-un-tiers-des-allocataires-selon-lunedic'
def _in(cid, mid, lab): return next(dict(x) for x in M(cid, mid)['claude']['inputs'] if x['label'] == lab)
IN_DEP = _in('philippe', 'chomage', "Dépenses d'indemnisation"); IN_RC = _in('retailleau', 'chomage', "Dépenses après rupture conventionnelle")
assert not any(m['id'] == 'chomage' for m in C['zemmour']['measures'])
_red = round(1 - (1 / 3) / 0.75, 3); _hi = round(4.2 * _red / 0.25, 1); _lo = 6.0; _c = round((_hi + _lo) / 2, 1); _rc = round(9.1 * (1 - _hi / 36), 1)
assert (_red, _hi, _c, _rc) == (0.556, 9.3, 7.7, 6.7), (_red, _hi, _c, _rc)
_dg = round((36 - _c) * (62.5 / 57 - 1), 1); assert _dg == 2.7, _dg
ADD('zemmour', {'id': 'chomage', 'theme': 'travail', 'title': 'Assurance chômage : un an au plus, trois mois de travail pour un mois',
  'proposal': ("Indemnisation de 12 mois au plus (contre 18) ; trois mois de travail pour un mois d'indemnisation ; allocation à 75 % du salaire au début, "
               "50 % à la fin (57 % aujourd'hui) ; plus d'indemnisation après une rupture conventionnelle (26/11/2026)."),
  'claimed': "30 Md€ d'économies (candidat, CNews et Europe 1, 26/11/2026)", 'claimed_md': 30,
  'estimates': [{"source": E1Z_S, "year": 2026, "value": "« " + CIT_ZCH + " Ça fait 30 milliards d'économies »", "low_md": 30, "high_md": 30, "url": E1Z},
                {"source": UN23_S, "year": 2023, "value": "Durée des droits réduite de 25 % : 4,2 Md€ de moindres allocations par an en régime de croisière (4,5 avec la retraite complémentaire)", "low_md": 4.2, "high_md": 4.2, "url": UN23},
                {"source": "Unédic (via Public Sénat)", "year": 2024, "value": "18 → 12 mois pour les moins de 53 ans : près de 6 Md€", "low_md": 6, "high_md": 6, "url": PS_UN}],
  'consensus': 'divergent', 'verdict': 'faisable', 'obstacle': TCHO + ".",
  'claude': {'id': 'chomage', 'central': _c, 'low': _lo, 'high': round(_hi + _rc, 1), 'method': 'ascendant',
    'formula': ("Durée : 0,75 jour indemnisé par jour travaillé aujourd'hui (décret du 26/01/2023), 1/3 demain : −55,6 % pour chaque droit ; la baisse de 25 % "
                "de 2023 vaut 4,2 Md€ par an en régime de croisière (Unédic) → 4,2 × 55,6/25 ≈ 9,3 (période de référence de 24 mois inchangée : 8 mois au "
                "plus) ; plancher : le seul passage de 18 à 12 mois, ≈ 6,0 (Unédic 2024, même source que Philippe) ; valeur centrale : milieu, 7,7, faute de "
                "répartition publiée des durées de travail des allocataires ; borne basse 6,0. Ruptures conventionnelles exclues : 9,1 Md€ en 2029 (Unédic), "
                "réduits comme le reste (× (1 − 9,3/36), 36 Md€ d'allocations par an : 9 Md€ au 3e trimestre 2025) ≈ 6,7, en borne haute seulement, avant tout report vers les licenciements (non documenté), comme "
                "chez Retailleau : 9,3 + 6,7 = 16,0. Dégressivité : non comptée (calendrier non publié)"),
    'inputs': [{"label": "Proposition (26/11/2026)", "value": "« " + CIT_ZCH + " »", "source": E1Z_S, "url": E1Z},
               {"label": "Durée des droits réduite de 25 % (2023)", "value": "« les moindres dépenses d’allocation atteindraient alors 4,2 Md€, auxquelles s’ajouteront les moindres versements de 0,3 Md€ aux caisses de retraite complémentaire, soit au total 4,5 Md€ »", "source": UN23_S, "url": UN23},
               {"label": "18 → 12 mois", "value": "« une réduction à 12 mois de la durée d’indemnisation (qui est aujourd’hui de 18 mois pour les moins de 53 ans) […] des dépenses réduites de près de 6 milliards pour l’Unédic »", "source": "Public Sénat, d'après une note de l'Unédic (21/05/2024)", "url": PS_UN},
               IN_DEP, IN_RC],
    'note': ("Chiffre du camp (30 Md€) hors calcul. La règle des trois mois de travail pour un mois d'indemnisation réduit chaque droit plus que le plafond de "
             "12 mois, qui ne joue que si la période de référence est allongée à 36 mois (non précisé). Plancher de 6 mois et période de référence : droit "
             "en vigueur gardé. Dégressivité (75 % au début, 50 % à la fin, contre 57 % aujourd'hui) : calendrier non publié, effet non compté ; si la "
             f"baisse était linéaire sur la durée du droit, le taux moyen (62,5 %) dépasserait le taux actuel et coûterait de l'ordre de {_fr(_dg)} Md€ par an "
             "(ordre de grandeur, non compté). Effets sur l'emploi et report vers les minima sociaux non comptés (comme pour toutes les fiches d'assurance "
             "chômage) ; retraite complémentaire : transfert entre administrations, non compté.")}})
C['zemmour']['sim']['chomage_duree'] = {'mois': 12, 'avant': 53, 'rc': 0}
_a = "Pas de mesure annoncée pour les chômeurs français ; un étranger au chômage depuis plus de six mois serait expulsé."; assert _nb(C['zemmour']['sim']['chomeurs']) == _a, C['zemmour']['sim']['chomeurs']
C['zemmour']['sim']['chomeurs'] = ("Trois mois de travail pour un mois d'indemnisation ; allocation à 75 % du salaire au début, 50 % à la fin, calendrier non publié "
                                   "(non calculé ici) ; un étranger au chômage depuis plus de six mois serait expulsé.")
# 3
m = M('zemmour', 'succession'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-16.0, -20.9, -16.0)
CIT_ZSU = "il supprime l'impôt « sur les transmissions par voie directe », ce qui coûte 8 milliards d'euros"
m['title'] = 'Fin des droits de succession en ligne directe'
_a = "Abolir les droits de succession (« la fin des droits de succession », site du candidat) ; "; assert _nb(m['proposal']).startswith(_a), m['proposal']
m['proposal'] = ("Supprimer les droits sur les transmissions en ligne directe (CNews et Europe 1, 26/11/2026 ; « la fin des droits de succession », sans "
                 "précision, sur le site du candidat) ; " + _nb(m['proposal'])[len(_a):])
m['claimed'], m['claimed_md'] = "8 Md€ (candidat, CNews et Europe 1, 26/11/2026)", -8
m['estimates'].append({"source": E1Z_S, "year": 2026, "value": CIT_ZSU, "low_md": -8, "high_md": -8, "url": E1Z})
k.update(central=-8.5, low=-16.0, high=-8.5)
k['formula'] = ("Même mesure et même calcul que Lisnard : droits de succession 2024 exécutés : 16,0 Md€ (Voies et moyens) ; ligne directe : 53 % (Cour des "
                "comptes 2024, annexe 7 : enfants 7,1 Md€ sur 13,4 Md€ de droits ; collatéraux 4,6 ; non-parents 1,4) → 16,0 × 53 % ≈ −8,5 ; borne basse "
                "−16,0 (suppression de tous les droits de succession, version du site et du discours de Toulon) ; borne haute −8,5")
k['inputs'].insert(1, _in('lisnard', 'succession', "Droits par lien de parenté (annexe 7)"))
k['inputs'].append({"label": "Champ précisé (26/11/2026)", "value": CIT_ZSU, "source": E1Z_S, "url": E1Z})
k['note'] = ("Version la plus récente du candidat (CNews et Europe 1, 26/11/2026) : transmissions en ligne directe, « 8 milliards » selon lui (chiffre du camp, "
             "hors calcul) ; le site de campagne (« la fin des droits de succession ») et le discours de Toulon (21/11) ne précisaient pas le champ : borne "
             "basse. Donations en ligne directe (« transmissions ») : part dans les 4,9 Md€ de donations non publiée, non comptées, comme chez Lisnard.")
_h = C['zemmour']['sim']['heritage']; assert len(_h) == 1 and _nb(_h[0]['effet']).startswith("Abolition des droits de succession (site du candidat)")
_h[0]['effet'] = ("Plus de droits de succession en ligne directe (CNews et Europe 1, 26/11/2026) ; la plupart des héritages en ligne directe sous 100 000 € "
                  "par enfant ne sont déjà pas taxés.")

# --- review 66 : suite de la revue du 27/11 (27/11/2026) ; registre S436, S437 (résolus), S428 (mis à jour)
# (1) Lisnard, entretien au Figaro Magazine (26/11, accès payant ; lu dans la reprise d'actu.fr avec l'AFP, citation directe) : titres de séjour
#     « en dessous de 100 000 par an », « green card à la française » : version la plus récente de l'objectif chiffré de la fiche « aides5 »
#     (80 000 entrées légales par an le 27/10 ; « divisés par huit » dans le programme) ; la fiche n'est pas chiffrée sur ce nombre : texte et
#     source seulement. Mineurs (excuse réduite à 20 %, majorité pénale à 16 ans) et peines planchers : déjà affichés ; « il manque 30 000 places
#     de prison » : constat, la fiche « prisons » garde les 20 000 places du programme.
# (2) Zemmour : loi SRU reconfirmée (vidéo de l'émission du 26/11 publiée par le candidat : « Nous allons supprimer la loi SRU ») : la ligne de la
#     liste non comptée n'est plus « non reconfirmée » (même texte que Le Pen et Lisnard) ; Vie quotidienne et quiz : life.py (review 62).
ACTU_L = 'https://actu.fr/politique/election-presidentielle/l-immigration-zero-n-est-ni-faisable-ni-souhaitable-c-est-quoi-le-systeme-de-carte-verte-voulu-par-david-lisnard_65107342.html'
CIT_L100 = "L’enjeu aujourd’hui, c’est d’arriver à avoir des titres de séjour légaux en dessous de 100 000 par an."
m = M('lisnard', 'aides5'); k = m['claude']; _k0 = (k['central'], k['low'], k['high'])
_a = "Objectif de 80 000 entrées légales par an, visas étudiants compris (27/10/2026 ; programme : titres de séjour divisés par huit) ; "; assert _nb(m['proposal']).startswith(_a), m['proposal']
m['proposal'] = ("Titres de séjour « en dessous de 100 000 par an », avec une « green card à la française » (Figaro Magazine, 26/11/2026 ; 80 000 entrées "
                 "légales par an, visas étudiants compris, le 27/10/2026 ; programme : titres de séjour divisés par huit) ; " + _nb(m['proposal'])[len(_a):])
m['estimates'].append({"source": "actu.fr avec l'AFP, entretien de D. Lisnard au Figaro Magazine (26/11/2026)", "year": 2026, "value": "« " + CIT_L100 + " »",
                       "low_md": None, "high_md": None, "url": ACTU_L})
assert (k['central'], k['low'], k['high']) == _k0
MISS('zemmour', "fin des quotas de logements sociaux (article 55 de la loi SRU) : économie qui dépend d'une baisse supposée de la construction, non comptée (programme de 2022, non reconfirmée)",
     "fin des quotas de logements sociaux (article 55 de la loi SRU) : économie qui dépend d'une baisse supposée de la construction, non comptée (reconfirmée le 26/11/2026, CNews et Europe 1)")
# (3) Attal, catalogue du site de campagne (154 pages relues les 26 et 27/11 ; S428) : aucune page n'annonce une dépense ou une recette d'au moins
#     1 Md€ avec un paramètre ou un chiffrage : aucune fiche nouvelle, aucun total changé. Textes complétés avec les paramètres publiés (règle
#     d'or : jalons de 2032 ; immigration : « préférence travail » dans la Constitution, quotas tous les deux ans, mêmes verdicts) ; liste non
#     comptée complétée des mesures à effet budgétaire sans coût publié, même règle que les plans de Mélenchon et le programme « Santé » de
#     Philippe ; géoénergie : 160 M€ par an atteints en doublant les subventions, sur des budgets « sous-consommés » selon le candidat. Vie
#     quotidienne : life.py (review 62).
m = M('attal', 'regle_or'); _a = "zéro déficit en 2037."; assert m['proposal'].endswith(_a), m['proposal']
m['proposal'] = m['proposal'][:-len(_a)] + ("zéro déficit en 2037, après un déficit sous 3 % avant 2032 et l'équilibre de la Sécurité sociale en 2032 (site de campagne, "
                                            "3/07/2026) ; loi de finances rectificative dès les premières semaines du mandat.")
m = M('attal', 'immigration'); _a = "Quotas d'immigration de travail votés par le Parlement, système à points, "; assert m['proposal'].startswith(_a), m['proposal']
m['proposal'] = ("« Préférence travail » inscrite dans la Constitution ; quotas d'immigration de travail votés tous les deux ans par le Parlement, système à "
                 "points (offre d'emploi stable, logement, français, valeurs), " + m['proposal'][len(_a):])
MISS('attal', "arrêts maladie, défense, reste du plan de 150 Md€ non ventilé, dont le frein d'urgence de 20 Md€ (contenu non publié)",
     "arrêts maladie, défense (Livre blanc et revue des programmes d'armement dès 2027, dôme de fer européen, DARPA européenne, fonds d'investissement "
     "dans la défense : budgets non publiés), reste du plan de 150 Md€ non ventilé, « aux deux tiers sur les dépenses sociales » (site de campagne, "
     "3/07/2026), dont le frein d'urgence de 20 Md€ (contenu non publié)")
MISS('attal', "plan d'investissement de 160 M€ par an dans la géothermie (entretien à Sud Ouest, 11/11/2026 : 0,16 Md€, sous 1 Md€)",
     "subventions à la géoénergie doublées pour atteindre 160 M€ par an dès 2027, prises sur des budgets « sous-consommés » selon le candidat (site de "
     "campagne, 25/06/2026 ; entretien à Sud Ouest, 11/11/2026 : 0,16 Md€, sous 1 Md€)")
MISS('attal', "« année blanche » des dépenses de l'État la première année du mandat, Éducation nationale exceptée (",
     "« année blanche » des dépenses de l'État la première année du mandat, Éducation nationale exceptée (le site exclut aussi de l'effort d'économies "
     "les Armées, la Justice et l'Intérieur, 3/07/2026 ; ")
MISS_ADD('attal', "catalogue du site de campagne (relu le 27/11/2026), mesures sans coût publié : Parlement ramené à 350 députés et 200 sénateurs "
         "(« plusieurs centaines de millions d'euros » d'économies par an selon le candidat, sous 1 Md€), corps professionnel des AESH et revalorisation "
         "poursuivie (montant non publié), carte « famille monoparentale » et « droit au répit » des parents seuls (contenu et coût non publiés), places de "
         "prison construites par une loi d'exception en opération d'intérêt national (nombre non publié), plan eau « à euro constant » : bouclier "
         "tarifaire sur l'eau, dépistage des PFAS dans les captages, ministère de l'Eau, 600 M€ de crédits existants redéployés selon le candidat "
         "(400 M€ du Plan eau, 200 M€ du Fonds vert), sans dépense nouvelle publiée")

# --- review 67 : stock du registre (27/11/2026) ; registre S351, S220 (résolus), S362, S370, S140, S335 (mis à jour)
# (1) Zemmour, vidéo de l'émission du 26/11 publiée par le candidat (chaîne @EricZemmourOff) : « 2 millions d'étrangers en moins » sur un quinquennat
#     (26 min) : objectif déjà dans la liste non comptée, source ajoutée (S351) ; pas de ministère de la Remigration (« contrairement à 2022 », la
#     remigration irait au ministère de l'Intérieur, Europe 1) : texte de la fiche et de la liste mis à jour ; « réforme des allocations chômage (non
#     détaillée) » retirée de la liste non comptée : chiffrée depuis le 27/11 (fiche « chomage », review 65). Trois filières au collège (S362) et
#     audiovisuel public (S370) : absents de l'émission, points gardés ouverts.
m = M('zemmour', 'remigration'); _a = " ; ministère de la Remigration."; assert m['proposal'].endswith(_a), m['proposal']
m['proposal'] = m['proposal'][:-len(_a)] + (" ; remigration confiée au ministère de l'Intérieur, sans ministère dédié (26/11/2026) ; objectif de 2 millions "
                                            "d'étrangers en moins sur le quinquennat.")
MISS('zemmour', "ministère de la Remigration, objectif de « deux millions d'immigrés en moins à la fin du quinquennat » (10/11/2026, non chiffré), ",
     "objectif de « deux millions d'immigrés en moins à la fin du quinquennat » (10/11/2026, redit le 26/11/2026 : « 2 millions d'étrangers en moins » ; "
     "non chiffré ; remigration confiée au ministère de l'Intérieur), ")
MISS('zemmour', "réforme des allocations chômage (non détaillée), ", "")
# (2) Le Pen, retraites (S335) : texte de la réforme sur le site de la candidate (24/11/2026), qui tranche les écarts de presse : décote de 2,5 % par
#     trimestre manquant, au plus 50 % ; « carrières longues » maintenu « lorsqu'il est plus favorable » ; quatre trimestres de chômage validés sans
#     cotisation, plus deux entre 55 et 65 ans et deux entre 60 et 65 ans ; majoration des mères à 12 % « en 2028 », sans dire si elle vaut pour les
#     pensions déjà servies. Bases officielles relevées le 27/11 (registre S335 : CNAV, DREES, Cour des comptes, PLFSS 2027), mais pas celles qu'il
#     faut pour un calcul en 2030 : pension de base moyenne des partants avec décote (dernière donnée : 2017), répartition des durées validées sous
#     160 trimestres, part des régimes de base dans les majorations des pères et des mères, nombre de trimestres de chômage non cotisés validés.
#     Règle commune (une économie se compte avec un chiffrage indépendant ou un paramètre publié et une base officielle) : non comptées, chiffrage
#     inchangé, note précisée.
LPRS = 'https://marinelepen.com/actualites/marine-le-pen-presente-sa-reforme-pour-reparer-le-systeme-de-retraites'
LPRS_S = "Site de campagne de M. Le Pen, « Marine Le Pen présente sa réforme pour réparer le système de retraites » (24/11/2026)"
CIT_LPR = ("Un trimestre sera validé après un mi-temps sur trois mois, plus seulement avec 150 heures au SMIC. […] Durant les périodes de chômage, un "
           "maximum de quatre trimestres pourra être validés sans cotisation. Les seniors pourront en valider deux de plus entre 55 et 65 ans, puis deux "
           "autres entre 60 et 65 ans. […] Il faudra au moins 160 trimestres pour liquider sa retraite. La décote est de 2,5% par trimestre manquant, dans "
           "la limite de 50%. […] La majoration pour trois enfants passera de 10% à 12% pour les mères 2028")
m = M('le-pen', 'retraites'); k = m['claude']; _k0 = (k['central'], k['low'], k['high'])
_a = ("Décote de 2,5 % (Le Figaro, iFRAP) ou de 5 % (franceinfo, Public Sénat) par trimestre manquant, et carrières longues gardées « lorsqu'il s'avère "
      "plus avantageux » (Public Sénat) ou non (iFRAP) : sources contradictoires, sans effet sur le chiffrage.")
assert _nb(k['note']).count(_a) == 1
k['note'] = _nb(k['note']).replace(_a, ("Site de la candidate (24/11/2026) : décote de 2,5 % par trimestre manquant, au plus 50 % (et non 5 %, comme l'écrivaient "
                                       "franceinfo et Public Sénat) ; « carrières longues » maintenu « lorsqu'il est plus favorable » ; majoration des mères à "
                                       "12 % en 2028, sans dire si elle vaut pour les pensions déjà servies. Ces mesures restent non comptées : les bases "
                                       "officielles qui permettraient un calcul en 2030 manquent (pension de base des partants avec décote, durées validées "
                                       "sous 160 trimestres, part des régimes de base dans les majorations par sexe)."))
_a = "4 trimestres de chômage non cotisé au plus, "; assert _nb(k['note']).count(_a) == 1
k['note'] = _nb(k['note']).replace(_a, "4 trimestres de chômage validés sans cotisation au plus (deux de plus entre 55 et 65 ans, puis deux entre 60 et 65 ans), ")
m['estimates'].append({"source": LPRS_S, "year": 2026, "value": "« " + CIT_LPR + " »", "low_md": None, "high_md": None, "url": LPRS})
assert (k['central'], k['low'], k['high']) == _k0

# --- review 69 : revue du 29/11 (29/11/2026) ; registre S300, S432 (mis à jour), S438 et suivants
D['asof'] = '29 novembre 2026'
# (1) Le Pen, programme Outre-mer (conférence de presse du RN, 27/11/2026 ; Outremers360, franceinfo, LCP, Le Monde) :
#     - octroi de mer : contenu publié (ne viser que les produits concurrents de la production locale, recettes des collectivités compensées « à
#       l'euro près », 1,8 Md€ selon le camp) ; aucun chiffrage indépendant : chiffre du camp ±50 % inchangé, note et proposition mises à jour ;
#     - loi-programme sur 12 ans, effort de l'État « relevé de 10 %, soit près de 3 milliards d'euros supplémentaires d'ici 2032 » (J. Bardella) :
#       dépense chiffrée par le camp (≥ 1 Md€) : fiche nouvelle. Objectif en niveau à fin de mandat : 70 % en 2030 (règle des objectifs), dépense
#       sans chiffrage indépendant : chiffre du camp ±50 % (0,7 × 3 = 2,1 ; 1,05 à 3,15). Recoupement : 10 % de l'effort de l'État pour les
#       outre-mer, environ 28 Md€ dans le PLF 2027 (document de politique transversale « Outre-mer »), ≈ 2,8 Md€ : même ordre de grandeur que le
#       chiffre du camp, lu comme un niveau annuel atteint en 2032 (LCP : « près de trois milliards d'euros sur le quinquennat »). Verdict : loi de
#       programmation et lois de finances, faisable (financement non précisé dans la mesure) ; aucune autre fiche d'un candidat ne porte un
#       montant pour les outre-mer ;
#     - aller-retour annuel vers l'Hexagone à un « prix de continuité », défiscalisation « des lois Pons à la loi Girardin », commande publique
#       réservée aux entreprises locales, ministère d'État des Outre-mer et du domaine maritime, base interarmées à Nouméa : coûts non publiés,
#       listés non comptés.
OM_S = "Outremers360, « Présidentielle 2027 : Marine Le Pen présente son projet pour les Outre-mer » (27/11/2026)"
OM_U = 'https://outremers360.com/bassin-atlantique-appli/presidentielle-2027-marine-le-pen-presente-son-projet-pour-les-outre-mer-structure-autour-de-la-vie-chere-de-la-securite-et-de-la-souverainete-maritime'
OM_FI = 'https://www.franceinfo.fr/france/outremer/marine-le-pen-promet-une-grande-loi-programme-pour-l-outre-mer_8303604.html'
OM_LCP = 'https://lcp.fr/actualites/pouvoir-d-achat-securite-aller-retour-dans-l-hexagone-ce-que-promet-marine-le-pen-aux'
CIT_OCT = ("Nous réformerons d'abord l'octroi de mer […] pour qu'il ne vise que les produits concurrents de la production locale, en compensant à l'euro "
           "près les recettes des collectivités, pour un montant estimé à 1,8 milliard d'euros")
CIT_OMP = "L'effort de l'État en faveur des Outre-mer y sera relevé de 10 %, soit près de 3 milliards d'euros supplémentaires d'ici 2032"
m = M('le-pen', 'octroi-de-mer'); k = m['claude']; _k0 = (k['central'], k['low'], k['high'])
assert m['proposal'] == "Réformer l'octroi de mer (taxe sur les importations dans les outre-mer).", m['proposal']
m['proposal'] = ("Réformer l'octroi de mer (taxe sur les importations dans les outre-mer) pour qu'il ne vise que les produits concurrents de la "
                 "production locale, recettes des collectivités compensées « à l'euro près » (27/11/2026).")
_a = "Contenu de la réforme non publié ; "; assert _nb(k['note']).count(_a) == 1
k['note'] = _nb(k['note']).replace(_a, ("Contenu publié le 27/11/2026 (conférence de presse du RN, J. Bardella) : octroi de mer limité aux produits concurrents de la "
                                       "production locale (« ne vise plus les produits français et européens », selon franceinfo), 1,8 Md€ selon le camp, sans "
                                       "chiffrage indépendant ; "))
_a = "contenu de la réforme et part payée par les entreprises non publiés"; assert _nb(k['note']).count(_a) == 1
k['note'] = _nb(k['note']).replace(_a, "part payée par les entreprises non publiée")
m['estimates'].append({"source": OM_S, "year": 2026, "value": "« " + CIT_OCT + " » (J. Bardella)", "low_md": -1.8, "high_md": -1.8, "url": OM_U})
assert (k['central'], k['low'], k['high']) == _k0
ADD('le-pen', {'id': 'outre-mer', 'theme': 'depense', 'title': "Outre-mer : effort de l'État +10 % d'ici 2032",
  'proposal': ("Loi-programme pour l'Outre-mer sur 12 ans, votée dans les premiers mois du mandat : effort de l'État relevé de 10 %, « près de 3 milliards "
               "d'euros supplémentaires d'ici 2032 » (27/11/2026)."),
  'claimed': "Près de 3 Md€ de plus par an d'ici 2032 (J. Bardella, 27/11/2026)", 'claimed_md': -3,
  'estimates': [{"source": OM_S, "year": 2026, "value": "« " + CIT_OMP + " » (J. Bardella)", "low_md": -3, "high_md": -3, "url": OM_U},
                {"source": "LCP, « Ce que promet Marine Le Pen aux outre-mer pour 2027 » (27/11/2026)", "year": 2026, "value": "« près de trois milliards d'euros sur le quinquennat »", "low_md": None, "high_md": None, "url": OM_LCP},
                {"source": "franceinfo, « Marine Le Pen promet une \"grande loi-programme\" pour l'Outre-mer » (27/11/2026)", "year": 2026, "value": "Titre : « Marine Le Pen promet une \"grande loi-programme\" pour l'Outre-mer »", "low_md": None, "high_md": None, "url": OM_FI}],
  'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': "Loi de programmation et lois de finances ; financement non précisé dans la mesure.",
  'claude': {'id': 'outre-mer', 'central': -2.1, 'low': -3.15, 'high': -1.05, 'method': 'camp',
    'formula': ("Seul chiffrage : près de 3 Md€ de plus par an en 2032 (camp) ; objectif à fin de mandat : 70 % en 2030 → 0,7 × 3 = 2,1 ; fourchette ±50 % "
                "(1,05 à 3,15)"),
    'inputs': [{"label": "Proposition (27/11/2026)", "value": "« " + CIT_OMP + " »", "source": OM_S, "url": OM_U},
               {"label": "Effort de l'État pour les outre-mer en 2027", "value": "« L'effort global de l'État pour les territoires ultra-marins incluant ces dépenses fiscales est donc de 25,95 Md€ d'AE et de 28,11 Md€ de CP. »",
                "source": "Document de politique transversale « Outre-mer », annexe au projet de loi de finances pour 2027", "url": "https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1129675/file/4-DPT%202027%20-%20Outre-Mer.pdf"}],
    'note': ("Ventilation de la loi-programme annoncée « prochainement ». Le chiffre du camp est lu comme un niveau annuel atteint en 2032 : 10 % de "
             "l'effort de l'État pour les outre-mer (28,1 Md€ de crédits de paiement en 2027, dépenses fiscales comprises) font environ 2,8 Md€. Mesures du même "
             "programme sans coût publié (continuité territoriale, défiscalisation, ministère d'État, base de Nouméa) listées non comptées.")}})
MISS_ADD('le-pen', "programme Outre-mer (27/11/2026) : aller-retour annuel vers l'Hexagone à un « prix de continuité », retour de dispositifs de "
         "défiscalisation « des lois Pons à la loi Girardin », commande publique réservée aux entreprises locales, ministère d'État des Outre-mer et du "
         "domaine maritime, base interarmées renforcée à Nouméa (coûts non publiés)")
# (2) Lisnard, « C à vous » (France 5, 26/11/2026 ; compte rendu du parti du 27/11) : « l'équivalent d'un point de PIB par an » consacré à la
#     transition vers la capitalisation, part de capitalisation de 25 à 30 % « à terme » ; ventilation des 400 000 postes et plan retraites
#     toujours annoncés sans date (S161, S312). Règle de la capitalisation (Le Pen comptée : montant et date publiés ; Lisnard, Retailleau,
#     Zemmour : non comptée faute de paramètre) : montant désormais publié, calendrier toujours non publié (« création progressive ») : non
#     comptée, note précisée.
LIS_CAV = 'https://www.unenouvelleenergie.fr/je-suis-pour-un-etat-fort-la-ou-il-est-necessaire/'
k = M('lisnard', 'retraites')['claude']; _k0 = (k['central'], k['low'], k['high'])
_a = "détail annoncé « en décembre ou en janvier ») : non comptée"; assert _nb(k['note']).count(_a) == 1
k['note'] = _nb(k['note']).replace(_a, ("détail annoncé « en décembre ou en janvier » ; France 5, 26/11/2026, compte rendu du parti : « l'équivalent d'un point "
                                       "de PIB par an » consacré à cette transition, part de capitalisation de 25 à 30 % « à terme » : montant publié, début et "
                                       "calendrier non publiés) : non comptée"))
M('lisnard', 'retraites')['estimates'].append({"source": "Nouvelle Énergie, compte rendu de « C à vous » (France 5, 26/11/2026), 27/11/2026", "year": 2026,
    "value": "« En consacrant l'équivalent d'un point de PIB par an à cette transition, il souhaite parvenir, à terme, à une part de capitalisation comprise entre 25 et 30 % »",
    "low_md": None, "high_md": None, "url": LIS_CAV})
assert (k['central'], k['low'], k['high']) == _k0
# (3) Attal, catalogue du site de campagne : 173 pages de mesures le 29/11 (154 le 27/11) ; 19 pages mises en ligne le 27/11 au soir, chacune
#     datée de son annonce d'origine (30/04 au 10/10/2026) ; aucun montant d'au moins 1 Md€ : aucune fiche ; règle S428 : coûts non publiés
#     listés non comptés ; Vie quotidienne : life.py.
MISS('attal', "(400 M€ du Plan eau, 200 M€ du Fonds vert), sans dépense nouvelle publiée",
     "(400 M€ du Plan eau, 200 M€ du Fonds vert), sans dépense nouvelle publiée ; pages ajoutées le 27/11/2026 au soir (relues le 29/11) : 200 000 "
     "professionnels de la petite enfance formés d'ici 2030, leasing de voitures électriques pour les travailleurs de première ligne, renforts de police "
     "et de gendarmerie dans les zones de grands passages des gens du voyage l'été (coûts et effectifs non publiés)")
# (4) Retailleau, entretien à l'AFP sur l'enseignement supérieur (27/11/2026) : droits d'inscription à 1 000 € en licence et 2 500 € en master,
#     pour tous les étudiants ; exonération des boursiers non précisée ; étudiants étrangers ramenés à 200 000 ; barème des bourses « revu » pour
#     les classes moyennes. Recette à paramètre publié sur base officielle : fiche nouvelle (règle commune). Base SIES 2025-2026 (Note Flash
#     n° 11), hors étudiants hors UE déjà dans la fiche « etudiants_etrangers » ; part qui paie calée sur les droits encaissés en 2025 (Assises du
#     financement des universités : 423 M€, dont 43 % payés par les étudiants nationaux), ce qui tient compte des boursiers, pupilles, apprentis
#     et exonérations d'établissement ; valeur centrale : droit en vigueur pour les boursiers (exonérés), que la mesure ne modifie pas ; bornes :
#     sans les doctorants dans le calage (basse), boursiers non exonérés (haute). Universités : ODAC (Insee), dans le solde public ; recette
#     brute, usage non publié. Verdict : arrêté ministériel, faisable ; exonération non précisée : obstacle (droits « modiques », Conseil
#     constitutionnel 2019 ; Conseil d'État 2020). Aucune autre fiche ne relève les droits de tous les étudiants.
RD_AFP = 'https://www.boursorama.com/actualite-economique/actualites-amp/suppression-de-parcoursup-durcissement-de-la-selection-retailleau-devoile-son-programme-pour-l-enseignement-superieur-db9102b9ac542a65920a7bb268eb024f'
RD_AFP_S = "AFP, entretien de B. Retailleau sur l'enseignement supérieur (dépêche reprise par Boursorama, 27/11/2026)"
CIT_RD = ("Dans son projet de réforme de l'éducation supérieure, il entend fixer à 1.000 euros les inscriptions en licence et 2.500 en master: \"Il faut "
          "qu'il y ait un prix. S'il n'y en a pas, ça n'a pas de valeur dans la tête des gens\", explique-t-il.")
ADD('retailleau', {'id': 'droits_universite', 'theme': 'social', 'title': "Droits d'inscription : 1 000 € en licence, 2 500 € en master",
  'proposal': ("Fixer les droits d'inscription à l'université à 1 000 € par an en licence et 2 500 € en master (178 € et 255 € en 2026-2027), barème des "
               "bourses revu pour les classes moyennes ; exonération des boursiers non précisée (27/11/2026)."),
  'claimed': 'Non chiffré', 'claimed_md': None,
  'estimates': [{"source": RD_AFP_S, "year": 2026, "value": "« " + CIT_RD + " »", "low_md": None, "high_md": None, "url": RD_AFP}],
  'consensus': 'isolé', 'verdict': 'faisable',
  'obstacle': ("Par arrêté (droits fixés par l'arrêté du 19 avril 2019) ; exonération des boursiers non précisée (paramètre non publié) : les droits "
               "doivent rester « modiques » (Conseil constitutionnel, 2019), au regard des exonérations et des aides (Conseil d'État, 2020)."),
  'claude': {'id': 'droits_universite', 'central': 1.19, 'low': 1.05, 'high': 2.08, 'method': 'ascendant',
    'formula': ("Inscrits 2025-2026 hors étudiants hors UE déjà comptés (fiche des droits différenciés) : licence 997 100 − 57 800 = 939 300, master "
                "621 900 − 51 400 = 570 500 ; hausse : 822 € en licence, 2 245 € en master ; part qui paie, calée sur les droits encaissés en 2025 "
                "(43 % × 423 M€ = 181,9 M€, contre 312,7 M€ si tous payaient) : 0,582 → 0,582 × (939 300 × 822 + 570 500 × 2 245) ≈ 1,19 Md€ ; "
                "borne basse 1,05 (doctorants retirés du calage) ; borne haute 2,08 (boursiers non exonérés : 37 % à l'université, 43 % en IUT)"),
    'inputs': [{"label": "Proposition (27/11/2026)", "value": "« " + CIT_RD + " »", "source": RD_AFP_S, "url": RD_AFP},
               {"label": "Droits en vigueur 2026-2027", "value": "« Licence […] 178 € » ; « Master […] 255 € » ; « Si vous êtes boursier du gouvernement français ou pupille de la nation, vous êtes exonérés des droits d'inscription. »",
                "source": "Service-public.gouv.fr, fiche F2865", "url": "https://www.service-public.gouv.fr/particuliers/vosdroits/F2865"},
               {"label": "Inscrits à l'université en 2025-2026", "value": "Cursus licence 997 100 (IUT 148 600 compris), cursus master 621 900 (champ strict)",
                "source": "SIES, Note Flash n° 11 (juin 2026)", "url": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2026-06/NF_2026_les%20effectifs%20universitaires%20en%202025-2026.pdf"},
               {"label": "Droits encaissés par les universités", "value": "« les frais d'inscription ont rapporté 423 M€ en 2025 […] à 43 % de ceux payés par des étudiants nationaux »",
                "source": "Assises du financement des universités, rapport (25/06/2026), p. 88-89", "url": "https://www.vie-publique.fr/files/rapport/pdf/303847.pdf"},
               {"label": "Boursiers sur critères sociaux", "value": "37 % à l'université hors IUT, 43 % en IUT (2025-2026)",
                "source": "SIES, Note Flash n° 23 (octobre 2026)", "url": "https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2026-09/2026-09_NF_SIES_23_Boursiers%202025-2026.pdf"}],
    'note': ("Effectifs de 2025-2026 gardés ; non comptés : étudiants qui renonceraient, révision du barème des bourses (aucun paramètre publié), baisse à "
             "200 000 étudiants étrangers, usage de la recette par les universités (le solde n'est amélioré que si elle n'est pas dépensée), "
             "établissements hors du champ strict (environ 5 % d'inscrits de plus). Repère : les Assises du financement des universités proposent 900 € "
             "en licence et 1 300 € en master, « autour de 1,5 milliard d'euros nets », sans détail du calcul publié.")}})
# (5) Mélenchon : réponse de son équipe à Terra Nova (site de campagne, 26/11/2026) : gratuité universelle des premières quantités d'énergie
#     (programme du 6/11, chapitre « planification écologique » 3 : « la gratuité des premières quantités indispensables à une vie digne ») et
#     « service public de la rénovation énergétique » (« notre nouvelle proposition ») : quantités et moyens non publiés, listés non comptés.
#     Kérosène : Terra Nova cite la dépense fiscale officielle (3,6 Md€) : à recouper sur le document officiel avant tout chiffrage (registre).
MISS_ADD('melenchon', "gratuité des premières quantités d'énergie « indispensables à une vie digne » (programme du 6/11/2026, redite le 26/11 : quantités "
         "non publiées), service public de la rénovation énergétique (26/11/2026 : moyens non publiés)")

# --- review 70 : suite de la veille (30/11/2026) ; registre S432 (mis à jour), S443 (résolu)
D['asof'] = '30 novembre 2026'
# Glucksmann, « Route nationale » (TF1, 20 h du 29/11/2026 ; transcription publiée par TF1 Info, sans nom des locuteurs) : saisie des avoirs
#  publics russes gelés pour l'aide à l'Ukraine redite (« 210 milliards d'euros ») : source et date ajoutées, fiche non chiffrable inchangée (le
#  rendement d'une saisie ne finance pas une dépense dont le montant n'est pas publié). Taxe sur les « méga-héritages » pour baisser la CSG
#  redite : déjà affichée. Marges du lait et irrigation : propos que la transcription n'attribue à personne, au milieu d'un échange avec un
#  éleveur ; règle d'attribution non remplie (citation directe du candidat requise) : non affichés.
TF1G = 'https://www.tf1info.fr/politique/videos/video-presidentielle-2027-route-nationale-avec-raphael-glucksmann-2188-2478883.html'
m = M('glucksmann', 'ukraine')
assert m['proposal'].endswith("(proposée de nouveau en octobre 2026)."), m['proposal']
m['proposal'] = m['proposal'].replace("(proposée de nouveau en octobre 2026).", "(proposée de nouveau en octobre 2026, redite le 29/11/2026 : « 210 milliards d'euros » d'avoirs gelés).")
m['estimates'].append({"source": "TF1 Info, « Route nationale » avec R. Glucksmann (vidéo et transcription, 29/11/2026)", "year": 2026,
    "value": "« Ce que je propose, c'est pas aux Français de payer plus. Il y a 210 milliards d'euros d'avoir public russe qui sont actuellement gelés dans nos banques. Pourquoi nous ne les saisissons pas pour les affecter à l'aide à l'Ukraine ? »",
    "low_md": None, "high_md": None, "url": TF1G})

# --- review 71 : sondages et livret universitaire de Retailleau (01/12/2026) ; registre S438, S440
D['asof'] = '1er décembre 2026'
# S438 : Cluster17 pour Politico (24–26/11, notice 10404, cinq hypothèses) entre ; Ifop reste au 15e jour inclus.
# S440 : le livret écrit précise les deux barèmes et les exonérations. Les anciennes bornes sans exonération des boursiers et le calcul
# hors UE aux tarifs actuels ne décrivent plus la proposition. Les tarifs de droit commun sont évalués à part, à couverture constante.
RD_UNIV = 'https://www.avecretailleau.fr/api/media/file/LR_Rendre%20a%CC%80%20luniversite%CC%81%20sa%20grandeur%20v261126%20(1).pdf'
RD_UNIV_S = "avecretailleau.fr, « Rendre à l'université sa grandeur », novembre 2026"
m = M('retailleau', 'droits_universite')
k = m['claude']
assert m['proposal'].endswith("exonération des boursiers non précisée (27/11/2026).") and k['high'] == 2.08
m['proposal'] = ("Porter les droits d'inscription à environ 1 000 € par an en licence et 2 500 € en master pour les résidents en France "
                 "(178 € et 255 € en 2026-2027). Exonérer totalement ou partiellement les étudiants selon leurs ressources ou leur mérite ; "
                 "revoir le barème des bourses, notamment pour les classes moyennes.")
m['obstacle'] = ("Par arrêté ; les droits doivent rester « modiques » au regard du coût des formations, des exonérations et des aides "
                 "(Conseil d'État, 2020). Le livret prévoit des exonérations, sans publier leur barème.")
cit = "« environ 1 000 euros par an en licence et 2 500 euros en master pour les résidents français, assortis d’une exonération totale ou partielle »"
m['estimates'].insert(0, {'source': RD_UNIV_S, 'year': 2026, 'value': cit, 'low_md': None, 'high_md': None, 'url': RD_UNIV})
k['high'] = k['central']
assert k['formula'].endswith('borne haute 2,08 (boursiers non exonérés : 37 % à l’université, 43 % en IUT)'.replace('’', "'"))
k['formula'] = (k['formula'].split(' ; borne haute')[0].replace('hors étudiants hors UE déjà comptés (fiche des droits différenciés)',
                'hors étudiants hors UE, traités dans une fiche distincte') + ' ; centre et borne haute à part payante inchangée')
k['inputs'][0] = {'label': 'Tarifs et exonérations (p. 5, 34)', 'value': cit, 'source': RD_UNIV_S, 'url': RD_UNIV}
k['note'] = ("Recette brute estimée sur les effectifs actuels et à part payante inchangée. Barème des exonérations pour ressources ou mérite "
             "et barème des bourses non publiés : un élargissement des exonérations réduirait la recette. Les départs, les dépenses que les "
             "universités pourraient financer avec cette recette et les étudiants soumis aux droits hors UE ne sont pas comptés ici.")
m = M('retailleau', 'etudiants_etrangers')
k = m['claude']
assert k['central'] == 0.07 and m['claimed_md'] == 1.5
m.update(title="Droits d'inscription hors UE au coût de la formation", claimed="Non chiffré (nouveau barème)", claimed_md=None,
    proposal="Fixer les droits des étudiants hors Union européenne entre 11 000 et 13 000 € par an selon la filière, avec exonérations ciblées. Ramener le nombre total d'étudiants étrangers à environ 200 000.",
    verdict='sous_conditions', obstacle="Par décret et arrêté. Des droits au coût complet, avec des exonérations ciblées, doivent respecter l'exigence constitutionnelle de droits « modiques » au regard des exonérations et des aides (Conseil d'État, 2020).")
cit = "« entre 11 000 et 13 000 euros selon les filières » ; « un ordre de grandeur de 200 000 étudiants étrangers »"
m['estimates'].insert(0, {'source': RD_UNIV_S, 'year': 2026, 'value': cit, 'low_md': None, 'high_md': None, 'url': RD_UNIV})
k.update(central=0, low=0, high=0, nc=True, method='nc',
    formula="Non chiffrable : les nouveaux tarifs sont publiés, mais pas le nombre d'étudiants hors UE qui les paieraient. Le cap vise tous les étudiants étrangers, sans ventilation par nationalité, cycle ni exonération.",
    inputs=[{'label': 'Nouveaux tarifs et cap (p. 36-37)', 'value': cit, 'source': RD_UNIV_S, 'url': RD_UNIV}] + IN_ETU,
    note="À titre indicatif, par tranche de 10 000 étudiants payant intégralement les nouveaux droits au lieu d'environ 3 000 à 4 000 €, la hausse rapporterait 70 à 100 M€ avant toute variation des effectifs. Les 1,5 Md€ du plan d'octobre portaient sur une autre version de la mesure.")
m = M('philippe', 'etudiants_etrangers')
m['claude']['formula'] = m['claude']['formula'].replace("Même mesure et même calcul que Retailleau (droits différenciés en vigueur appliqués à tous les étudiants hors UE)", "Droits différenciés en vigueur appliqués à tous les étudiants hors UE").replace(", comme chez Retailleau", "")
m['claude']['note'] = "Le Pen et Zemmour : montant des droits non publié. Retailleau : nouveau barème publié, mais effectifs payants non déterminés."
C['philippe']['sim']['droits_inscription']['note'] = "« Appliquer vraiment » les droits différenciés actuels aux étudiants hors Union européenne"
C['retailleau']['sim']['droits_inscription'] = {'cond': 'hors', 'licence': 13000 - 178, 'master': 13000 - 255,
    'note': "Droits de 11 000 à 13 000 € par an selon la filière, sauf exonérations ciblées"}

# --- review 72 : renouvellement des vagues Ifop et OpinionWay (02/12/2026) ; registre S438
D['asof'] = '2 décembre 2026'

# --- review 73 : sortie de YouGov de la moyenne des sondages (03/12/2026) ; registre S438
D['asof'] = '3 décembre 2026'

# --- review 74 : sondages et formation à l'IA (05/12/2026) ; registre S438, S449
m = M('attal', 'ia'); k = m['claude']
ancien = "; 30 millions d'actifs formés, toute la population active, avec les crédits du CPF et de France Travail."
assert m['proposal'].endswith(ancien) and k.get('nc')
m['proposal'] = m['proposal'].removesuffix(ancien) + "; former 20 millions d'actifs à l'IA en trois ans."
prefixe, sep, historique = k['note'].partition(" Formation de 30 millions d'actifs à l'IA")
assert sep and historique.endswith('toujours sans coût publié.')
k['note'] = prefixe + (" Formation à l'IA : le candidat vise 20 millions d'actifs en trois ans (4/12/2026), contre 30 millions en novembre. "
    "Il avait cité les crédits du CPF et de France Travail ; le coût de la formation et la part de crédits nouveaux ne sont pas publiés. Aucun montant ne s'ajoute au total.")
m['estimates'].append({"source": "attalpresident.fr (débat Adopt IA du 4/12/2026)", "year": 2026,
    "value": "Former 20 millions d'actifs à l'intelligence artificielle en trois ans", "low_md": None, "high_md": None, "url": "https://attalpresident.fr/actualites/gabriel-attal-grand-gagnant-debat-ia"})
D['asof'] = '5 décembre 2026'

# --- review 75 : propositions diplomatiques dans la Vie quotidienne (06/12/2026) ; registre S448
D['asof'] = '6 décembre 2026'

# --- review 76 : sondages et annonces des 6–8/12 (09/12/2026) ; registre S370, S438, S453 et S454
D['asof'] = '9 décembre 2026'
m = M('glucksmann', 'heritages')
m['claude']['note'] += " Au meeting du 6/12/2026, le candidat précise l'entrée en vigueur au 1er septembre 2027, sans publier de nouveau barème."
m['estimates'].append({"source": "TF1 Info, meeting de R. Glucksmann à Paris (6/12/2026)", "year": 2026,
    "value": "Baisse de la CSG au 1er septembre 2027, financée par la contribution sur les plus gros héritages",
    "low_md": None, "high_md": None, "url": "https://www.tf1info.fr/politique/elections/presidentielle/en-bref-presidentielle-2027-ce-qu-il-faut-retenir-du-premier-grand-meeting-de-raphael-glucksmann-2480242.html"})
MISS_ADD('zemmour', "privatisation de la totalité de l'audiovisuel public et suppression de l'Arcom (7/12/2026 : prix de cession et missions reprises non publiés ; effet annuel sur le budget public non établi)")
MISS_ADD('le-pen', "services bancaires essentiels gratuits, droit au découvert de 200 €, comptes courants rémunérés, livret d'épargne populaire automatiquement proposé aux personnes éligibles et versement des prestations de Sécurité sociale le 1er du mois (8/12/2026, pas d'effet annuel établi sur le solde public)")
C['le-pen']['sim']['frais_bancaires'] = {'annuel': 100, 'note': "Gain de 100 à 200 € par an annoncé par la candidate : borne basse comptée une fois par foyer. Le gain réel dépend des frais aujourd'hui payés."}

# --- review 77 : précisions France Industrie et Adopt AI (10/12/2026) ; registre S422, S447 et S449
m = M('le-pen', 'is_progressif'); k = m['claude']
assert m['proposal'].endswith('taux et seuils non publiés.') and k['nc']
m['proposal'] = m['proposal'].removesuffix(' ; taux et seuils non publiés.') + (
    ". Au grand oral de France Industrie (2/12/2026), la candidate évoque un taux de 32 % pour les grands groupes soumis à la surtaxe ; "
    "les autres taux et les seuils ne sont pas publiés.")
m['obstacle'] = "Par la loi de finances ; barème complet non publié ; " + FNP + "."
k['formula'] = "Non chiffrable : un taux de 32 % est évoqué pour les grands groupes ; sans les autres taux, les seuils et l'assiette par tranche, pas de calcul du solde."
m['estimates'].append({"source": "Les Échos, Grand oral de France Industrie (2/12/2026)", "year": 2026,
    "value": "Taux évoqué de 32 % pour les entreprises qui acquittent la surtaxe ; le barème à cinq tranches n'est pas détaillé",
    "low_md": None, "high_md": None, "url": "https://www.lesechos.fr/elections/presidentielle/si-tous-partagent-le-constat-quil-faut-rendre-sa-place-a-lindustrie-cest-ensuite-que-ca-diverge-les-pistes-des-candidats-a-la-presidentielle-pour-relancer-la-production-2265855"})
m = M('philippe', 'production')
assert m['proposal'] == "Supprimer 50 Md€ d'impôts de production contre 50 Md€ d'aides aux entreprises en moins."
m['proposal'] += " Maintenir le crédit d'impôt recherche (CIR)."
m['estimates'].append({"source": "La Tribune, Grand oral de France Industrie (2/12/2026)", "year": 2026,
    "value": "« On ne touchera pas au CIR » ; les aides à supprimer ne sont pas détaillées",
    "low_md": None, "high_md": None, "url": "https://www.latribune.fr/article/entreprises-finance/industrie/16257319893030/cotisations-impots-de-production-quatre-recettes-des-candidats-a-lelection-presidentielle-pour-relancer-lindustrie"})
m = M('retailleau', 'ia')
m['claude']['note'] += (" À côté du plan chiffré, le programme prévoit un régime expérimental de trois ans de dérogation au règlement européen sur l'IA et au RGPD, "
    "pour certains projets stratégiques, à moyens constants selon le candidat. Une exemption hors des possibilités déjà prévues requiert une décision européenne ; aucun montant ajouté au plan.")
m['estimates'].append({"source": "avecretailleau.fr, « Lever les freins réglementaires à l'innovation en IA » (23/11/2026)", "year": 2026,
    "value": "Dérogations expérimentales de trois ans pour des projets stratégiques de recherche, de test ou d'innovation ; redéploiement de moyens existants",
    "low_md": None, "high_md": None, "url": "https://www.avecretailleau.fr/projet/mesure/lever-les-freins-reglementaires-a-l-innovation-en-ia"})

# --- review 78 : Le pari de la vérité, calendrier de la règle d'or (10/12/2026) ; registre S457
m = M('philippe', 'regle_or')
m['claude']['note'] += " Le livre du 9/12 place le référendum dans le programme des 180 premiers jours, sans modifier la cible de déficit publiée."
m['estimates'].append({"source": "Sud Radio avec AFP, extraits du Pari de la vérité (9/12/2026)", "year": 2026,
    "value": "Le référendum sur la règle d'or figure dans le calendrier des 180 premiers jours",
    "low_md": None, "high_md": None, "url": "https://www.sudradio.fr/societe/presidentielle-edouard-philippe-le-pari-de-la-verite-livre-pour-rebondir"})

# --- review 79 : nouvelle vague Ifop et aide à l'apprentissage (10/12/2026) ; registre S438 et S456
D['asof'] = '10 décembre 2026'
MISS_ADD('le-pen', "hausse de 230 à 330 € selon l'âge pour les apprentis, avec le même montant annoncé pour leur employeur (intervention publiée le 2/12 ; périodicité et barème non précisés)")

# --- review 80 : annonces des 11–20/12 (20/12/2026) ; registre S438, S459 à S468
D['asof'] = '20 décembre 2026'
def annonce20(source, value, url):
    return {'source': source, 'year': 2026, 'value': value, 'low_md': None, 'high_md': None, 'url': url}

# Outre-mer : ne pas compter deux fois une enveloppe et ses opérations ; retrancher les crédits déjà prévus s'ils sont ventilés.
m = M('le-pen', 'outre-mer')
a = annonce20('Marine Le Pen, discours de Bouéni (13/12/2026)', "Dotation de l'État pour l'eau dans les Outre-mer au budget rectificatif 2027 ; objectif à Mayotte : eau potable partout en 18 mois.", 'https://marinelepen.com/actualites/discours-de-marine-a')
m['estimates'].append(a)
m['claude']['note'] += " À Mayotte, la candidate annonce une dotation pour l'eau gérée par les préfets et un objectif de 18 mois. Second pôle hospitalier et modernisation du CHM : des projets d'investissement existent déjà. Aucune dépense supplémentaire identifiable ni ventilation de la loi-programme dans ce discours."
M('le-pen','octroi-de-mer')['estimates'].append(annonce20('Antenne Réunion, entretien de Marine Le Pen (14/12/2026)', "Suppression de l'octroi de mer sur les produits qui ne concurrencent pas la production locale ; compensation des collectivités.", 'https://www.linfo.re/la-reunion/societe/marine-le-pen-a-la-reunion-on-supprime-l-octroi-de-mer-sur-les-produits-ne-concurrencant-pas-la-production-locale'))
om_lfi = annonce20('La France insoumise, plan Outre-mer (11/12/2026), p. 8', '« Nous engagerons 2 milliards par an, soit 10 milliards sur tout le quinquennat, pour le mettre en œuvre et répondre aux besoins des territoires ultramarins. »', 'https://melenchon2027.fr/wp-content/uploads/2026/12/PLAN-OUTRE-MER_version-web.pdf')
eau_g = annonce20('Guadeloupe La 1ère, meeting de Capesterre-Belle-Eau (18/12/2026)', "Plan pour l'eau de 2,3 Md€ sur le mandat, dont 670 M€ la première année ; opération d'intérêt national de sept ans.", 'https://la1ere.franceinfo.fr/guadeloupe/presidentielle-2027-jean-luc-melenchon-fait-le-plein-lors-de-son-meeting-a-capesterre-belle-eau-1768709.html')
ADD('melenchon', {'id': 'outre-mer', 'theme': 'depense', 'title': 'Outre-mer : 2 Md€ par an',
    'proposal': "Engager un plan pluriannuel pour les canalisations, les énergies renouvelables et l'agriculture et pour développer les services publics en outre-mer, à hauteur de 2 Md€ par an sur le mandat.",
    'claimed': '2 Md€ par an, 10 Md€ sur le quinquennat', 'claimed_md': -2, 'estimates': [om_lfi, eau_g],
    'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': 'Par les lois de finances ; financement non précisé dans la mesure.',
    'claude': {'id': 'outre-mer', 'central': -2, 'low': -2, 'high': -2, 'method': 'enveloppe (camp)',
        'formula': "Enveloppe écrite de 2 Md€ par an sur le quinquennat, en entier en 2030, et non une hausse progressive jusqu'à un niveau de fin de mandat.",
        'inputs': [{'label': 'Enveloppe annuelle', 'value': om_lfi['value'], 'source': om_lfi['source'], 'url': om_lfi['url']}],
        'note': "Les annonces nationales sur le SMIC, le point d'indice et les APL ne sont pas ajoutées de nouveau. Pas de montant ajouté pour l'eau en Guadeloupe : le camp ne distingue pas la part déjà incluse dans l'enveloppe outre-mer ni la part financée par les administrations publiques."}})
MISS_ADD('melenchon', "plan Outre-mer : plafonner à 25 % les parts de marché des groupes de distribution, contrôler les tarifs aériens et réserver 50 % des recrutements publics à des recrutements locaux (effet budgétaire non établi) ; accord LFI–Les Écologistes : abandon du canal Seine-Nord et du Lyon–Turin, arrêt des petits réacteurs modulaires, moratoire sur Cigéo (aucune économie nette chiffrée), parc social d'un million de véhicules électriques (financement non publié)")

# Lisnard : résultats en année pleine selon les règles communes, sans reprendre les économies globales du camp.
lyon20 = 'Nouvelle Énergie, meeting de Lyon du 13 décembre (compte rendu du 18/12/2026)'
lyon_url20 = 'https://www.unenouvelleenergie.fr/a-lyon-le-souffle-de-lespoir-15-000-francais-reunis-autour-de-david-lisnard/'
m = M('lisnard', 'fonction'); k = m['claude']
assert (k['central'], k['low'], k['high']) == (9.0, 3.1, 14.3)
_r61('lisnard','fonction','proposal',[("400 000 à 450 000 postes publics", "450 000 postes publics"), ("environ 720 000 postes", "750 000 postes")],k=m)
_r61('lisnard','fonction','obstacle',[("400 000 à 450 000 postes en net", "450 000 postes en net")],k=m)
m.update(claimed="Près de 30 Md€ d'économies en année pleine (France 2, 10/12/2026) ; ventilation par service non publiée", claimed_md=30)
postes20 = annonce20('Nouvelle Énergie, compte rendu de L’Heure de vérité (France 2, 10/12/2026)', '750 000 postes administratifs retirés, 300 000 agents réaffectés au terrain, soit 450 000 postes supprimés en net ; près de 30 Md€ en année pleine selon le camp.', 'https://www.unenouvelleenergie.fr/lheure-de-verite-sortir-des-impasses-retrouver-la-maitrise-de-notre-destin/')
m['estimates'].extend([postes20, annonce20(lyon20, '450 000 postes en moins sur cinq ans.', lyon_url20)])
k['inputs'].append({'label': 'Nouvel objectif (10/12/2026)', 'value': postes20['value'], 'source': postes20['source'], 'url': postes20['url']})
post20 = _md(450000, 0.7)
_r61('lisnard','fonction','formula',[("425 000 postes (milieu de la fourchette publiée, 400 000 à 450 000 en net) × 70 % × 29,35 k€ = 8,73", f"450 000 postes en net × 70 % × 29,35 k€ = {_fr(post20, 2)}"), ("≈ +9,0 Md€", f"≈ +{_fr(post20 + 0.26)} Md€"), ("haute, plan entièrement réalisé en 2030, au haut de la fourchette", "haute, plan entièrement réalisé en 2030")])
k['central'] = round(post20 + 0.26, 1)
a = ' Grand Oral BFMTV-Le Figaro (22/11/2026, compte rendu du parti du 23/11) :'; assert a in k['note']
k['note'] = k['note'].split(a)[0] + " Le 10/12 puis à Lyon le 13/12, 450 000 postes en moins remplacent la fourchette de novembre. Les quelque 30 Md€ annoncés ne précisent pas la part rendue aux agents. La règle commune conserve 29,35 k€ par poste net, la ventilation par service n'étant pas publiée."
sl = C['lisnard']['sim']; sl['fonctionnaires'] = "450 000 postes publics supprimés sur le mandat, au fil des départs ; ARS et DREAL supprimées."

m = M('lisnard', 'csg_actifs'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (-27.8, -31.6, -25.9)
m['proposal'] = "Abaisser la CSG sur les revenus d'activité de 9,2 % à 6,2 %, sans hausse du coût du travail."
m['estimates'].append(annonce20(lyon20, '« Une baisse de trois points de la CSG sur les revenus du travail, de 9,2 % à 6,2 % »', lyon_url20))
k.update(central=-32.0, low=-36.0, high=-29.8,
    formula="3 points × 12,0 Md€ par point (revenus d'activité, DSS 2025) = 36,0 Md€. La déductibilité des 2,4 points de CSG et du demi-point de CRDS est comptée dans l'autre fiche ; la baisse de taux réduit alors la base déduite de 3 points et rapporte 36 × 11,0 % d'impôt sur le revenu : −32,0 Md€ nets. Bornes : −36,0 sans impôt récupéré et −29,8 au taux de 17,1 %.",
    note="Taux de 6,2 % à Lyon le 13/12/2026, au lieu de 6,6 % annoncé en octobre. Même traitement que pour les autres baisses de prélèvement déductible. Baisse sans calendrier : entière en 2030 ; aucun financement annoncé n'est soustrait de la baisse elle-même.")
_r61('lisnard','cotisations','formula',[("31,2 Md€ de CSG en moins, −27,8 sur le solde", "36,0 Md€ de CSG en moins, −32,0 sur le solde"), ("≈ 17 Md€ la première année, ≈ 89 Md€ à terme", "≈ 12 Md€ la première année, ≈ 84 Md€ à terme")])
socle = sl['salaire_net']['socle']
socle.update(gain_mensuel=round(socle['ref']*0.03*0.9825/0.78,1), court='CSG ramenée de 9,2 % à 6,2 %',
    note="Baisse de la CSG sur les revenus d'activité de 9,2 % à 6,2 % : 3 points sur 98,25 % du salaire brut (brut ≈ net / 0,78), au prorata du revenu")

# Le candidat écarte explicitement l'ancienne suppression de l'abattement de 10 %.
C['lisnard']['measures'].remove(M('lisnard', 'abattement_pensions'))
del sl['abattement_pensions']
sl['retraites_actuels'] = sl['retraites_actuels'].split(' ; abattement fiscal')[0] + '.'
m = M('lisnard', 'retraites')
m['proposal'] = m['proposal'].replace('capitalisation collective obligatoire', 'capitalisation individuelle obligatoire')
m['estimates'].append(annonce20(lyon20, 'Étage de capitalisation obligatoire et individuelle, en complément de la répartition ; âge de départ choisi selon les cotisations.', lyon_url20))
m['claude']['note'] += " À Lyon, le candidat parle d'un étage individuel transmissible et d'un âge choisi selon les cotisations, sans préciser comment ce choix s'articule avec le seuil de 65 ans ni dater la transition."

m = M('lisnard', 'aides5'); k = m['claude']; assert (k['central'], k['low'], k['high']) == (2.3, 1.7, 3.2)
m['title'] = 'Aides après 10 ans de résidence'
_r61('lisnard','aides5','proposal',[("au moins cinq ans", "au moins dix ans")],k=m)
m.update(claimed='Non chiffré dans la version du 13/12/2026', claimed_md=None)
m['estimates'].append(annonce20(lyon20, 'Dix années de résidence régulière pour accéder aux prestations non contributives.', lyon_url20))
k.update(central=0, low=0, high=0, nc=True,
    formula="La version de Lyon exige dix ans, contre cinq dans le programme antérieur. Le chiffrage de la condition de cinq ans ne mesure pas les prestations versées sous le nouveau seuil.",
    note="Pas de répartition retrouvée des prestations visées selon dix ans de résidence. Les chiffres ci-dessous documentent l'ancienne version, pas l'économie supplémentaire apportée par le seuil annoncé à Lyon.")
sl['etr'].update(af='lt10', apl='lt10', minima='lt10')

accise20 = annonce20('Direction du budget, PLF 2027, Voies et moyens I, p. 37 (ligne 1503)', 'Accise nette sur l’électricité, part État : 5,4 Md€ en 2025, 4,4 en prévision révisée 2026 et 5,1 en 2027.', 'https://www.budget.gouv.fr/documentation/file-download/34339')
ADD('lisnard', {'id': 'accise_electricite', 'theme': 'fiscalite', 'title': "Suppression de la part de l'État de l'accise électrique",
    'proposal': "Supprimer la part revenant à l'État dans l'accise sur l'électricité. Les parts affectées à d'autres entités ne sont pas visées.",
    'claimed': 'Environ 5 Md€ par an', 'claimed_md': -5,
    'estimates': [annonce20(lyon20, "Supprimer la part de l’État dans l'accise sur l’électricité : environ 5 Md€ de fiscalité en moins chaque année.", lyon_url20), accise20],
    'consensus': 'isolé', 'verdict': 'faisable', 'obstacle': 'Par la loi de finances ; financement non précisé dans la mesure.',
    'claude': {'id': 'accise_electricite', 'central': -5.4, 'low': -5.8, 'high': -4.7, 'method': 'ascendant',
        'formula': "Part nette État du PLF 2027 : 5,1 Md€. Part entreprises 37 % (règle commune énergie) × 16 % d'IS récupéré (taux normal de 20 % dans le programme) ; part restante 63 % × 20 % de TVA perdue sur l'accise. Solde : −5,1 × (1 − 0,37 × 0,16 + 0,63 × 0,20) ≈ −5,4. Même calcul sur l'exécution 2025 et le révisé 2026 en bornes.",
        'inputs': [{'label': 'Part État nette, hors transferts', 'value': accise20['value'], 'source': accise20['source'], 'url': accise20['url']}],
        'note': "Transferts aux collectivités et péréquation exclus. En entier en 2030 en l'absence de calendrier. Les 300 € annoncés en moyenne ne donnent pas la réduction de taxe par kWh pour chaque type de contrat ; le simulateur ne distingue pas l'électricité du gaz."}})
sl['tous'].append("Suppression de la part de l'État de l'accise électrique : gain non calculé ici, le profil ne distingue pas l'électricité du gaz.")
MISS_ADD('lisnard', "libre choix entre Assurance maladie et assureur à but non lucratif, avec couverture obligatoire sans sélection (18 Md€ de surcoût attribués à la double gestion selon le candidat, pas d'économie nette vérifiée) ; cotisations supprimées douze mois pour les jeunes entrepreneurs (public et assiette non publiés)")

# Philippe : le financement annoncé suppose l'accord du régime complémentaire. Pas de flux daté pour 2030.
m = M('philippe','retraites'); k = m['claude']
m['proposal'] += " Amorcer la capitalisation avec les excédents de l'Agirc-Arrco ; âge sans décote maintenu à 67 ans."
m['estimates'].append(annonce20('Capital, Édouard Philippe face aux petits patrons sur LCI (16/12/2026)', "L'Agirc-Arrco financerait l'amorçage par un excédent présenté comme proche de 2 points de cotisation.", 'https://www.capital.fr/votre-retraite/500-euros-sur-un-plan-d-epargne-retraite-des-votre-premier-contrat-ce-que-propose-edouard-philippe-1532746'))
V('philippe', 'retraites', 'faisable', 'sous_conditions', "Par la loi ; le financement de la capitalisation par les excédents de l'Agirc-Arrco suppose l'accord des partenaires sociaux qui gèrent le régime.")
a = "financement et classement du fonds non publiés, 0"; assert a in k['formula']; k['formula'] = k['formula'].replace(a, "excédents de l'Agirc-Arrco annoncés le 16/12/2026 pour amorcer le régime ; montant transféré en 2030 et classement du fonds non établis, non compté")

# Retailleau : ne pas confondre le référendum constitutionnel daté avec la consultation annoncée auparavant sur la règle d'or.
m = M('retailleau','regle_or')
m['estimates'].append(annonce20('Le Grand Continent, entretien de Bruno Retailleau (14/12/2026)', "Révision constitutionnelle déposée au Sénat le 25 mai et référendum le 3 octobre 2027 ; règle d'or reprise du texte voté en 2011.", 'https://legrandcontinent.eu/fr/2026/12/14/entretien-bruno-retailleau/'))
m['claude']['note'] += " Le 14/12, le candidat évoque une révision intégrant la règle d'or et un référendum constitutionnel le 3 octobre 2027, sans attribuer explicitement cette date au seul texte sur la règle d'or."
MISS_ADD('retailleau', "plan de protection de l'enfance (15/12) : attestation annuelle pour les adultes travaillant auprès d'enfants, réattribution des allocations de l'enfant placé, une Maison des enfants par tribunal judiciaire d'ici 2030, pourvoir 30 000 postes vacants de l'aide sociale à l'enfance et revaloriser de 20 % les salaires (rémunérations de départ et financement non publiés)")

# Attal : la page dédiée est explicite sur une tranche de salaire, ce que le calcul existant approchait déjà.
att20 = annonce20('Attal, programme « Le droit au brut » (2/12/2026)', '« Sur les 3 000 premiers euros bruts de leur salaire. » « La mesure coûte environ 40 milliards d’euros. » Application dès l’été 2027.', 'https://attalpresident.fr/programme/mesures/droit-au-brut')
m = M('attal','csg'); k = m['claude']
m.update(proposal="Supprimer dès l'été 2027 la CSG sur les 3 000 premiers euros bruts du salaire de tous les salariés, jusqu'à 270 € nets par mois selon le candidat.",
    claimed="Environ 40 Md€ par an selon la page dédiée et le livret du 2/12/2026 (contre 50 Md€ annoncés à l'oral en novembre)", claimed_md=-40)
m['estimates'].insert(0, att20)
m['obstacle'] = "Par la loi de financement de la Sécurité sociale ; compensation par des économies sur l'État, les collectivités et les prestations, dont une partie n'est pas chiffrable."
k['note'] = _nb(k['note']).replace("Baisse sans calendrier : comptée entière en 2030", "Baisse annoncée pour l'été 2027 : comptée entière en 2030")
a = "Coût de 50 Md€ : chiffre du camp"; i = k['note'].index(a)
k['note'] = k['note'][:i] + " Page dédiée : 3 000 premiers euros bruts pour tous les salariés, et non une exclusion des salaires au-dessus de 3 000 €. Le livret parle de salaires « inférieurs à 3 000 € bruts » dans son encadré de financement, mais annonce le gain pour tous les salariés. Le calcul retient le barème explicite de la page : 3 000 € × 98,25 % × 9,2 % ≈ 271 €, cohérent avec le plafond de 270 € retenu. Le chiffre de 40 Md€ remplace celui de novembre dans les chiffres du camp, il ne remplace pas notre calcul."
sn = C['attal']['sim']['salaire_net']; sn['note'] = sn['note'].replace('16/11/2026', '2/12/2026') + " ; la page dédiée vise les 3 000 premiers euros bruts de chaque salaire."
a = "reste du plan de 150 Md€ non ventilé, « aux deux tiers sur les dépenses sociales » (site de campagne, 3/07/2026), dont le frein d'urgence de 20 Md€ (contenu non publié)"
MISS('attal', a, "plan de 150 Md€ : livret du 2/12, 20 Md€ annoncés à l'été 2027, 32 au budget 2028 et 98 cumulés sur 2029–2032 ; lignes non couvertes par une fiche non comptées faute de chiffrage indépendant ou d'assiette publiée")
a = annonce20('Attal, « Prenons un temps d’avance » (2/12/2026), p. 46', '« Ouvrir 90 000 places en crèche en 5 ans. »', 'https://doc.attal.app/programme.pdf')
ADD('attal', {'id': 'places_creche', 'theme': 'social', 'title': '90 000 places en crèche', 'proposal': 'Ouvrir 90 000 places en crèche en cinq ans.',
    'claimed': 'Non chiffré par le camp', 'claimed_md': None, 'estimates': [a], 'consensus': 'isolé', 'verdict': 'sous_conditions',
    'obstacle': 'Par les lois de finances et de financement de la Sécurité sociale ; places à ouvrir avec les gestionnaires et collectivités ; professionnels à former et recruter.',
    'claude': {'id': 'places_creche', 'central': -0.82, 'low': -1.72, 'high': -0.59, 'method': 'ascendant',
        'formula': "Coût public annuel de référence de la Cour des comptes, aussi utilisé en contrôle ascendant pour le plan de Mélenchon : 90 000 places × 13 000 € × 70 % en 2030 ≈ −0,82 Md€. Borne basse : en plus 50 000 € par place de construction sur cinq ans (−0,90 Md€) ; borne haute : la moitié des places ouvertes.",
        'inputs': [{'label': 'Plan sur cinq ans', 'value': a['value'], 'source': a['source'], 'url': a['url']},
                   {'label': 'Coût public annuel par place', 'value': '13 000 €, hors préscolarisation et investissement (p. 170)', 'source': CC_AJE_S, 'url': CC_AJE}],
        'note': "L'étude Montaigne sur Mélenchon inclut d'autres modes de garde en plus des crèches et un service public de la petite enfance ; ses coûts ne sont pas repris au prorata. Pas de gratuité publiée. La formation de 200 000 professionnels d'ici 2030 n'est pas ajoutée : son financement n'est pas précisé."}})

# Zemmour : distinguer le chiffre repris en discours et la nouvelle ventilation publiée au nom de son autrice.
a = "plan de 280 Md€ d'économies par an dès 2032 annoncé à Toulon (21/11/2026 : aucune ventilation publiée au-delà du plan de 140 Md€, économies sans chiffrage indépendant)"
MISS('zemmour', a, "plan annoncé à Toulon (21/11/2026) : 280 Md€ d'économies nettes en 2032 ; le plan signé Sarah Knafo ventile désormais 312 Md€ d'économies et 32 Md€ de dépenses nouvelles, sans reprise publique ligne à ligne retrouvée chez le candidat")

# --- quiz : texte en langage courant, appliqué après toutes les corrections (mesures ajoutées comprises)
for c0 in D['candidates']:
    for m in c0['measures']:
        q=m['proposal']
        q=re.sub(r"\s*\([^)]*\)","",q); q=re.sub(r";\s*absente d'Acte I[^.;]*","",q)
        q=q.replace('réforme Borne','réforme de 2023').replace(' ; statut 2027 incertain','')
        m['quiz_text']=q.strip().rstrip(';').strip()
QP=json.load(open('data/quiz_plain.json'))
for c in D['candidates']:
    for m in c['measures']:
        k=c['id']+'.'+m['id']
        if k in QP: m['quiz_text'],m['quiz_concret']=QP[k]
QE={k:v for k,v in json.load(open('data/quiz_effets.json')).items() if not k.startswith('_')}
from quizfx import quiz_fx
for c in D['candidates']:
    for m in c['measures']:
        k=c['id']+'.'+m['id']
        if k in QE:
            m.update(quiz_fx(QE[k],k))
assert {k for k in QE if k.count('.')==1}<={c['id']+'.'+m['id'] for c in D['candidates'] for m in c['measures']}, "quiz_effets.json : mesure inconnue"
# (les clés candidat.thème.n sont des propositions « vie quotidienne », reprises par build.py après la fusion du volet)
for c0 in D['candidates']:
    for m in c0['measures']:
        if m.get('quiz_text'): m['quiz_text']=re.sub(r"\s+\.$",".",m['quiz_text']).replace(' .','.')
# --- non chiffrable
for c0 in D['candidates']:
    for m in c0['measures']:
        k=m.get('claude')
        if k and k['central']==0 and k['low']==0 and k['high']==0 and not k.get('zero'): k['nc']=True  # zero : chiffrée à 0 (review 60), pas « non chiffrable »
# --- totaux
def draw(lo,c,hi):
    z=random.gauss(0,1); return c+z*((c-lo)/1.2816 if z<0 else (hi-c)/1.2816)
for c0 in D['candidates']:
    random.seed(c0['id'])  # tirage propre à chaque candidat : modifier une mesure ne déplace pas les fourchettes des autres
    ms=[m for m in c0['measures'] if m.get('claude') and not m['claude'].get('exclude') and not m.get('a_confirmer') and not m['claude'].get('nc')]
    def sim(real):
        xs=sorted(sum(draw(m['claude']['low'],m['claude']['central'],m['claude']['high']) for m in ms if not(real and m['verdict']=='bloque')) for _ in range(20000))
        return round(xs[2000],1),round(xs[18000],1)
    p10,p90=sim(False)
    t=c0['claude_total']
    t.update(sum=round(sum(m['claude']['central'] for m in ms),1),p10=p10,p90=p90,realsum=round(sum(m['claude']['central'] for m in ms if m['verdict']!='bloque'),1),n=len(ms),
      cost=round(sum(m['claude']['central'] for m in ms if m['claude']['central']<0),1),gain=round(sum(m['claude']['central'] for m in ms if m['claude']['central']>0),1),
      confirm=[m['title'] for m in c0['measures'] if m.get('a_confirmer')])
    for kk in ('p50','r10','r50','r90'): t.pop(kk,None)
# --- résumés gabarit
# Principal obstacle (review 43, 08/11/2026 ; registre S226) : pour les 8, la condition juridique ou pratique des mesures retenues au verdict le plus
# contraignant (« exige une révision » d'abord, puis « très difficile »), même forme « condition, pour mesures » ; jamais un rendement, un coût, un
# paramètre non publié ou l'identification d'économies. Contrôle à la fin de ce bloc.
P={'le-pen':("Promet 140 Md€ d'économies nettes d'ici 2032, 30 Md€ de baisses d'impôts, la retraite entre 60 et 62 ans et la TVA à 5,5 % sur l'énergie.","la révision de la Constitution, pour la priorité nationale, le prêt réservé aux jeunes ménages français et la règle d'or."),
'melenchon':("Promet la retraite à 60 ans, un SMIC à 1 700 € net et 106 Md€ de recettes nouvelles, surtout sur les hauts patrimoines.","la modification des traités européens à l'unanimité des 27, pour l'annulation de la dette, et la révision de la Constitution, pour la VIe République."),
'philippe':("Promet la retraite à 65 ans, un départ sur trois non remplacé dans la fonction publique, une allocation familiale dès le premier enfant et zéro impôt pour les jeunes parents.","la révision de la Constitution, pour le moratoire sur le regroupement familial et la règle d'or."),
'glucksmann':("Promet le retour à 62 ans, un SMIC à 1 700 € net, 200 Md€ d'investissement public écologique sur le quinquennat et une taxe sur les très gros héritages pour baisser la CSG sur les salaires.","l'accord des autres pays européens, pour la saisie des avoirs russes, et le risque de censure, pour la CSG progressive."),
'retailleau':("Promet 197 Md€ d'économies par an en 2032, 51 Md€ de baisses d'impôts, un âge minimal de 63 ans et un référendum sur l'immigration.","la révision de la Constitution, pour le référendum sur l'immigration, les aides réservées après cinq ans, les peines planchers et la règle d'or."),
'attal':("Promet la suppression de la CSG sur les salaires, jusqu'à 270 € nets par mois, la fin de l'âge légal de départ, 100 000 postes publics en moins, le gel des prestations en 2028 et l'équilibre budgétaire en 2037.","la révision de la Constitution, pour la règle d'or, les quotas d'immigration et les États-Unis d'Europe, qui demandent aussi un nouveau traité européen."),
'lisnard':("Promet 80 Md€ d'économies la première année puis 200 Md€ par an, dont 60 % rendus en baisses de cotisations.","la révision de la Constitution, pour le référendum élargi, les aides réservées après dix ans de résidence et les demandes d'asile dans les consulats."),
'zemmour':("Promet 280 Md€ d'économies par an dès 2032, la suppression de la CSG sur les revenus d'activité et des impôts de production, la fin des droits de succession en ligne directe, une assurance chômage limitée à un an, des aides réservées aux Français et l'expulsion des étrangers au chômage depuis plus de six mois.","la révision de la Constitution, pour les aides réservées aux Français et la fin du regroupement familial.")}
MEN=D['statu_quo']['menages']
def fr(x): return (('+' if x>0 else '−' if x<0 else '')+f"{abs(x):.1f}".replace('.',','))
for c0 in D['candidates']:
    t=c0['claude_total']; hh=round(t['sum']*1e9/MEN)
    hs=f"{abs(hh):,}".replace(',',' ')
    c0['promise']=P[c0['id']][0]; c0['obstacle_main']=P[c0['id']][1][0].upper()+P[c0['id']][1][1:]
    c0['summary']=f"{P[c0['id']][0]} Notre chiffrage : {fr(t['sum'])} Md€ par an en 2030, soit {('+' if hh>0 else '−')}{hs} € par ménage. Principal obstacle : {P[c0['id']][1]}"
VO={'bloque':0,'tres_difficile':1,'sous_conditions':2,'faisable':3}
for c0 in D['candidates']:
    ob=P[c0['id']][1]; assert not re.search(r"rendement|coût|paramètre|économies|\bpubli",ob), c0['id']
    v=min((m['verdict'] for m in c0['measures'] if not m.get('a_confirmer') and not (m.get('claude') or {}).get('exclude')), key=VO.get)
    assert ob.startswith({'bloque':("la révision de la Constitution","la modification des traités"),'tres_difficile':("l'accord",)}[v]), (c0['id'],v)
json.dump(D,open('promesses-2027-data.json','w'),ensure_ascii=False,indent=1)
for c0 in D['candidates']:
    t=c0['claude_total']; print(c0['id'],t['sum'],t['p10'],t['p90'],'n',t['n'],'conf',t['confirm'])
print(D['candidates'][6]['summary'])
