"""Corrections datées, totaux et résumés des programmes.
base.json contient l'état consolidé au 2 janvier 2027 : les 103 blocs de corrections antérieurs (revues 1 à 92) y sont intégrés.
Leur détail reste dans l'historique git, étiquette « avant-consolidation » : git show avant-consolidation:pipeline/corrections.py
Décisions et sources : registre (data/suivi.json et data/suivi-archive.json)."""
import json, random, re
from decimal import Decimal, ROUND_HALF_UP
from statistics import mean

D = json.load(open('base.json'))
C = {c['id']: c for c in D['candidates']}

# --- outils des blocs datés : chacun échoue si la valeur ou le texte attendu n'est plus là
def M(cid, mid): return next(m for m in C[cid]['measures'] if m['id'] == mid)

def _nb(s): return s.replace('\xa0', ' ').replace('\u202f', ' ')

def val(cid, mid, ancien, central, low, high, methode=None):
    """Change le chiffrage (central, bas, haut) d'une mesure ; renvoie son bloc de calcul.
    Une fiche non chiffrable qui reçoit un chiffre entre dans le total : préciser alors sa méthode ('ascendant', 'camp'…)."""
    k = M(cid, mid)['claude']
    assert (k['central'], k['low'], k['high']) == ancien and low <= central <= high, (cid, mid)
    k.update(central=central, low=low, high=high)
    if methode: k['method'] = methode
    if (central, low, high) != (0, 0, 0):
        assert k['method'] != 'nc', f"{cid}.{mid} : préciser la méthode du chiffrage"
        assert not k.get('exclude'), f"{cid}.{mid} : hors total (doublon) ; retirer « exclude » avant de chiffrer"
        k.pop('nc', None)
    return k

def texte(objet, champ, *paires):
    """Remplace des passages uniques dans un texte : texte(k, 'note', (ancien, nouveau), …)."""
    s = _nb(objet[champ])
    for a, b in paires:
        assert s.count(a) == 1, (champ, a)
        s = s.replace(a, b)
    objet[champ] = s

def verdict(cid, mid, ancien, nouveau, obstacle):
    m = M(cid, mid); assert m['verdict'] == ancien, (cid, mid, m['verdict'])
    m.update(verdict=nouveau, obstacle=obstacle)

def base(label, value, source, url):
    """Donnée d'entrée d'un calcul (liste « inputs »)."""
    return dict(label=label, value=value, source=source, url=url)

def estimation(source, value, url, year, low=None, high=None):
    """Annonce du candidat ou chiffrage publié (liste « estimates »)."""
    return dict(source=source, year=year, value=value, low_md=low, high_md=high, url=url)

def ajout(cid, mid, theme, title, proposal, verdict, obstacle, valeurs, formule, note, estimates, inputs, annonce='Non chiffré', md=None, methode='ascendant'):
    """Ajoute une fiche."""
    assert not any(m['id'] == mid for m in C[cid]['measures']), mid
    c, l, h = valeurs; assert l <= c <= h, mid
    C[cid]['measures'].append(dict(id=mid, theme=theme, title=title, proposal=proposal, claimed=annonce, claimed_md=md, estimates=estimates, consensus='isolé',
                                   verdict=verdict, obstacle=obstacle, claude=dict(id=mid, central=c, low=l, high=h, method=methode, formula=formule, note=note, inputs=inputs)))

def non_comptee(cid, ajoute='', ancien=None):
    """Liste « non comptée » d'un candidat : ajoute un élément, ou remplace le passage « ancien »."""
    t = C[cid]['claude_total']
    if ancien is None: t['missing'] = (t.get('missing', '') + ', ' + ajoute).strip(', ')
    else: texte(t, 'missing', (ancien, ajoute))

def remplace_urls(table):
    """Remplace des adresses partout ; échoue si l'une d'elles n'est plus citée."""
    vues = set()
    def visite(o):
        if isinstance(o, dict):
            if o.get('url') in table:
                vues.add(o['url']); o['url'] = table[o['url']]
                if 'web.archive.org' in o['url']: o['source'] = o.get('source', '') + ' (copie archivée)'
            for v in o.values(): visite(v)
        elif isinstance(o, list):
            for v in o: visite(v)
    visite(D)
    assert vues == set(table), f"adresses non citées : {set(table) - vues}"

# --- sondages : moyenne des instituts et ordre des candidats (règle dans data/sondages.json) ; à égalité exacte, l'ordre affiché avant est gardé
SG = json.load(open('data/sondages.json'))
MOY = {cid: mean(sum(i['scores'][cid]) / 2 for i in SG['instituts'] if cid in i['scores']) for cid in C if any(cid in i['scores'] for i in SG['instituts'])}
for c0 in D['candidates']:
    score = MOY.get(c0['id'])
    c0['poll'] = '' if score is None else str(Decimal(str(score)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',') + ' %'
assert sorted(SG['ordre_precedent']) == sorted(C)
D['candidates'].sort(key=lambda c: (-round(MOY.get(c['id'], -1), 9), SG['ordre_precedent'].index(c['id'])))
D['sondages'] = {'regle': SG['_regle'], 'date': SG['date'], 'exclus': SG['exclus'],
                 'couverture_partielle': any(len(i['scores']) != len(C) for i in SG['instituts']),
                 'instituts': [{k: i[k] for k in ('institut', 'pour', 'terrain', 'url')} for i in SG['instituts']]}

# --- blocs datés : ajouter ici « # --- review 93 : objet (JJ/MM/AAAA) ; points du registre », dans l'ordre des dates
D['asof'] = '2 janvier 2027'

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
        # Une mesure chiffrée à zéro figure dans le total, mais ne doit pas décaler les tirages des autres.
        tirages = [m['claude'] for m in ms if not m['claude'].get('zero') and not (real and m['verdict']=='bloque')]
        xs=sorted(sum(draw(k['low'],k['central'],k['high']) for k in tirages) for _ in range(20000))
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
'philippe':("Promet la retraite à 65 ans, un départ sur trois non remplacé dans la fonction publique, 50 Md€ d'impôts de production en moins contre autant d'aides aux entreprises, une allocation familiale dès le premier enfant et zéro impôt pour les jeunes parents.","la révision de la Constitution, pour le moratoire sur le regroupement familial et la règle d'or."),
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
