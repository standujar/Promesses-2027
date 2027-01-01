"""Test de bout en bout de public/index.html (Playwright, Chromium).
Usage : python3 tests/smoke.py   (après python3 pipeline/run.py)
Vérifie : pas d'erreur JS, pas de débordement à 360 px (clair et sombre), navigation et retour,
équilibre du quiz (20 duels, 5 apparitions par candidat), simulateur sur une matrice de profils."""
import os, re, sys
from collections import Counter
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file://' + os.path.join(ROOT, 'public', 'index.html')
fail = []
def check(ok, msg):
    print(('ok   ' if ok else 'ÉCHEC'), msg)
    if not ok: fail.append(msg)

with sync_playwright() as p:
    b = p.chromium.launch()
    for scheme in ('light', 'dark'):
        pg = b.new_page(viewport={'width': 360, 'height': 800}, color_scheme=scheme); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(400)
        for v in ('accueil', 'cand', 'moi', 'quiz', 'methode'):
            pg.evaluate(f"go('{v}')"); pg.wait_for_timeout(80)
            check(pg.evaluate('document.documentElement.scrollWidth') <= 360, f'{scheme} · {v} : pas de débordement horizontal')
        check(not errs, f'{scheme} : aucune erreur JS {errs[:1]}')
        pg.close()

    # simulateur au premier affichage (statut par défaut « salarié du privé ») : boutons SMIC et salaire moyen présents, comme pour les autres statuts (11/11/2026)
    pg = b.new_page(viewport={'width': 390, 'height': 800}); pg.goto(URL); pg.wait_for_timeout(400); pg.evaluate("go('moi')"); pg.wait_for_timeout(150)
    r = pg.evaluate("[S.status, [...document.querySelectorAll('#s-presets button')].map(x=>x.textContent.split(' ')[0])]")
    check(r[0] == 'prive' and r[1] == ['SMIC', 'Salaire'], f'simulateur : boutons SMIC et salaire moyen dès le premier affichage, statut salarié du privé {r}')
    pg.close()

    # ordinateur : page large en colonnes (fiches sur deux colonnes, colonne latérale fixe, simulateur à deux colonnes, sommaire de la méthode), sans débordement
    for W in (1100, 1440, 1920):
        pg = b.new_page(viewport={'width': W, 'height': 900}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(300)
        for v in ('accueil', 'cand', 'moi', 'quiz', 'methode'):
            pg.evaluate(f"go('{v}')"); pg.wait_for_timeout(60)
            check(pg.evaluate('document.documentElement.scrollWidth') <= W, f'ordinateur {W} px · {v} : pas de débordement horizontal')
        r = pg.evaluate("""(()=>{ go('cand'); const cols=getComputedStyle(document.getElementById('measures')).gridTemplateColumns.split(' ').length;
          const side=getComputedStyle(document.getElementById('picker')).gridTemplateColumns.split(' ').length; go('moi'); const sim=getComputedStyle(document.querySelector('.sim-grid')).gridTemplateColumns.split(' ').length;
          go('methode'); const toc=document.querySelector('.met-toc').offsetParent!==null; go('accueil'); const cta=getComputedStyle(document.querySelector('.home-top')).display;
          return [cols, side, sim, toc, cta]; })()""")
        check(r == [3, 8, 2, True, 'grid'], f'ordinateur {W} px : fiches sur 3 colonnes, 8 candidats sur une ligne, simulateur en 2 colonnes, sommaire, accueil en grille {r}')
        # page candidat : le total reste à la même place quand on passe à « Vie quotidienne » ; barre (candidats + onglets) fixe en haut au défilement
        r = pg.evaluate("""(()=>{ go('cand'); window.scrollTo(0,0); const t=()=>document.getElementById('total').getBoundingClientRect().top;
          document.querySelector('#ftab [data-t="budget"]').click(); const a=t(); document.querySelector('#ftab [data-t="vie"]').click(); const v=document.getElementById('total').offsetParent!==null, b=t();
          document.querySelector('#ftab [data-t="budget"]').click(); window.scrollTo(0,1500); const bar=document.getElementById('cand-bar').getBoundingClientRect().top;
          const stuck=getComputedStyle(document.getElementById('cand-bar')).position; window.scrollTo(0,0); return [v, Math.abs(a-b)<1, stuck, Math.abs(bar)<1]; })()""")
        check(r == [True, True, 'sticky', True], f'ordinateur {W} px : total affiché et immobile entre Budget et Vie quotidienne, barre des candidats fixe {r}')
        # résultat du quiz : « Par candidat » et « Par thème » côte à côte, « ce qui colle » et « ce qui colle moins » côte à côte
        r = pg.evaluate("""(()=>{ go('quiz'); quizStart(); for(let i=0;i<20;i++){ const k=quizState.qs[quizState.i].opts.findIndex(o=>o.c==='le-pen'); document.querySelector(`#v-quiz [data-k="${k>=0?k:'none'}"]`).click(); }
          const g=document.querySelector('.qgrid'), n=document.querySelector('.qnear'); const out=[g?getComputedStyle(g).gridTemplateColumns.split(' ').length:0, n?getComputedStyle(n).gridTemplateColumns.split(' ').length:0, document.documentElement.scrollWidth<=innerWidth];
          quizState=null; go('accueil'); return out; })()""")
        check(r == [2, 2, True], f'ordinateur {W} px : résultat du quiz sur deux colonnes, sans débordement {r}')
        check(not errs, f'ordinateur {W} px : aucune erreur JS {errs[:1]}')
        pg.close()
    # mobile : les enveloppes de mise en page sont transparentes
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.goto(URL); pg.wait_for_timeout(300)
    r = pg.evaluate("[...document.querySelectorAll('.home-top,.sim-grid,.sim-in,.sim-out')].map(e=>getComputedStyle(e).display).every(d=>d==='contents') && getComputedStyle(document.querySelector('.met-toc')).display==='none'")
    check(r, 'mobile : mise en page en une colonne (enveloppes transparentes, pas de sommaire)')
    r = pg.evaluate("""(()=>{ go('cand'); const y=id=>document.getElementById(id).getBoundingClientRect().top; const ord=[y('picker')<y('fhead'), y('fhead')<y('ftab'), y('ftab')<y('total')];
      document.querySelector('#ftab [data-t="vie"]').click(); const hid=document.getElementById('total').offsetParent===null; document.querySelector('#ftab [data-t="budget"]').click(); return [...ord, hid]; })()""")
    check(r == [True, True, True, True], f'mobile : page candidat dans le même ordre (candidats, présentation, onglets, total), total masqué dans « Vie quotidienne » {r}')
    r = pg.evaluate("""(()=>{ go('cand'); window.scrollTo(0,0); barSync(); const p=document.getElementById('picker'), s=document.getElementById('pstrip'), rows=el=>new Set([...el.querySelectorAll('button')].map(x=>Math.round(x.getBoundingClientRect().top))).size;
      const top=[rows(p), s.classList.contains('on')]; window.scrollTo(0,2000); barSync(); return new Promise(ok=>setTimeout(()=>{ const st=getComputedStyle(s), down=[s.classList.contains('on'), st.position, Math.abs(s.getBoundingClientRect().top)<1, rows(s)];
      s.querySelector('[data-id="zemmour"]').click(); const back=[cur==='zemmour', window.scrollY<2000, Math.abs(p.getBoundingClientRect().top-8)<=2, !s.classList.contains('on')];
      window.scrollTo(0,2000); barSync(); const sel=s.querySelector('[aria-pressed="true"]').getBoundingClientRect(), sr=s.getBoundingClientRect();
      const out=[...top, ...down, ...back, sel.left>=sr.left-1 && sel.right<=sr.right+1, document.documentElement.scrollWidth<=innerWidth]; window.scrollTo(0,0); barSync(); ok(out); },400)); })()""")
    check(r == [2, False, True, 'fixed', True, 1, True, True, True, True, True, True], f'mobile : candidats sur deux lignes en haut, bande d\'une ligne qui glisse en descendant, candidat choisi visible, retour en haut de la fiche, sans débordement {r}')
    r = pg.evaluate("[getComputedStyle(document.documentElement).touchAction, getComputedStyle(document.getElementById('q')).fontSize]")
    check(r == ['manipulation', '16px'], f'mobile : pas de zoom au double tap ni à la saisie (zoom à deux doigts conservé) {r}')
    pg.close()

    pg = b.new_page(viewport={'width': 390, 'height': 844}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(URL); pg.wait_for_timeout(300)
    pg.click('nav.bottom [data-go="moi"]'); pg.click('nav.bottom [data-go="quiz"]'); pg.go_back(); pg.wait_for_timeout(150)
    check(pg.evaluate('view') == 'moi', 'retour arrière : revient à la vue précédente')

    pg.evaluate("go('quiz')"); bad = 0; rep = 0; fam_rep = 0
    for _ in range(50):
        pg.evaluate('quizStart()')
        qs = pg.evaluate('quizState.qs.map(q=>q.opts.map(o=>o.c))'); c = Counter(x for q in qs for x in q)
        if len(qs) != 20 or set(c.values()) != {5}: bad += 1
        txts = pg.evaluate('quizState.qs.flatMap(q=>q.opts.map(o=>(o.m.quiz_text||o.m.proposal).trim().toLowerCase()))')
        if len(set(txts)) < len(txts): rep += 1
        # une famille de propositions (même sens, même instrument) au plus une fois par partie, donc jamais deux en duel
        fams = pg.evaluate('quizState.qs.flatMap(q=>q.opts.map(o=>o.m.quiz_fam))')
        if None in fams or len(set(fams)) < len(fams): fam_rep += 1
    check(fam_rep == 0, f'quiz : aucune famille de propositions répétée ni en duel dans une partie ({fam_rep} parties sur 50)')
    n_fam = pg.evaluate("new Set(Object.values(quizPool()).flat().map(o=>o.m.quiz_fam)).size")
    check(pg.evaluate("Object.values(quizPool()).flat().filter(o=>o.m.quiz_fam==='attal.fonctionnaires'||o.m.quiz_fam==='le-pen.etat').length") >= 2 and n_fam >= 60,
          f'quiz : familles calculées au build (postes publics regroupés ; {n_fam} familles)')
    sans_effets = pg.evaluate("D.candidates.flatMap(c=>c.measures.filter(m=>!m.a_confirmer&&m.quiz_concret&&!(m.claude&&m.claude.exclude)&&!(m.quiz_plus&&m.quiz_moins)).map(m=>c.id+'.'+m.id)).concat((D.quiz_extra||[]).filter(m=>!(m.quiz_plus&&m.quiz_moins&&m.quiz_concret)).map(m=>m.c+'.'+m.id))")
    check(not sans_effets, f'quiz : chaque proposition a ses deux effets {sans_effets[:3]}')
    sans_preuve = pg.evaluate("D.candidates.flatMap(c=>c.measures.filter(m=>!m.a_confirmer&&m.quiz_concret&&!(m.claude&&m.claude.exclude)).map(m=>({k:c.id+'.'+m.id,m}))).concat((D.quiz_extra||[]).map(m=>({k:m.c+'.'+m.id,m}))).filter(({m})=>!(m.quiz_preuve_pour&&m.quiz_preuve_contre&&m.quiz_cas_pour&&m.quiz_cas_contre)).map(x=>x.k)")
    check(not sans_preuve, f'quiz : chaque proposition a son Pour et son Contre avec niveau de preuve et cas réels {sans_preuve[:3]}')
    check(bad == 0, f'quiz équilibré sur 50 tirages ({bad} écarts)')
    check(rep == 0, f'quiz : aucune proposition répétée dans une partie ({rep} parties sur 50)')
    # thèmes choisis à l'accueil : plus de duels sur ces thèmes, sans casser l'équilibre entre candidats
    pg.evaluate("quizIntro()")
    check(pg.evaluate("document.querySelectorAll('.qchips button').length===quizThemes().length && quizThemes().length>=5"), "quiz : accueil, un bouton par thème jouable")
    share = lambda: pg.evaluate("quizState.qs.filter(q=>quizImp.has(q.t)).length")
    priL = pg.evaluate("['ecole','sante','logement'].filter(t=>quizThemes().includes(t))"); pri = priL or ['energie', 'institutions']
    pg.evaluate(f"quizImp.clear(); {pri}.forEach(t=>quizImp.add(t))"); bad = 0; n_pri = 0
    for _ in range(30):
        pg.evaluate('quizStart()'); qs = pg.evaluate('quizState.qs.map(q=>q.opts.map(o=>o.c))'); c = Counter(x for q in qs for x in q)
        if len(qs) != 20 or set(c.values()) != {5}: bad += 1
        n_pri += share()
    pg.evaluate("quizImp.clear()"); n_base = 0
    for _ in range(30):
        pg.evaluate('quizStart()'); pg.evaluate(f"{pri}.forEach(t=>quizImp.add(t))"); n_base += share(); pg.evaluate("quizImp.clear()")
    check(bad == 0 and n_pri > n_base, f'quiz : thèmes choisis plus présents ({n_pri} contre {n_base} duels sur 30 parties), équilibre gardé ({bad} écarts)')

    # duel : constat, Pour / Contre avec preuve, volet dépliable avec les cas et des sources numérotées valides
    pg.evaluate('quizStart()')
    r = pg.evaluate("""()=>{ const q=quizState.qs[0], el=document.getElementById('v-quiz');
      return {pv:el.querySelectorAll('.duel .pv').length, cases:el.querySelectorAll('.qsrc .qx li.qc2').length,
        want:q.opts.reduce((t,o)=>t+o.m.quiz_cas_pour.length+o.m.quiz_cas_contre.length+(o.m.quiz_complement?1:0),0),
        refs:[...el.querySelectorAll('.qsrc .qx li a')].every(a=>/^https?:/.test(a.getAttribute('href'))), w:document.documentElement.scrollWidth}; }""")
    check(r['pv'] == 4 and r['cases'] == r['want'] and r['refs'] and r['w'] <= 390, f"quiz : duel avec niveaux de preuve et cas réels dépliables ({r['pv']} preuves, {r['cases']}/{r['want']} cas)")
    # résultat du quiz : ce qui est affiché est ce qui est compté ; égalités jamais départagées ; thème marqué compté double
    pg.set_viewport_size({'width': 360, 'height': 800})
    def play(seq):
        pg.evaluate('quizStart()')
        for i in range(20):
            pg.click(f'#v-quiz [data-k="{seq(i)}"]')
    DU = "quizScore(quizState).duels.map(d=>({t:d.t,o:d.opts.map(o=>[o.c,o.k])}))"
    def expected(duels, imp):
        acc, w = Counter(), Counter()
        for d in duels:
            for c, k in d['o']:
                x = 2 if d['t'] in imp else 1
                w[c] += x; acc[c] += x * (k in ('pick', 'both'))
        return {c: acc[c] / w[c] for c in w}
    STATE = """()=>{ const R=quizScore(quizState), rows=R.rows, v=r=>r.x.acc/r.x.w;
      return {dots:[...document.querySelectorAll('.qc .qdots')].map(e=>e.children.length), ws:rows.map(r=>r.x.a), rings:document.querySelectorAll('.qc .qdots .x2').length, nstar:quizScore(quizState).duels.filter(d=>quizImp.has(d.t)).length*2, v:Object.fromEntries(rows.map(r=>[r.c.id,v(r)])),
        nums:[...document.querySelectorAll('.qc .num')].map(e=>e.textContent), fr:rows.map(r=>r.x.acc+'/'+r.x.w),
        sorted:rows.every((r,i)=>!i||v(rows[i-1])>=v(r)), duels:document.querySelectorAll('.qdet .qd').length,
        cards:[...document.querySelectorAll('[data-cand]')].map(b=>b.dataset.cand), near:R.near.map(r=>r.c.id),
        g1:R.groups[0].map(r=>r.c.id), g1acc:R.groups[0][0].x.acc, head:R.head, then:R.then,
        headIn:R.near.length===0||R.near.some(r=>R.head.includes(r.c.short)), shorts:Object.fromEntries(D.candidates.map(c=>[c.id,c.short])),
        ok:[...document.querySelectorAll('[data-cand]')].every(b=>b.closest('.card').querySelectorAll('.results button').length===rows.find(r=>r.c.id===b.dataset.cand).x.a),
        txt:document.getElementById('v-quiz').innerText, w:document.documentElement.scrollWidth}; }"""
    play(lambda i: ["0", "1", "both", "none", "0"][i % 5]); r = pg.evaluate(STATE); ex = expected(pg.evaluate(DU), set())
    check(r['dots'] == r['ws'] and r['nums'] == r['fr'] and r['sorted'] and all(abs(r['v'][c] - ex[c]) < 1e-9 for c in ex),
          'quiz résultat : une pastille par proposition vue, chiffre et classement identiques au calcul')
    check(r['duels'] == 20 and r['cards'] == r['near'] and r['ok'] and r['headIn'] and not re.search(r'undefined|NaN', r['txt']),
          'quiz résultat : détail des 20 duels ; cartes des plus proches cohérentes avec le titre')
    check(r['w'] <= 360, 'quiz résultat : pas de débordement à 360 px')
    t = pg.evaluate("document.querySelector('.star').dataset.t"); pg.click('.star >> nth=0'); r2 = pg.evaluate(STATE); ex2 = expected(pg.evaluate(DU), {t})
    check(pg.evaluate(f"document.querySelector('.star[data-t=\"{t}\"]').getAttribute('aria-pressed')") == 'true' and all(abs(r2['v'][c] - ex2[c]) < 1e-9 for c in ex2)
          and r2['dots'] == r2['ws'] and r2['rings'] == r2['nstar'] and pg.evaluate("document.getElementById('quiz-live').textContent.startsWith('Classement recalculé')"),
          'quiz résultat : un thème marqué compte double (pastilles cerclées, annonce pour lecteur d\'écran)')
    pg.click('.star >> nth=0'); pg.evaluate('quizImp.clear()')
    # égalités : tout « Les deux » → personne ne se détache, aucune carte choisie par l'ordre ; tout « Aucune » → rien de retenu
    play(lambda i: 'both'); r = pg.evaluate(STATE)
    check(r['head'] == 'Aucun candidat ne se détache' and not r['cards'], 'quiz résultat : égalité générale, aucun candidat mis en avant')
    play(lambda i: 'none'); r = pg.evaluate(STATE)
    check(r['head'] == 'Aucune proposition retenue' and not r['cards'] and 'Aucun effet sur le déficit' in r['txt'], 'quiz résultat : aucune proposition retenue')
    # parties au hasard : le titre nomme un candidat qui a des propositions retenues ; « puis » = groupe suivant ; égalités en tête jamais tranchées
    import random as _r; _r.seed(5); bad = []
    for n in range(25):
        play(lambda i: _r.choice(['0', '1', 'both', 'none', 'none'])); r = pg.evaluate(STATE)
        if r['g1acc'] > 0 and len(r['g1']) > 1 and len(r['g1']) <= 3 and set(r['cards']) != set(r['g1']): bad.append(('égalité', r['head']))
        if r['g1acc'] > 0 and len(r['g1']) == 1 and r['shorts'][r['g1'][0]] not in r['head']: bad.append(('titre', r['head']))
    check(not bad, f'quiz résultat : titres et cartes sans départage arbitraire sur 25 parties {bad[:2]}')
    pg.evaluate("navigator.clipboard.writeText=t=>{window._cp=t;return Promise.resolve()}"); pg.click('#quiz-copy'); cp = pg.evaluate('window._cp')
    check(cp.startswith('Mon quiz Promesses 2027 — ') and ('déficit :' not in cp) and not re.search(r'de [AEIOUÉ]', cp.split('—')[1].split('.')[0]),
          f'quiz résultat : texte copié fidèle à la page ({cp[:90]})')
    c = pg.evaluate("""()=>{ const all=D.candidates.flatMap(c=>c.measures.map(m=>({c:c.id,m}))).filter(o=>has(o.m)&&!o.m.a_confirmer), a=all[0], b=all[1];
      return [quizCost({picks:[[a,b],[a]]}), (a.m.claude.central+b.m.claude.central)/2+a.m.claude.central]; }""")
    check(abs(c[0] - c[1]) < 1e-9, 'quiz résultat : « Les deux » compte la moyenne des deux effets sur le déficit')
    # fiches « à confirmer » : la raison propre à la fiche (ex. une seule reprise de presse) remplace le texte par défaut (annoncée avant 2026)
    # quand aucune fiche des données n'a de raison propre (elles ont toutes été confirmées), le rendu est testé sur une copie d'une fiche « à confirmer »
    r = pg.evaluate("""()=>{ const all=D.candidates.flatMap(c=>c.measures.filter(m=>m.a_confirmer).map(m=>({c,m}))), d=all.filter(o=>!o.m.confirm_why);
      let w=all.filter(o=>o.m.confirm_why); if(!w.length) w=d.slice(0,1).map(o=>({c:o.c,m:{...o.m,confirm_why:"Connue par une seule reprise de presse (test) : elle n'entre pas dans le total."}}));
      return [w.length>0, w.every(o=>{ const h=measureCard(o.c,o.m); return h.includes(esc(o.m.confirm_why)) && !h.includes('annoncée avant 2026'); }), d.length>0, d.every(o=>measureCard(o.c,o.m).includes('annoncée avant 2026'))]; }""")
    check(r == [True, True, True, True], f'fiches « à confirmer » : raison propre affichée quand elle existe, texte par défaut sinon {r}')
    pg.set_viewport_size({'width': 390, 'height': 844})
    if priL:
        pg.evaluate(f"{priL}.forEach(t=>quizImp.add(t)); quizStart()")
        for i in range(20):
            pg.click(f'#v-quiz [data-k="{["0", "1", "both"][i % 3]}"]')
        check(pg.evaluate("document.querySelectorAll('.qdet [data-life]').length>0 && !/undefined|NaN/.test(document.getElementById('v-quiz').innerText)"),
              'quiz résultat : propositions « vie quotidienne » affichées, sans verdict ni coût')
        pg.evaluate("quizImp.clear()")

    pg.evaluate("go('moi')"); worst = 0
    for st in ('prive', 'public', 'enseignant', 'independant', 'chomage', 'minima', 'aah', 'etudiant', 'retraite'):
        pg.evaluate(f"document.querySelector('#s-status [data-v=\"{st}\"]').click()")
        for sal in (0, 800, 1478, 2733, 5000):
            for kids in (0, 2, 4):
                pg.evaluate(f"S.kids={kids}; document.getElementById('s-salary').value={sal}; sim()")
                vals = pg.evaluate("[...document.querySelectorAll('#simres .srow .eur')].map(e=>+e.textContent.replace(/[^0-9−-]/g,'').replace('−','-')||0)")
                worst = max(worst, *[abs(v) for v in vals])
    check(worst < 1500, f'simulateur : aucun gain ou perte mensuel absurde (max {worst} €)')
    # logement : APL perdues si réservées selon la nationalité, +10 % chez qui le publie ; curseur caché hors location
    pg.evaluate("""document.querySelector('#s-nat [data-v="hors"]').click(); document.querySelector('#s-home [data-v="loc"]').click();
      document.getElementById('s-apl').value=200; D.candidates.forEach(c=>openSim.add(c.id)); sim()""")
    vals = sorted(pg.evaluate("""[...document.querySelectorAll('#simres .srow')].map(r=>{ const m=r.innerText.replace(/\\s+/g,' ').match(/Aide au logement.*?([+−]\\d+) €\\/mois/); return m?m[1]:null; }).filter(Boolean)"""))
    # Le Pen : APL réservées aux Français et aux étrangers ayant cinq ans de travail en France (LCP, 15/11/2026), même condition que Retailleau :
    # sans la case « moins de 5 ans de travail », seul Zemmour (« hors ») les retire ; avec elle, Le Pen, Retailleau et Zemmour (3)
    vals5 = pg.evaluate("""(()=>{ document.getElementById('s-work').checked=true; sim(); const v=[...document.querySelectorAll('#simres .srow')].map(r=>{ const m=r.innerText.replace(/\\s+/g,' ').match(/Aide au logement.*?([+−]\\d+) €\\/mois/); return m?m[1]:null; }).filter(Boolean);
      document.getElementById('s-work').checked=false; sim(); return v; })()""")
    hidden = pg.evaluate("""(()=>{ document.querySelector('#s-home [data-v="proprio"]').click(); return document.getElementById('f-apl').hidden; })()""")
    check(vals.count('−200') == 1 and vals5.count('−200') == 3 and '+20' in vals and hidden, f'simulateur : logement (APL réservées selon la nationalité ou cinq ans de travail, ou +10 %, curseur caché hors location) {vals} {vals5}')
    pg.evaluate("""document.querySelector('#s-nat [data-v="fr"]').click(); document.querySelector('#s-home [data-v="loc"]').click(); document.getElementById('s-apl').value=0; sim()""")
    # paramètre publié mais hors total : appliqué (allocations familiales +10 %, 2 enfants)
    pg.evaluate("document.querySelector('#s-status [data-v=\"prive\"]').click(); S.kids=2; document.getElementById('s-salary').value=1800; openSim.add('melenchon'); sim()")
    check(pg.evaluate("[...document.querySelectorAll('#simres .srow')].some(r=>/Allocations familiales \\+10\\s%/.test(r.textContent))"), 'simulateur : paramètre publié hors total appliqué (allocations familiales +10 %)')
    # second audit du simulateur : heures sup sans gain fictif, hausse des allocations reprise par le RSA, durée de cotisation, APL réservées
    rows = pg.evaluate("""(()=>{ document.querySelector('#s-status [data-v="prive"]').click(); S.kids=0; document.getElementById('s-salary').value=4500; document.getElementById('s-year').value=1990; document.getElementById('s-ot').checked=true;
      D.candidates.forEach(c=>openSim.add(c.id)); sim(); const t=document.getElementById('simres').innerText.replace(/\\s+/g,' ');
      document.getElementById('s-ot').checked=false; return t; })()""")
    check('Heures sup' not in re.sub(r'Heures sup sans[^:]*:', '', rows) and 'pas de gain calculé' in rows, 'simulateur : heures sup sans gain fictif de CSG (Philippe, Retailleau)')
    check(re.search(r'Durée pour le taux plein.{0,120}\+2 ans', rows) and re.search(r'Durée pour le taux plein.{0,120}−3 ans', rows) and re.search(r'Durée pour le taux plein \+0,5 an 43,5 ans de cotisation', rows) and not re.search(r'\d\.\d ans? de cotisation', rows), 'simulateur : durée de cotisation affichée (Philippe +2 ans, Mélenchon −3 ans, Lisnard 43,5 ans, +0,5 an, virgule décimale)')
    t = pg.evaluate("""(()=>{ document.querySelector('#s-status [data-v="minima"]').click(); S.kids=3; document.getElementById('s-salary').value=1300; sim();
      const r=[...document.querySelectorAll('#simres .srow')].find(x=>x.dataset.c==='melenchon'); return r.innerText.replace(/\\s+/g,' '); })()""")
    check('Ajustement du RSA' in t, 'simulateur : hausse des allocations reprise par le RSA (Mélenchon)')
    t = pg.evaluate("""(()=>{ document.querySelector('#s-nat [data-v="hors"]').click(); document.querySelector('#s-home [data-v="loc"]').click(); document.getElementById('s-apl').value=200; openSim.add('le-pen'); sim();
      const row=()=>[...document.querySelectorAll('#simres .srow')].find(x=>x.dataset.c==='le-pen').innerText.replace(/\\s+/g,' ');
      const a=row(); document.getElementById('s-work').checked=true; sim(); const b=row(); document.getElementById('s-work').checked=false;
      document.querySelector('#s-nat [data-v="fr"]').click(); document.getElementById('s-apl').value=0; S.kids=0; sim(); return [a,b]; })()""")
    check(not re.search(r'Aide au logement', t[0]) and 'APL réservées aux étrangers ayant au moins 5 ans de travail en France' in t[1], 'simulateur : APL de Le Pen perdues seulement sans cinq ans de travail en France (LCP, 15/11/2026)')
    # chaque réglage du simulateur doit changer le résultat d'au moins un candidat, sans texte invalide
    SET = """(p)=>{ document.querySelector(`#s-status [data-v="${p.st}"]`).click(); document.querySelector(`#s-nat [data-v="${p.nat}"]`).click();
      S.kids=p.kids; S.wealth=p.w; S.inh=p.inh; const g=id=>document.getElementById(id);
      g('s-salary').value=p.sal; g('s-year').value=p.year; g('s-res').value=p.lt5?'0':'10'; g('s-baby').checked=true; g('s-energy').value=p.en; g('s-food').value=p.food; g('s-ot').checked=p.ot; g('s-cfe').value=p.cfe;
      document.querySelector(`#s-foyer [data-v="${p.foyer}"]`).click(); g('s-conj').value=p.conj; g('s-aspa').checked=p.aspa; g('s-cant').value=p.cant;
      openSim.clear(); D.candidates.forEach(c=>openSim.add(c.id)); sim(); return document.getElementById('simres').innerHTML; }"""
    base = dict(st='prive', nat='fr', kids=2, w=0, inh=0, sal=1800, year=1990, lt5=False, en=220, food=400, ot=False, cfe=250, foyer='seul', conj=0, aspa=False, cant=0)
    starts = [base, dict(base, st='minima', sal=600, nat='hors'), dict(base, st='enseignant', sal=2400), dict(base, st='independant'), dict(base, st='retraite', year=1958, sal=1500),
              dict(base, foyer='couple', conj=1500), dict(base, st='retraite', year=1955, sal=600, kids=0)]
    grid = dict(st=['prive', 'public', 'chomage', 'minima', 'etudiant', 'retraite'], nat=['fr', 'ue', 'hors'], kids=[0, 3], sal=[0, 4500], year=[1960, 2005],
                w=[0, 100000000], inh=[0, 12000000], lt5=[False, True], ot=[False, True], en=[0, 400], food=[0, 800], cfe=[0, 2000],
                foyer=['seul', 'couple'], conj=[0, 3000], aspa=[False, True], cant=[0, 150])
    inert, invalid = [], 0
    for k, vals in grid.items():
        moved = False
        for s0 in starts:
            outs = {pg.evaluate(SET, dict(s0, **{k: v})) for v in vals}
            invalid += sum(1 for h in outs if any(x in h for x in ('NaN', 'undefined', 'Infinity')))
            moved = moved or len(outs) > 1
        if not moved: inert.append(k)
    check(not inert, f'simulateur : chaque réglage change au moins un résultat {inert}')
    # pas de saut brutal quand le salaire augmente de 100 € (effets de seuil), impôt des jeunes parents plafonné.
    # Seul saut voulu : au-delà du dernier montant publié d'un gain donné en quelques points du salaire (salaire_net.points), plus rien n'est
    # calculé (une note le dit) ; au pas qui franchit ce point, la baisse est contrôlée à part : elle ne dépasse pas le montant publié en ce point
    # (un gain publié au prorata au-delà du dernier point, au_dela_prorata, n'a pas de saut : contrôlé avec les autres)
    last = pg.evaluate("D.candidates.map(c=>{ const s=(c.sim||{}).salaire_net||{}, p=s.points; return p&&!s.au_dela_prorata?p[p.length-1]:null; })")
    jumps, cliffs = 0, []
    for st in ('prive', 'public', 'enseignant'):
        prev = None
        for sal in range(0, 8001, 100):
            h = pg.evaluate(SET, dict(base, st=st, sal=sal, kids=2))
            vals = pg.evaluate("[...document.querySelectorAll('#simres .srow .eur')].map(e=>+e.textContent.replace(/[^0-9−-]/g,'').replace('−','-')||0)")
            if prev:
                for j, (a, b0) in enumerate(zip(vals, prev)):
                    if last[j] and sal - 100 <= last[j][0] < sal: cliffs.append((st, sal, j, b0 - a, last[j][1]))
                    else: jumps = max(jumps, abs(a - b0))
            prev = vals
    check(jumps < 150, f'simulateur : pas de saut brutal pour +100 € de salaire (max {jumps} €)')
    check(len(cliffs) == 3 * sum(1 for x in last if x) and all(-1 <= d <= g + 1 for *_, d, g in cliffs),
          f'simulateur : au-delà du dernier montant publié, le gain s\'arrête sans dépasser ce montant {cliffs}')
    check(invalid == 0, f'simulateur : aucun texte invalide (NaN, undefined) [{invalid}]')
    # repères officiels : chaque thème des fiches a les siens ; 4 visibles, les autres se déplient ; les faits sensibles y sont
    th = pg.evaluate("[...new Set(D.candidates.flatMap(c=>c.measures.map(m=>m.theme)))].filter(t=>!((D.baseline||{})[t]||[]).length)")
    check(not th, f'repères : chaque thème des fiches a ses repères officiels {th}')
    lt = pg.evaluate("(D.life_themes||Object.keys(LT)).filter(t=>!((D.baseline||{})[t]||[]).length)")
    check(not lt, f'repères : chaque thème « Vie quotidienne » a ses repères officiels {lt}')
    r = pg.evaluate("(()=>{ const d=document.createElement('div'); d.innerHTML=baseBox('securite'); return [d.querySelectorAll('.base > div').length, d.querySelectorAll('.bmore .bin > div').length, D.baseline.securite.length, /Viols/.test(d.textContent)]; })()")
    check(r[0] == 4 and r[1] == r[2] - 4 and r[3], f'repères : 4 visibles, {r[1]} dépliables, viols compris {r}')
    # signalement visible sur chaque page : bouton en bas de page, formulaire qui s'ouvre ; rubrique Contact
    r = pg.evaluate("(()=>{ go('quiz'); const b=document.getElementById('foot-report'); const vis=b.offsetParent!==null; b.click(); const f=document.getElementById('foot-rep'); const ok=!f.hidden && !!f.querySelector('textarea'); go('accueil'); return [vis, ok, f.hidden, document.getElementById('contact').textContent.length>50 && /indépendant/.test(document.getElementById('about').textContent) && /Hébergeur/.test(document.getElementById('legal').textContent)]; })()")
    check(r == [True, True, True, True], f'signalement : bouton en bas de page, formulaire, fermé au changement de page ; contact, qui fait ce site, mentions légales {r}')
    # carburant : baisse de la taxe par litre (Le Pen : tarif 2017 avec TVA à 5,5 % ; Zemmour : un tiers de l'accise, mécanisme donné par le candidat
    # le 26/11/2026 : 300 / 1,94 × 0,2301 × 1,2 ≈ 43 €, la fin des certificats étant comptée à part) pour 300 €/mois d'essence (review 85)
    r = pg.evaluate("""(()=>{ document.getElementById('s-fuel').value=300; document.querySelector('#s-status [data-v="prive"]').click(); openSim.clear(); ['le-pen','zemmour'].forEach(i=>openSim.add(i)); sim();
      const v=id=>{ const row=[...document.querySelectorAll(`#simres .srow[data-c="${id}"] .rw`)].find(x=>/Taxe sur les carburants/.test(x.textContent)); const m=row&&row.textContent.match(/([0-9]+) €\\/mois/); return m?+m[1]:0; };
      const out=[v('le-pen'), v('zemmour')]; document.getElementById('s-fuel').value=100; sim(); return out; })()""")
    check(r[0] in (5, 6) and r[1] in (42, 43, 44), f'simulateur : taxe carburant Le Pen ≈ 5,3 €, Zemmour ≈ 43 € pour 300 €/mois d\'essence au prix moyen des 12 derniers mois {r}')
    # fin des certificats d'économies d'énergie : même hypothèse officielle (−7 c€ par litre, TTC) chez Retailleau et Zemmour, rien chez les autres
    r = pg.evaluate("""(()=>{ document.getElementById('s-fuel').value=300; document.querySelector('#s-status [data-v="prive"]').click(); openSim.clear(); D.candidates.forEach(c=>openSim.add(c.id)); sim();
      const v=id=>{ const row=[...document.querySelectorAll(`#simres .srow[data-c="${id}"] .rw`)].find(x=>/certificats d'économies d'énergie/.test(x.textContent)); const m=row&&row.textContent.match(/([0-9]+) €\\/mois/); return m?+m[1]:0; };
      const out=D.candidates.map(c=>[c.id, v(c.id)]); document.getElementById('s-fuel').value=100; sim(); return out; })()""")
    cee = dict(r)
    check(cee['retailleau'] in (10, 11) and cee['zemmour'] in (10, 11) and all(v == 0 for c, v in cee.items() if c not in ('retailleau', 'zemmour')),
          f'simulateur : fin des certificats d\'économies d\'énergie ≈ 11 € pour 300 €/mois d\'essence chez Retailleau et Zemmour, même hypothèse, rien ailleurs {r}')
    # review 45 : barème publié (Glucksmann, « CSG progressive » du 4/11/2026, sur le salaire brut annuel) : il prime sur les points donnés à l'oral ;
    # gain = CSG actuelle − CSG du barème (108,6 € au salaire médian ; plafonné à 118,6 € au-delà du dernier seuil, pour tous les salaires au-dessus) ;
    # SMIC à 1 700 € « CSG comprise » : la hausse du SMIC et la baisse de la CSG ne s'additionnent pas (au SMIC : 198 € = 1 700 − 1 501,94, SMIC du
    # 1/12/2026, décret du 25/11/2026, review 63 ; 222 € avec le SMIC de juin 2026, 1 477,93 € ; à 1 600 € : 100 € de SMIC,
    # baisse de CSG de 85 € comprise ; à 1 690 € : 88 € de baisse de CSG, plus grande que les 10 € de SMIC)
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="prive"]').click(); S.kids=0; openSim.clear(); openSim.add('glucksmann');
      const f=v=>{ presetVal=v; g('s-salary').value=v; sim(); const t=document.querySelector('#simres .srow[data-c="glucksmann"]').innerText.replace(/\\s+/g,' ');
        const val=lab=>{ const row=[...document.querySelectorAll('#simres .srow[data-c="glucksmann"] .rw')].find(x=>x.querySelector('b').textContent===lab); const m=row&&row.querySelector('.v').textContent.replace(/\\s+/g,' ').match(/([0-9]+) €\\/mois/); return m?+m[1]:0; };
        return [val('SMIC'), val('Revenu net'), /pas de gain calculé/.test(t)]; };
      const out=[f(SQ.smic_net), f(1600), f(1690), f(2238), f(3000), f(6000)]; presetVal=null; return out; })()""")
    check(r == [[198, 0, False], [100, 0, False], [0, 88, False], [0, 109, False], [0, 119, False], [0, 119, False]],
          f'simulateur : barème de CSG publié (109 € au salaire médian, plafonné à 119 € au-delà du dernier seuil), SMIC « CSG comprise » sans addition des deux {r}')
    # Attal (review 52, corrigé en review 54) : suppression de la CSG sur les salaires publiée le 16/11/2026 (« La ligne sur la CSG, je vais la
    # supprimer ») : la CSG de chaque salaire (9,2 % de 98,25 % du brut, brut ≈ net / 0,78), au prorata, plafonnée à 270 € nets par mois (« jusqu'à
    # 270 euros nets supplémentaires par mois », page écrite de sa campagne du 16/11, qui prime sur l'oral : plafond atteint vers 2 330 € nets) ; la
    # baisse des cotisations du « droit au brut » (200 € au salaire médian, un seul point publié) ne s'y ajoute pas, la campagne présentant la
    # suppression de la CSG comme son moyen (valeurs attendues changées par le plafond écrit : 259 € au salaire médian, inchangé ; 348 → 270 € à
    # 3 000 €, 696 → 270 € à 6 000 €)
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="prive"]').click(); S.kids=0; openSim.clear(); openSim.add('attal');
      const f=v=>{ presetVal=v; g('s-salary').value=v; sim(); const t=document.querySelector('#simres .srow[data-c="attal"]').innerText.replace(/\\s+/g,' ');
        const row=[...document.querySelectorAll('#simres .srow[data-c="attal"] .rw')].find(x=>/^Revenu net/.test(x.textContent.trim())); const m=row&&row.textContent.replace(/\\s+/g,' ').match(/([0-9]+) €\\/mois/);
        return [m?+m[1]:0, /montant non publié, pas de gain calculé/.test(t)]; };
      const out=[f(2238), f(1119), f(3000), f(6000)]; presetVal=null; return out; })()""")
    exp = [round(min(v * 0.092 * 0.9825 / 0.78, 270)) for v in (2238, 1119, 3000, 6000)]
    check(len(r) == 4 and all(abs(a[0] - b) <= 1 and not a[1] for a, b in zip(r, exp)) and exp[2] == exp[3] == 270, f'simulateur : suppression de la CSG sur les salaires d\'Attal, au prorata, plafonnée à 270 € par mois, sans note « pas de gain calculé » ({exp} attendus) {r}')
    # prime d'activité étudiante (Le Pen, review 52) : 20 % des revenus saisis dans la limite de 200 € par mois ; rien chez les autres candidats
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="etudiant"]').click(); S.kids=0; openSim.clear(); D.candidates.forEach(c=>openSim.add(c.id));
      const f=v=>{ presetVal=v; g('s-salary').value=v; sim(); return D.candidates.map(c=>{ const row=[...document.querySelectorAll(`#simres .srow[data-c="${c.id}"] .rw`)].find(x=>/^Prime d'activité étudiante/.test(x.textContent.trim())); const m=row&&row.textContent.replace(/\\s+/g,' ').match(/([0-9]+) €\\/mois/); return m?+m[1]:0; }); };
      const out=[f(400), f(1500)]; document.querySelector('#s-status [data-v="prive"]').click(); presetVal=null; return out; })()""")
    ilp = pg.evaluate("D.candidates.findIndex(c=>c.id==='le-pen')")
    check(r[0][ilp] == 80 and r[1][ilp] == 200 and all(v == 0 for j, x in enumerate(r) for i, v in enumerate(x) if i != ilp), f'simulateur : prime d\'activité étudiante de Le Pen (20 % dans la limite de 200 €), rien ailleurs {r}')
    # un seul point publié, mécanisme valable pour tous les salaires (Retailleau, cotisations salariales en moins « dès le premier euro » : ≈ 500 € nets
    # par an au salaire médian, soit 41,7 €/mois) : au prorata en dessous comme au-dessus du point, sans note « pas de gain calculé » (review 41)
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="prive"]').click(); S.kids=0; openSim.clear(); openSim.add('retailleau');
      const f=v=>{ presetVal=v; g('s-salary').value=v; sim(); const t=document.querySelector('#simres .srow[data-c="retailleau"]').innerText.replace(/\\s+/g,' ');
        const row=[...document.querySelectorAll('#simres .srow[data-c="retailleau"] .rw')].find(x=>/^Revenu net/.test(x.textContent.trim())); const m=row&&row.textContent.replace(/\\s+/g,' ').match(/([0-9]+) €\\/mois/);
        return [m?+m[1]:0, /pas de gain calculé/.test(t)]; };
      const out=[f(2238), f(1248), f(1900), f(4476)]; presetVal=null; return out; })()""")
    # review 45 : second point publié (42,50 € à 1 560 € net) : au prorata en dessous (1 248 € : 34 €), interpolation entre les points (1 900 € : 42 €)
    check(r == [[42, False], [34, False], [42, False], [83, False]], f'simulateur : gain publié en deux points, au prorata en dessous, interpolation, au prorata au-dessus quand le mécanisme vaut pour tous les salaires (Retailleau : 42,50 € à 1 560 €, 41,7 € au salaire médian) {r}')
    # review 46 : gain publié en part du revenu (Zemmour, suppression de la CSG : « 10 % de hausse de revenus pour tous les actifs », site du candidat) :
    # 10 % du revenu net d'activité, au prorata, sans plafond, pour les salariés, les agents publics et les indépendants ; plus de note « non reprise »
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); S.kids=0; openSim.clear(); openSim.add('zemmour');
      const f=(st,v)=>{ document.querySelector(`#s-status [data-v="${st}"]`).click(); presetVal=v; g('s-salary').value=v; sim(); const t=document.querySelector('#simres .srow[data-c="zemmour"]').innerText.replace(/\\s+/g,' ');
        const row=[...document.querySelectorAll('#simres .srow[data-c="zemmour"] .rw')].find(x=>/^Revenu net/.test(x.textContent.trim())); const m=row&&row.textContent.replace(/\\s+/g,' ').match(/([0-9]+) €\\/mois/);
        return [m?+m[1]:0, /non reprise/.test(t)]; };
      const out=[f('prive',1500), f('prive',4000), f('public',2200), f('independant',2500)]; document.querySelector('#s-status [data-v="prive"]').click(); presetVal=null; return out; })()""")
    check(r == [[150, False], [400, False], [220, False], [250, False]], f'simulateur : suppression de la CSG de Zemmour, 10 % du revenu net d\'activité publié, sans plafond, salariés, agents publics et indépendants {r}')
    # impôt sur le revenu sur les gains de salaire (3/11/2026) : même calcul pour tous, au barème du simulateur avec décote, sur la hausse du revenu imposable
    # (hausse de salaire × net imposable / net ; baisse de CSG ou de cotisations × part déductible).
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="prive"]').click(); S.kids=0; g('s-year').value=1990; const ids=['retailleau','lisnard','glucksmann','melenchon']; openSim.clear(); ids.forEach(i=>openSim.add(i));
      const f=v=>{ presetVal=v; g('s-salary').value=v; sim(); return ids.map(id=>[...document.querySelectorAll(`#simres .srow[data-c="${id}"] .rw`)].some(x=>/hausse du salaire imposable/.test(x.textContent))); };
      const out=[f(SQ.smic_net), f(2238)]; presetVal=null; return out; })()""")
    # review 43 : Lisnard, gain publié de 200 € au salaire médian (montant minimal de la fourchette), soit 134 € au SMIC au prorata (132 € avant le
    # SMIC du 1/12/2026, review 63) : imposable au SMIC
    # review 55 : Mélenchon, impôt sur la hausse du SMIC calculé à son barème à 14 tranches (règle « réforme de l'impôt du candidat comprise ») : un
    # SMIC à 1 700 € reste sous le seuil d'imposition (0 €, contre 19,2 €/mois au barème actuel ; recalcul dans le bloc « review 55 » plus bas)
    check(r[0] == [False, True, True, False] and r[1] == [True, True, True, False],
          f'simulateur : impôt sur la hausse du revenu imposable, même calcul pour tous (au SMIC, hausse du SMIC ou gain de 134 € de Lisnard ; rien pour un gain de 28 € ; une ligne au salaire médian) {r}')
    # montants recalculés hors de l'app avec le même barème (personne seule) : Retailleau 14,1 (gain de 41,7 × 2 797 / 2 238 = 52,1 €/mois, review 41 ;
    # 12,5 avant) et Lisnard 28,3 €/mois au salaire moyen (2 797 €),
    # Glucksmann 15,6 au salaire médian (2 238 € ; barème de CSG du 4/11/2026, gain de 108,6 € entièrement imposable, review 45), Mélenchon 0 au SMIC (SMIC porté à
    # 1 700 €, impôt à son barème à 14 tranches, review 55 ; 19,2 au barème actuel : (19 020,96 − 11 855) × 11 % × 1,4525 − 915 = 229,94 €/an)
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="prive"]').click(); S.kids=0; g('s-year').value=1990; openSim.clear(); ['retailleau','lisnard','glucksmann','melenchon'].forEach(i=>openSim.add(i));
      const f=(id,v)=>{ presetVal=v; g('s-salary').value=v; sim(); const row=[...document.querySelectorAll(`#simres .srow[data-c="${id}"] .rw`)].find(x=>/hausse du salaire imposable/.test(x.textContent)); const m=row&&row.textContent.replace(/\\s+/g,' ').match(/([0-9]+) €\\/mois/); return m?+m[1]:0; };
      const out=[f('retailleau',2797), f('lisnard',2797), f('glucksmann',2238), f('melenchon',SQ.smic_net), f('lisnard',SQ.smic_net)]; presetVal=null; return out; })()""")
    # Lisnard au salaire moyen : (2 797 + 105,7) × 10,8 = 31 349,16 €, contre 30 207,60 avant ; passage du seuil de 30 230 et fin de la décote :
    # (2 357,00 − 2 017,29) / 12 = 28,31 €. Au SMIC : gain de 200 × 1 501,94 / 2 238 = 134,22 €. Revenu imposable (1 501,94 + 134,22) × 10,8
    # = 17 670,55 € ; (17 670,55 − 11 855) × 11 % = 639,71 ; décote 915 − 0,4525 × 639,71 = 625,53 ; (639,71 − 625,53) / 12 ≈ 1,2 € contre 0 avant.
    check(len(r) == 5 and all(abs(a - b) <= 1 for a, b in zip(r, [14.1, 28.3, 15.6, 0, 1.2])), f'simulateur : impôt sur la hausse du salaire égal au calcul de référence (14,1 ; 28,3 ; 15,6 ; 0 ; 1,2 €/mois, à 1 € près) {r}')
    # part fiscale entière dès le 2e enfant (Le Pen) : gain avec 2 enfants, rien avec 1, pas de double compte avec l'exonération des moins de 30 ans
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="prive"]').click(); g('s-salary').value=3500; openSim.clear(); openSim.add('le-pen');
      const f=(k,y)=>{ S.kids=k; g('s-year').value=y; sim(); return [...document.querySelectorAll('#simres .srow[data-c="le-pen"] .rw')].filter(x=>/^Impôt/.test(x.textContent.trim())).length; };
      return [f(2,1985), f(1,1985), f(2,2000)]; })()""")
    check(r == [1, 0, 1], f'simulateur : part fiscale dès le 2e enfant (1 ligne avec 2 enfants, aucune avec 1, une seule avant 30 ans) {r}')
    # relecture du 31/10 : tout candidat dont une fiche « enseignants » est comptée donne une ligne « Salaire enseignant »
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="enseignant"]').click(); S.kids=0; g('s-salary').value=2500; g('s-year').value=1985;
      openSim.clear(); D.candidates.forEach(c=>openSim.add(c.id)); sim();
      const want=D.candidates.filter(c=>c.measures.some(m=>/nseignant/.test(m.title)&&kept(m)&&has(m))).map(c=>c.id).sort();
      const got=[...document.querySelectorAll('#simres .srow')].filter(r=>[...r.querySelectorAll('.rw b')].some(b=>b.textContent==='Salaire enseignant')).map(r=>r.dataset.c).sort();
      return [want, got]; })()""")
    check(len(r[0]) >= 5 and r[0] == r[1], f'simulateur : une ligne « Salaire enseignant » chez chaque candidat dont une fiche « enseignants » est comptée {r}')
    # gel des prestations : seulement celles que le programme nomme (Lisnard : pensions seules ; Attal : allocations familiales et APL comprises)
    r = pg.evaluate("""(()=>{ const g=id=>document.getElementById(id); document.querySelector('#s-status [data-v="prive"]').click(); document.querySelector('#s-home [data-v="loc"]').click();
      S.kids=2; g('s-salary').value=1800; g('s-apl').value=200; openSim.clear(); ['lisnard','attal'].forEach(i=>openSim.add(i)); sim();
      const t=id=>document.querySelector(`#simres .srow[data-c="${id}"]`).innerText, out=[/revalorisées en 2028/.test(t('lisnard')), /Non revalorisées en 2028/.test(t('attal')), /APL non revalorisées en 2028/.test(t('attal'))];
      g('s-apl').value=0; S.kids=0; sim(); return out; })()""")
    check(r == [False, True, True], f'simulateur : aucune ligne « Non revalorisées en 2028 » chez Lisnard (gel des seules pensions), allocations et APL gelées chez Attal {r}')
    # --- review 43 (08/11/2026) : audit du simulateur
    ROW = """(id,lab)=>{ const rs=[...document.querySelectorAll(`#simres .srow[data-c="${id}"] .rw`)].filter(x=>x.querySelector('b').textContent===lab);
      return rs.map(x=>{ const m=x.querySelector('.v').textContent.replace(/\\s+/g,' ').match(/([+−-]?)\\s*([0-9 ]+) €/); return m?(m[1]==='−'||m[1]==='-'?-1:1)*+m[2].replace(/\\s/g,''):null; }); }"""
    PROF = """(p)=>{ const g=id=>document.getElementById(id); document.querySelector(`#s-status [data-v="${p.st}"]`).click(); document.querySelector(`#s-nat [data-v="${p.nat||'fr'}"]`).click();
      S.kids=p.kids||0; S.wealth=p.w||0; S.inh=p.inh||0; g('s-year').value=p.year||1990; g('s-res').value=p.lt5?'0':p.lt10?'5':'10'; g('s-work').checked=false; presetVal=p.sal; g('s-salary').value=p.sal;
      document.querySelector(`#s-foyer [data-v="${p.foyer||'seul'}"]`).click(); g('s-conj').value=p.conj||0; g('s-aspa').checked=!!p.aspa; g('s-cant').value=p.cant||0; if(p.baby!=null) g('s-baby').checked=p.baby;
      openSim.clear(); D.candidates.forEach(c=>openSim.add(c.id)); sim(); presetVal=null; return 1; }"""
    def row(c, lab): return pg.evaluate(f"(a)=>({ROW})(a[0],a[1])", [c, lab])
    def txt(c): return pg.evaluate(f"document.querySelector('#simres .srow[data-c=\"{c}\"]').innerText.replace(/\\s+/g,' ')")
    # (1) SMIC et point d'indice : le traitement d'un agent public est le plus élevé des deux, pas leur somme (Mélenchon, agent public au SMIC :
    # 1 700 − 1 501,94 = 198 € avant impôt, la hausse du point de 120 € comprise ; SMIC du 1/12/2026, décret du 25/11/2026, review 63 ; 222 € et 118 €
    # avec le SMIC de juin 2026, 1 477,93 €) ; au-dessus, la seule hausse du point (2 200 € : 176 €)
    pg.evaluate(f"({PROF})({{st:'public',sal:SQ.smic_net}})"); a = [row('melenchon', 'SMIC'), row('melenchon', "Point d'indice")]
    pg.evaluate(f"({PROF})({{st:'public',sal:2200}})"); b2 = [row('melenchon', 'SMIC'), row('melenchon', "Point d'indice")]
    check(a == [[198], []] and b2 == [[], [176]], f"simulateur : agent public, SMIC relevé et point d'indice non additionnés (198 € au SMIC, 176 € à 2 200 €) {a} {b2}")
    # (3) Lisnard, même règle qu'Attal : 200 € au salaire médian (montant minimal de « 200 à 400 € »), au prorata en dessous ; au-delà, la seule baisse
    # de la CSG (105,7 € au salaire moyen, au prorata), avec une note ; jamais les deux additionnés ; indépendants : la baisse de la CSG seule
    out = []
    for sal in (2238, 1119, 3000):
        pg.evaluate(f"({PROF})({{st:'prive',sal:{sal}}})"); out.append([row('lisnard', 'Revenu net'), 'seule la baisse de la CSG' in txt('lisnard')])
    pg.evaluate(f"({PROF})({{st:'independant',sal:2797}})"); out.append([row('lisnard', 'Revenu net'), 'seule la baisse de la CSG' in txt('lisnard')])
    check(out == [[[200], False], [[100], False], [[113], True], [[106], False]],
          f'simulateur : Lisnard, gain publié de 200 € au salaire médian, au prorata en dessous, baisse de la CSG seule au-delà avec une note, pas d\'addition des deux {out}')
    # (4) services obligatoires : même ligne pour les 17-25 ans, rémunération lue dans les données (Mélenchon 1 700 € pendant 9 mois, Glucksmann ≈ 620 €
    # pendant 10 mois) ; une note sans montant quand l'indemnité n'est pas publiée (Attal, Philippe) ; chaque candidat qui a une fiche de service retenue a l'un ou l'autre
    pg.evaluate(f"({PROF})({{st:'etudiant',sal:400,year:2006}})")
    sv = pg.evaluate("""D.candidates.filter(c=>c.measures.some(m=>/^service|engagement_civique/.test(m.id)&&kept(m))).map(c=>{ const r=document.querySelector(`#simres .srow[data-c="${c.id}"]`);
      const w=[...r.querySelectorAll('.rw')].find(x=>x.querySelector('b').textContent==='Service obligatoire'); return [c.id, w?w.querySelector('.v').textContent.replace(/\\s+/g,' '):(/(engagement civique|Service national) obligatoire[^.]*non calculé ici/.test(r.innerText)?'note':null)]; })""")
    sv = dict(sv)
    check(sv == {'melenchon': '1 700 €/mois pendant 9 mois', 'philippe': 'note', 'glucksmann': '≈ 620 €/mois pendant 10 mois', 'attal': 'note'},
          f'simulateur : service obligatoire des jeunes, même ligne et rémunération lue dans les données de chaque candidat, note sans montant publié {sv}')
    # (5) AAH : Mélenchon 1 700 € au maximum, soit +658,41 € pour tout allocataire (allocation différentielle) ; aides réservées : même condition que les
    # minima (Le Pen, étranger avec moins de 5 ans : AAH perdue « si la révision passe ») ; gel d'Attal (toutes les prestations) ; montant actuel = fiche du droit actuel
    pg.evaluate(f"({PROF})({{st:'aah',sal:SQ.aah}})"); a = [row('melenchon', 'AAH'), row('attal', 'Revalorisation'), row('le-pen', 'AAH')]
    pg.evaluate(f"({PROF})({{st:'aah',sal:800}})"); a.append(row('melenchon', 'AAH'))
    pg.evaluate(f"({PROF})({{st:'aah',sal:800,nat:'hors',lt5:true}})"); a += [row('le-pen', 'AAH'), row('zemmour', 'AAH'), row('lisnard', 'AAH'), row('retailleau', 'AAH')]
    # gel d'Attal : −1 041,59 × 2,3 % = −23,96 €, soit −24 € (inflation commune de la LFSS pour 2027)
    check(a == [[658], [-24], [], [658], [-800], [-800], [-800], [-800]] and pg.evaluate("SQ.aah===1041.59"),
          f'simulateur : AAH (Mélenchon +658 € pour tout allocataire, gel d\'Attal, perte selon la même condition que les minima chez les 4 candidats concernés) {a}')
    # Lisnard conserve l'abattement du droit actuel. Le Pen : sur une pension de 3 500 €, imposable 3 500 × 1,035 × 12 − 1 000 = 42 470 €.
    # Avec 2 enfants, 2,5 puis 3 parts : impôts (42 470 − parts × 11 855) × 11 % × 1,4525 − 915 = 1 135 puis 188 €, puis 0 avec l'abattement
    # de 4 347 € : gains successifs de 79 puis 16 €/mois, sans cumul de deux gains calculés sur la même base.
    pg.evaluate(f"({PROF})({{st:'retraite',sal:2300,year:1955}})")
    ab = row('lisnard', 'Impôt'); lis23 = txt('lisnard'); base23 = pg.evaluate("document.getElementById('sim-base').textContent")
    pg.evaluate(f"({PROF})({{st:'retraite',sal:3500,year:1955,kids:2}})"); lp = row('le-pen', 'Impôt')
    check(all(v >= 0 for v in ab) and 'Abattement de 10 % sur les pensions supprimé' not in lis23 and lp == [79, 16] and 'impôt sur le revenu estimé 1' in base23.replace(' ', ' '),
          f"simulateur : abattement des pensions maintenu chez Lisnard, part fiscale de Le Pen et impôt actuel affiché {ab} {lp}")
    pg.evaluate(f"({PROF})({{st:'aah',sal:800,nat:'ue',lt10:true}})")
    aah5 = [row('lisnard', 'AAH'), row('retailleau', 'AAH'), row('le-pen', 'AAH')]
    pg.evaluate(f"({PROF})({{st:'aah',sal:800,nat:'ue'}})")
    check(aah5 == [[-800], [], []] and row('lisnard', 'AAH') == [],
          f"simulateur : seul Lisnard exclut de l'AAH entre cinq et dix ans de résidence, aucune perte à partir de dix ans {aah5}")
    # (7) gains symétriques des pertes : durée du chômage allongée (Mélenchon, 2023 annulée : 24 mois) comme les baisses (Philippe et Zemmour : 12 mois), même ligne ;
    # ruptures conventionnelles exclues (Zemmour, rc = 0) dites en clair ; fin des jours de carence (non comptée) : une note sans montant
    pg.evaluate(f"({PROF})({{st:'chomage',sal:1100}})"); ch = [pg.evaluate(f"(()=>{{ const w=[...document.querySelectorAll('#simres .srow[data-c=\"{c}\"] .rw')].find(x=>x.querySelector('b').textContent==='Durée du chômage'); return w?w.querySelector('.v').textContent.replace(/\\s+/g,' '):null; }})()") for c in ('melenchon', 'philippe', 'zemmour')]
    rcz = "rupture conventionnelle : plus d'indemnisation" in txt('zemmour')
    pg.evaluate(f"({PROF})({{st:'public',sal:2200}})"); car = 'fin des jours de carence' in txt('melenchon') and not any(row('melenchon', 'Arrêt maladie'))
    check(ch == ['jusqu\'à +6 600 €', 'jusqu\'à −6 600 €', 'jusqu\'à −6 600 €'] and rcz and car, f'simulateur : durée du chômage dans les deux sens, même ligne ; ruptures conventionnelles exclues (Zemmour) ; carence de Mélenchon en note {ch} {rcz} {car}')
    # (8) notes sans montant pour les mesures comptées non calculables, même forme pour tous ; (10) hypothèse « agents publics » écrite (Attal, Retailleau)
    pg.evaluate(f"({PROF})({{st:'public',sal:2200,w:300000,inh:100000}})")
    nt = [bool(re.search(p, txt(c))) for c, p in (('melenchon', '100 % Sécu.*non calculé ici'), ('melenchon', 'inférieurs à 150 000 € exonérés'), ('le-pen', 'Soins dentaires.*non calculé ici'),
          ('le-pen', 'proche aidant.*non calculé ici'), ('le-pen', 'ramenée de 31,4 % à 30 %'), ('zemmour', "Fin de MaPrimeRénov'"), ('attal', 'agents publics'), ('retailleau', 'agents publics'))]
    check(all(nt), f'simulateur : notes des mesures comptées non calculables (100 % Sécu, héritages, soins dentaires, aidants, flat tax, MaPrimeRénov\'), hypothèse « agents publics » écrite {nt}')
    # --- review 45 (08/11/2026) : manques des candidats
    # (1) revenu d'incitation à l'activité (Retailleau, barème publié) : 550 € avec 15 h d'activité, à la place de la baisse uniforme de 30 % ; une
    # allocation actuelle plus basse dépend des revenus d'activité : une note sans montant
    pg.evaluate(f"({PROF})({{st:'minima',sal:650}})"); ria = [row('retailleau', 'Minima sociaux')]
    pg.evaluate(f"({PROF})({{st:'minima',sal:400}})"); ria += [row('retailleau', 'Minima sociaux'), 'votre allocation actuelle est sous 550 €' in txt('retailleau')]
    check(ria == [[-100], [], True], f'simulateur : revenu d\'incitation à l\'activité de Retailleau (650 € → 550 € ; sous 550 €, une note) {ria}')
    # (2) réduction d'impôt sur les intérêts d'emprunt (Retailleau) : plafond publié (400 € + 400 € par enfant), dans la limite de l'impôt, affiché « jusqu'à »
    # et non ajouté au total ; sans impôt, une note
    def credit(sal, kids):
        pg.evaluate(f"({PROF})({{st:'prive',sal:{sal},kids:{kids}}})"); pg.evaluate("(()=>{ document.querySelector('#s-home [data-v=\"credit\"]').click(); })()")
        w = pg.evaluate("(()=>{ const w=[...document.querySelectorAll('#simres .srow[data-c=\"retailleau\"] .rw')].find(x=>x.querySelector('b').textContent==='Crédit immobilier'); return w?w.querySelector('.v').textContent.replace(/\\s+/g,' '):null; })()")
        return [w, 'sans effet si vous ne payez pas' in txt('retailleau')]
    ce = [credit(4000, 2), credit(1500, 1)]; pg.evaluate("(()=>{ document.querySelector('#s-home [data-v=\"loc\"]').click(); })()")
    check(ce == [["jusqu'à +100 €/mois", False], [None, True]], f'simulateur : intérêts d\'emprunt de Retailleau (1 200 € par an au plus avec 2 enfants, rien sans impôt) {ce}')
    # (3) notes : AAH hors du plafond de 70 % du SMIC (Retailleau) ; minimum vieillesse à 1 000 € (2022, non reconfirmé) retiré chez Le Pen et Lisnard ;
    # notes sans montant de Mélenchon (taxe d'habitation, première tranche gratuite, loyers gelés) et de Le Pen (plus-values, demi-part des veufs, AAH)
    pg.evaluate(f"({PROF})({{st:'aah',sal:900}})"); n3 = ['hors handicap' in txt('retailleau'), 'seuil de pauvreté' in txt('le-pen')]
    pg.evaluate(f"({PROF})({{st:'retraite',sal:1500,year:1955}})"); n3 += ['1 000 €/mois' not in txt('le-pen') and '1 000 €/mois' not in txt('lisnard'), 'veuves et veufs' in txt('le-pen')]
    pg.evaluate("(()=>{ document.querySelector('#s-home [data-v=\"loc\"]').click(); })()"); pg.evaluate(f"({PROF})({{st:'prive',sal:1800}})")
    n3 += [all(x in txt('melenchon') for x in ("Taxe d'habitation", 'Première tranche gratuite', 'Loyers gelés'))]
    check(all(n3), f'simulateur : notes du 8/11 (AAH hors plafond, minimum vieillesse retiré, demi-part des veufs, notes de Mélenchon) {n3}')
    # --- review 47 (11/11/2026) : profils manquants, mêmes règles pour les 8
    # (1) couple marié ou pacsé : deux parts, revenu du conjoint, décote des couples ; impôt égal au calcul de référence ; réformes du quotient de chaque
    # candidat appliquées (Le Pen, part entière dès le 2e enfant ; Philippe, jeunes parents ; Mélenchon, fin du quotient conjugal sans enfant, note avec enfants)
    import json
    IRS_D = json.load(open(os.path.join(ROOT, 'pipeline', 'promesses-2027-data.json'))); IRS = IRS_D['statu_quo']['ir']
    def bar(q):
        T = IRS['tranches']; return sum((min(q, T[i + 1][0] if i < len(T) - 1 else 1e18) - thr) * r for i, (thr, r) in enumerate(T) if q > thr)
    def irref(net, conj, kids, couple, part2=False):
        R = 0.9 * 12 * IRS['net_imposable'] * (net + conj); nb = 2 if couple else 1
        parts = nb + (kids >= 1) * (0.5 if couple else 1) + (kids >= 2) * (1 if part2 else 0.5) + max(0, kids - 2)
        cap = (parts - 2) * 2 * IRS['plafond_demi_part'] if couple else (IRS['plafond_parent_isole'] + (parts - 2) * 2 * IRS['plafond_demi_part'] if kids >= 1 else 0)
        t = max(bar(R / parts) * parts, nb * bar(R / nb) - cap); dec = (IRS['decote_couple'] if couple else IRS['decote_seul']) - IRS['decote_taux'] * t
        return max(0, t - dec) if dec > 0 else t
    RT = """(a)=>{ const w=[...document.querySelectorAll(`#simres .srow[data-c="${a[0]}"] .rw`)].filter(x=>x.querySelector('b').textContent===a[1]&&new RegExp(a[2]).test(x.textContent));
      return w.map(x=>{ const m=x.querySelector('.v').textContent.replace(/\\s+/g,' ').match(/([+−-]?)\\s*([0-9 ]+) €/); return (m[1]==='−'||m[1]==='-'?-1:1)*+m[2].replace(/\\s/g,''); }); }"""
    def rowt(c, lab, pat): return pg.evaluate(RT, [c, lab, pat])
    def irbase(): return int(re.sub(r'\D', '', re.search(r'impôt sur le revenu estimé ([\d\s]+)€', pg.evaluate("document.getElementById('sim-base').textContent")).group(1)))
    pg.evaluate(f"({PROF})({{st:'prive',sal:3000,foyer:'couple',conj:1000}})")
    j = irref(3000, 1000, 0, True); cp = [irbase(), rowt('melenchon', 'Impôt', 'quotient conjugal'), 'pour le foyer' in pg.evaluate("document.getElementById('sim-base').textContent")]
    exp1 = [round(j), [-round((irref(3000, 0, 0, False) + irref(1000, 0, 0, False) - j) / 12)], True]
    pg.evaluate(f"({PROF})({{st:'prive',sal:4000,foyer:'couple',conj:2000,kids:2}})"); j2 = irref(4000, 2000, 2, True)
    cp += [irbase(), rowt('le-pen', 'Impôt', 'Part fiscale'), 'répartition des enfants' in txt('melenchon')]
    exp1 += [round(j2), [round((j2 - irref(4000, 2000, 2, True, part2=True)) / 12)], True]
    pg.evaluate(f"({PROF})({{st:'prive',sal:4000,foyer:'couple',conj:3000,kids:1,baby:true}})"); j3 = irref(4000, 3000, 1, True)
    cp += [rowt('philippe', 'Impôt', 'premières années.*couple avec enfants')]; exp1 += [[round(min(j3, 3000) / 12)]]
    pg.evaluate(f"({PROF})({{st:'prive',sal:3000}})"); cp += [irbase(), pg.evaluate("document.getElementById('f-conj').hidden")]; exp1 += [round(irref(3000, 0, 0, False)), True]
    check(cp == exp1 and exp1[1][0] < 0 and exp1[4][0] > 0, f'simulateur : couple (impôt du foyer au calcul de référence, fin du quotient conjugal de Mélenchon, part entière de Le Pen, jeunes parents de Philippe, note avec enfants) {cp} {exp1}')
    # Review 89 : à 5 000 € de pension nette, 10 % de 62 100 € dépasse le plafond restauré. Les deux assiettes sont dans la tranche à 30 % :
    # (4 537 − 1 000) × 30 % / 12 = 88,43 €/mois. Même plafond pour le couple (deux pensions de 3 000 €, 74 520 € imposables avant abattement).
    pg.evaluate(f"({PROF})({{st:'retraite',sal:5000,year:1955}})"); abat = [row('le-pen', 'Impôt')]
    pg.evaluate(f"({PROF})({{st:'retraite',sal:3000,foyer:'couple',conj:3000,year:1955}})"); abat.append(row('le-pen', 'Impôt'))
    check(abat == [[88], [88]], f"simulateur : Le Pen, ancien plafond rétabli une seule fois par foyer {abat}")
    # Zemmour, salarié seul : (5 000 × 1,036 × 10,8 − 11 855) × 4 % / 12 = 146,96 €, hors niches. Le gain de CSG est taxé au nouveau taux :
    # 500 × 0,739 × 0,9 × 26 % = 86,46 €/mois. Retraité : (5 000 × 1,035 × 12 − 1 000 − 11 855) × 4 % / 12 = 164,15 €.
    pg.evaluate(f"({PROF})({{st:'prive',sal:5000}})")
    iz = [rowt('zemmour', 'Impôt', 'quatre points de moins par tranche'), rowt('zemmour', 'Impôt', 'hausse du salaire imposable'), 'perte éventuelle non calculée' in txt('zemmour')]
    pg.evaluate(f"({PROF})({{st:'retraite',sal:5000,year:1955}})"); iz.append(row('zemmour', 'Impôt'))
    check(iz == [[147], [-86], True, [164]], f"simulateur : Zemmour, quatre points de moins, impôt sur le gain et sur les pensions {iz}")
    pg.evaluate(f"({PROF})({{st:'prive',sal:1800,nat:'hors',lt5:true,kids:2}})")
    check('un an de résidence' in pg.locator('#sim-base').inner_text() and 'titre de séjour' in pg.locator('#sim-base').inner_text(),
          'simulateur : délai de résidence indiqué dans le droit commun, sans présumer le titre de séjour')
    # (2) étudiant étranger : droits d'inscription « jusqu'à » l'écart publié chez Retailleau et Philippe (étudiant hors UE exonéré aujourd'hui), non ajouté au
    # total ; note sans montant chez Le Pen et Zemmour ; rien pour un étudiant français
    def sv(c): return pg.evaluate(f"document.querySelector('#simres .srow[data-c=\"{c}\"] .eur').textContent")
    DI = "(c)=>{ const w=[...document.querySelectorAll(`#simres .srow[data-c=\"${c}\"] .rw`)].find(x=>x.querySelector('b').textContent==='Droits d\\'inscription'); return w?w.querySelector('.v').textContent.replace(/\\s+/g,' '):null; }"
    pg.evaluate(f"({PROF})({{st:'etudiant',sal:400,year:2004,nat:'hors'}})")
    di = [pg.evaluate(DI, c) for c in ('retailleau', 'philippe', 'le-pen', 'zemmour')] + ['montant non publié' in txt('le-pen'), 'montant non publié' in txt('zemmour')]; m_h = sv('retailleau')
    pg.evaluate(f"({PROF})({{st:'etudiant',sal:400,year:2004,nat:'ue'}})"); di += [pg.evaluate(DI, 'retailleau'), sv('retailleau') == m_h]
    pg.evaluate(f"({PROF})({{st:'etudiant',sal:400,year:2004}})"); di += [any(pg.evaluate(DI, c) for c in ('retailleau', 'philippe')), 'frais de scolarité' in txt('le-pen')]
    check(di == ["jusqu'à −1 062 €/mois", "jusqu'à −308 €/mois", None, None, True, True, None, True, False, False],
          f'simulateur : droits d\'inscription des étudiants étrangers (Retailleau et Philippe « jusqu\'à », non ajouté ; Le Pen et Zemmour en note ; rien pour un Français) {di}')
    # (3) cantine : gain = frais indiqués chez le candidat qui propose la gratuité (Mélenchon) ; sans frais indiqués, une note ; curseur caché sans enfant
    pg.evaluate(f"({PROF})({{st:'prive',sal:1800,kids:2,cant:120}})")
    ca = [row('melenchon', 'Cantine'), sum(len(row(c, 'Cantine')) for c in pg.evaluate("D.candidates.map(c=>c.id)") if c != 'melenchon')]
    pg.evaluate(f"({PROF})({{st:'prive',sal:1800,kids:2}})"); ca += [row('melenchon', 'Cantine'), 'indiquez vos frais de cantine' in txt('melenchon')]
    pg.evaluate(f"({PROF})({{st:'prive',sal:1800,cant:120}})"); ca += [pg.evaluate("document.getElementById('f-cant').hidden"), row('melenchon', 'Cantine')]
    check(ca == [[120], 0, [], True, True, []], f'simulateur : cantine gratuite (Mélenchon, frais indiqués ; note sans frais ; rien sans enfant) {ca}')
    # (4) minimum vieillesse (1 062,37 € au plus, allocation différentielle : 1 062,37 − 500 ≈ 562 ; 1 337 − 1 062,37 ≈ 275) : hausse publiée de Mélenchon (1 337 €) ; perte selon la même condition que les
    # minima : seuils de résidence par candidat ; hors UE et moins de 10 ans, pas de minimum vieillesse dans le droit actuel.
    # Gel d’Attal : petites retraites épargnées ; couple : montant du couple, note chez Mélenchon.
    ids4 = ('melenchon', 'le-pen', 'lisnard', 'retailleau', 'zemmour')
    asp = []
    for nat, ans in (('fr', 10), ('hors', 10), ('ue', 0), ('hors', 0), ('ue', 5), ('hors', 5)):
        pg.evaluate(f"({PROF})({{st:'retraite',year:1955,sal:500,aspa:true,nat:'{nat}',lt5:{str(ans < 5).lower()},lt10:{str(ans < 10).lower()}}})"); asp.append([row(c, 'Minimum vieillesse') for c in ids4])
    asp.append(['pas de minimum vieillesse' in pg.evaluate("document.getElementById('sim-base').textContent")])
    pg.evaluate(f"({PROF})({{st:'retraite',year:1955,sal:500,aspa:true}})"); asp.append(['minimum vieillesse serait épargné' in txt('attal')])
    pg.evaluate(f"({PROF})({{st:'retraite',year:1955,sal:500,aspa:true,foyer:'couple',conj:300}})")
    # couple (review 60) : gel d'Attal jugé par personne (849,34 + 500 + 300 = 1 649,34 € pour deux, 824,67 € chacun, sous le seuil de 1 200 €) : épargné
    asp.append(['montant pour un couple non publié' in txt('melenchon'), 'minimum vieillesse 849 €/mois' in re.sub(r'\s+', ' ', pg.evaluate("document.getElementById('sim-base').textContent")), 'minimum vieillesse serait épargné' in txt('attal')])
    pg.evaluate(f"({PROF})({{st:'prive',sal:1800,aspa:true}})"); asp.append([pg.evaluate("document.getElementById('f-aspa').hidden")])
    # review 60 : Zemmour, aides réservées « aux Français » (Européens compris : perte aussi pour un Européen) ; Retailleau, minimum vieillesse hors de la
    # condition de 5 ans (livret du 12/11/2026 : « maintien du délai de dix ans pour le minimum vieillesse ») : aucune perte pour un Européen
    check(asp == [[[275], [], [], [], []], [[275], [], [], [], [-562]], [[275], [-562], [-562], [], [-562]], [[], [], [], [], []], [[275], [], [-562], [], [-562]], [[], [], [], [], []], [True], [True], [True, True, True], [True]],
          f'simulateur : minimum vieillesse (hausse de Mélenchon, pertes selon la condition des minima, hors UE déjà soumis à 10 ans, gel d\'Attal, couple) {asp}')
    # --- review 55 (21/11/2026) : barème de l'impôt sur le revenu de Mélenchon (14 tranches, de 0 à 70 %, amendement n° I-316 du groupe LFI au budget
    # 2027 ; garantie : jusqu'à 4 000 € net par mois, pas plus d'impôt qu'au barème actuel), recalculé ici hors de l'app : même revenu imposable, décote et
    # quotient familial actuels, actifs et retraités, seul, parent isolé ou en couple (après la fin du quotient conjugal sans enfant) ; perte comptée comme
    # le gain ; impôt sur un gain de salaire au barème du candidat ; notes sans montant (crédit d'impôt par enfant, cotisation sociale universelle)
    IRM = [t for c in IRS_D['candidates'] if c['id'] == 'melenchon' for t in [c['sim']['ir_bareme']]][0]
    check(len(IRM['tranches']) == 13 and IRM['tranches'][0] == [10653, 0.05] and IRM['tranches'][-1] == [400000, 0.7] and IRM['garantie'] == 4000,
          f"simulateur : barème de Mélenchon tel que publié (0 % jusqu'à 10 653 €, 13 tranches de 5 à 70 %, garantie à 4 000 €) {IRM['tranches'][:1]} {IRM['tranches'][-1:]}")
    def bar2(q, T): return sum((min(q, T[i + 1][0] if i < len(T) - 1 else 1e18) - thr) * r for i, (thr, r) in enumerate(T) if q > thr)
    def irx(net, conj, kids, couple, T, pens=False, plus=0):
        ni = IRS['net_imposable_pension'] if pens else IRS['net_imposable']; b = (net * ni + plus) * 12; bc = conj * ni * 12
        ab = lambda x: min(x, max(IRS['abat_pension_min'], x * 0.1)) if x > 0 else 0
        R = max(0, b + bc - min(IRS['abat_pension_max'], ab(b) + ab(bc))) if pens else 0.9 * (b + bc); nb = 2 if couple else 1
        parts = nb + (kids >= 1) * (0.5 if couple else 1) + (kids >= 2) * 0.5 + max(0, kids - 2)
        cap = (parts - 2) * 2 * IRS['plafond_demi_part'] if couple else (IRS['plafond_parent_isole'] + (parts - 2) * 2 * IRS['plafond_demi_part'] if kids >= 1 else 0)
        t = max(bar2(R / parts, T) * parts, nb * bar2(R / nb, T) - cap); dec = (IRS['decote_couple'] if couple else IRS['decote_seul']) - IRS['decote_taux'] * t
        return max(0, t - dec) if dec > 0 else t
    def irm(net, conj, kids, couple, pens=False, plus=0):
        n = irx(net, conj, kids, couple, IRM['tranches'], pens, plus)
        return min(n, irx(net, conj, kids, couple, IRS['tranches'], pens, plus)) if net <= 4000 and (not couple or conj <= 4000) else n
    def brow(): return rowt('melenchon', 'Impôt', '14 tranches, de 0')
    got, exp = [], []
    for p, ref in ((dict(st='prive', sal=2000), (2000, 0, 0, False, False)), (dict(st='prive', sal=3000), (3000, 0, 0, False, False)), (dict(st='prive', sal=6000), (6000, 0, 0, False, False)),
                   (dict(st='independant', sal=5000), (5000, 0, 0, False, False)), (dict(st='retraite', sal=3000, year=1955), (3000, 0, 0, False, True)),
                   (dict(st='retraite', sal=6000, year=1955), (6000, 0, 0, False, True)), (dict(st='prive', sal=4000, foyer='couple', conj=2000, kids=2), (4000, 2000, 2, True, False))):
        pg.evaluate(f"({PROF})({json.dumps(p)})"); got.append(brow()); a = irx(*ref[:4], IRS['tranches'], ref[4]); exp.append([round((a - irm(*ref)) / 12)])
    # couple sans enfant : fin du quotient conjugal au barème actuel (ligne inchangée), puis barème du candidat pour chacun, garantie pour chacun
    pg.evaluate(f"({PROF})({{st:'prive',sal:3000,foyer:'couple',conj:1000}})"); got += [rowt('melenchon', 'Impôt', 'quotient conjugal'), brow()]
    j = irx(3000, 1000, 0, True, IRS['tranches']); i0 = irx(3000, 0, 0, False, IRS['tranches']) + irx(1000, 0, 0, False, IRS['tranches'])
    exp += [[-round((i0 - j) / 12)], [round((i0 - irm(3000, 0, 0, False) - irm(1000, 0, 0, False)) / 12)]]
    check(got == exp and exp[0][0] > 0 and exp[2][0] < 0 and exp[5][0] < 0, f'simulateur : barème à 14 tranches de Mélenchon égal au calcul de référence (gains et pertes ; salarié, indépendant, retraité, couple) {got} {exp}')
    # garantie des 4 000 € : à 2 600 € net, le barème du candidat donnerait plus d'impôt qu'aujourd'hui ; ramené à l'impôt actuel, une note, pas de ligne
    g26 = [irx(2600, 0, 0, False, IRM['tranches']) > irx(2600, 0, 0, False, IRS['tranches']) + 1]
    pg.evaluate(f"({PROF})({{st:'prive',sal:2600}})"); g26 += [brow(), 'garantie des 4 000 € appliquée' in txt('melenchon')]
    # impôt sur un gain de salaire au barème du candidat (agent public à 3 500 €, point d'indice relevé) ; au SMIC porté à 1 700 €, rien
    pt = pg.evaluate("D.candidates.find(c=>c.id==='melenchon').sim.point_indice_pct")
    pg.evaluate(f"({PROF})({{st:'public',sal:3500}})"); gpl = 3500 * 0.8 * pt / 100 * IRS['net_imposable']
    g26 += [rowt('melenchon', 'Impôt', 'hausse du salaire imposable.*14 tranches'), [-round((irm(3500, 0, 0, False, plus=gpl) - irm(3500, 0, 0, False)) / 12)]]
    pg.evaluate(f"({PROF})({{st:'prive',sal:2500,kids:2}})"); g26 += ["Crédit d'impôt par enfant" in txt('melenchon')]
    pg.evaluate(f"({PROF})({{st:'prive',sal:1800}})"); g26 += ['Cotisation sociale universelle' in txt('melenchon'), 'seuils non publiés' not in txt('melenchon')]
    check(g26[:3] == [True, [], True] and g26[3] == g26[4] and g26[3][0] < 0 and all(g26[5:]),
          f"simulateur : garantie des 4 000 € (note, pas de ligne), impôt sur le gain de salaire au barème du candidat, notes du crédit d'impôt par enfant et de la cotisation sociale universelle {g26}")
    # (5) pas de débordement à 360 px avec les nouveaux réglages ouverts
    vp = pg.viewport_size; pg.set_viewport_size({'width': 360, 'height': 800})
    pg.evaluate(f"({PROF})({{st:'retraite',year:1955,sal:500,aspa:true,foyer:'couple',conj:300,kids:2,cant:100}})"); w1 = pg.evaluate('document.documentElement.scrollWidth')
    pg.evaluate(f"({PROF})({{st:'etudiant',sal:400,year:2004,nat:'hors'}})"); w2 = pg.evaluate('document.documentElement.scrollWidth')
    pg.set_viewport_size(vp)
    check(w1 <= 360 and w2 <= 360, f'simulateur : couple, minimum vieillesse, cantine et étudiant étranger sans débordement à 360 px {w1} {w2}')
    pg.evaluate(f"({PROF})({{st:'prive',sal:1800}})")
    check(not errs, f'aucune erreur JS {errs[:1]}')
    # sources faibles : nom d'hôte exact (aucune adresse franceinfo.fr étiquetée « agrégateur »), étiquette aussi sur les données d'entrée et en Vie quotidienne ;
    # depuis le 31/10, la Vie quotidienne ne cite plus d'agrégateur quand une source qui parle pour le candidat existe (il peut n'en rester aucun) : tout agrégateur
    # cité y reste étiqueté, et chaque thème avec des propositions a au moins une source qui n'est pas un site faible (l'étiquetage lui-même est vérifié par life.py)
    r = pg.evaluate("""(()=>{ const d=document.createElement('div'); d.innerHTML=D.candidates.flatMap(c=>c.measures.map(m=>measureCard(c,m))).join('');
      const tagged=li=>[...li.querySelectorAll('.tag')].some(t=>t.textContent==='agrégateur'), lis=[...d.querySelectorAll('li')].filter(li=>li.querySelector('a'));
      const fi=lis.filter(li=>hostOf(li.querySelector('a').href).endsWith('franceinfo.fr')), inW=[...d.querySelectorAll('.calc li')].filter(li=>li.querySelector('a')&&weak(li.querySelector('a').href));
      const life=Object.values(D.life).flat().flatMap(x=>x.sources), lfi=life.filter(s=>hostOf(s.url).endsWith('franceinfo.fr')), lw=life.filter(s=>weak(s.url)&&!/non officiel/.test(s.label));
      const fort=Object.values(D.life).flat().filter(x=>x.proposals.length).every(x=>x.sources.some(s=>!weak(s.url)&&!/non officiel/.test(s.label)));
      return [fi.length>0, fi.filter(tagged).length, inW.length>0 && inW.every(tagged), lfi.length>0 && lfi.every(s=>!/agrégateur/.test(s.label)), lw.every(s=>/agrégateur/.test(s.label)), fort]; })()""")
    check(r == [True, 0, True, True, True, True], f'sources : aucune adresse franceinfo.fr étiquetée « agrégateur » ; agrégateurs signalés sur les données d\'entrée et en Vie quotidienne ; chaque thème a une source qui n\'est pas un site faible {r}')
    # « Qu'est-ce qui peut passer ? » et répartition des verdicts : mêmes mesures que les totaux (hors mesures non confirmées et doublons)
    r = pg.evaluate("""(()=>{ go('accueil'); const O={bloque:0,tres_difficile:1,sous_conditions:2,faisable:3};
      const cells=[...document.querySelectorAll('#grid td button[data-m]')].map(b=>{ const c=cand(b.dataset.c), m=c.measures.find(x=>x.id===b.dataset.m);
        return kept(m) && c.measures.filter(x=>x.theme===m.theme&&kept(x)).every(x=>O[x.verdict]>=O[m.verdict]) && +b.dataset.n===c.measures.filter(x=>x.theme===m.theme&&kept(x)).length; });
      // colonne « Toutes » : répartition des verdicts égale aux mesures retenues de chaque candidat (8/11/2026)
      const alls=D.candidates.map(c=>{ const b=document.querySelector(`#grid td button[data-all][data-c="${c.id}"]`); return !!b && [...b.querySelectorAll('span')].reduce((a,s)=>a+ +s.textContent.replace(/\\D/g,''),0)===c.measures.filter(kept).length; });
      const tally=D.candidates.map(c=>{ cur=c.id; go('cand'); return [...document.querySelectorAll('#fhead .legend span')].reduce((a,s)=>a+ +s.textContent.split('·').pop(),0)===c.measures.filter(kept).length; });
      cur=D.candidates[0].id; go('accueil'); return [cells.length>0 && cells.every(Boolean), tally.every(Boolean), D.candidates.some(c=>c.measures.some(m=>!kept(m))), alls.every(Boolean)]; })()""")
    check(r == [True, True, True, True], f'« Qu\'est-ce qui peut passer ? » (verdict le plus contraignant et nombre de mesures par thème, répartition de tous les verdicts) sans les mesures hors total {r}')
    # sondages : date de la moyenne affichée à côté des intentions de vote (accueil et fiche), masquée avec les sondages
    r = pg.evaluate("""(()=>{ go('accueil'); const a=document.getElementById('poll-note'); go('cand'); const b=document.querySelector('#fhead .pdate'); go('accueil');
      if (blackout) return a.hidden && !b;
      if (a.hidden || !a.textContent.includes(D.sondages.date)) return false;
      if (!D.sondages.instituts.length) return !b && a.textContent.includes('aucune enquête dans la fenêtre');
      return !!b && b.textContent.includes(D.sondages.date); })()""")
    check(r, 'sondages : date de la moyenne affichée avec les intentions de vote')
    # Même base pour les deux objectifs de défense ; le calendrier change la part comptée en 2030.
    for cid, cout, calendrier in (('lisnard', '20,3', 'écart entier'), ('attal', '14,2', '70 %')):
        pg.goto(f'{URL}#{cid}.budget_defense')
        card = pg.locator(f'#m-{cid}-budget_defense .calc')
        card.wait_for(state='visible')
        calc = re.sub(r'\s+', ' ', card.inner_text())
        check(all(s in calc for s in (cout, calendrier, '75,7', '2,5 %')),
              f'{cid} : fiche défense accessible, coût et périmètres communs, échéance propre')
    for cid, destinataire in (('retailleau', "au proche qui l'accueille ou au département"), ('attal', "à l'aide sociale à l'enfance")):
        pg.goto(f'{URL}#{cid}.allocations_placement')
        card = pg.locator(f'#m-{cid}-allocations_placement')
        calc = card.locator('.calc')
        calc.wait_for(state='visible')
        text = re.sub(r'\s+', ' ', card.inner_text()).replace('’', "'")
        check(destinataire in text and re.sub(r'\s+', ' ', calc.locator('b').first.inner_text()).startswith('Notre calcul : 0 Md€/an')
              and 'L. 521-2' in text and 'le juge' in text.lower(),
              f'{cid} : allocations de placement à effet net nul, destinataire propre et droit actuel dans la fiche')
    for mid, preuves in (
        ('donations_petits_enfants', ('31 865 €', '100 000 €', 'toutes les donations')),
        ('plus_values_logements', ('pendant deux ans', 'dates', 'déjà exonérée')),
    ):
        pg.goto(f'{URL}#attal.{mid}')
        card = pg.locator(f'#m-attal-{mid}')
        card.locator('.calc').wait_for(state='visible')
        text = re.sub(r'\s+', ' ', card.inner_text()).lower()
        check('non chiffrable' in card.locator('.ours').inner_text() and all(p in text for p in preuves),
              f'Attal : {mid}, fiche ouverte avec le droit de référence, sans faux coût à zéro')
    # Vie quotidienne : chaque thème avec des propositions a son étiquette d'efficacité (calculée à partir des lectures)
    # bloc « études » retiré le 8/11/2026 : ni texte d'étude ni étiquette d'efficacité publiés ; chaque thème avec propositions garde ses sources
    check(pg.evaluate("Object.values(D.life).flat().every(x=>!('evidence' in x)&&!('evidence_level' in x)&&(!x.proposals.length||x.sources.length>0)) && !document.querySelector('.ev-tag')"), "Vie quotidienne : pas de bloc « études », des sources pour chaque thème avec propositions")
    # typographie : un nombre et son unité ne sont jamais coupés (résumé de Glucksmann à 360 px : le montant du SMIC, « 1 700 € », sur une ligne)
    pg.set_viewport_size({'width': 360, 'height': 800})
    r = pg.evaluate("""(()=>{ cur='glucksmann'; go('cand'); const p=document.querySelector('#fhead p'), n=[...p.childNodes].find(x=>x.nodeType===3&&/\\d\\u202f\\d{3}\\u00a0€/.test(x.textContent));
      if(!n) return [false]; const mt=n.textContent.match(/\\d{1,3}(?:\\u202f\\d{3})+\\u00a0€/), i=mt.index, rg=document.createRange(); rg.setStart(n,i); rg.setEnd(n,i+mt[0].length);
      const tops=new Set([...rg.getClientRects()].map(x=>Math.round(x.top))); cur=D.candidates[0].id; go('accueil');
      return [true, tops.size===1, !/\\d (?:Md€|€|%)/.test(JSON.stringify(D))]; })()""")
    check(r == [True, True, True], f'typographie : nombres et unités insécables (résumé de Glucksmann à 360 px) {r}')
    pg.set_viewport_size({'width': 390, 'height': 844})
    # sondages : chiffre affiché = moyenne des milieux de fourchette par institut, candidats rangés selon cette moyenne ; à égalité exacte, ordre de la
    # mise à jour précédente (« ordre_precedent », décision du 27/11/2026)
    import json
    SG = json.load(open(os.path.join(ROOT, 'pipeline', 'data', 'sondages.json')))
    from statistics import mean
    moy = {c: mean(sum(i['scores'][c]) / 2 for i in SG['instituts'] if c in i['scores'])
           for c in SG['ordre_precedent'] if any(c in i['scores'] for i in SG['instituts'])}
    r = pg.evaluate("D.candidates.map(c=>[c.id, c.poll])")
    ordre = sorted(SG['ordre_precedent'], key=lambda c: -round(moy.get(c, -1), 9))
    check([c for c, _ in r] == ordre and all((abs(float(v[:-2].replace(',', '.')) - moy[c]) <= 0.05 + 1e-9) if c in moy else v == '' for c, v in r),
          f'sondages : moyenne des instituts affichée, candidats rangés selon elle (égalité : ordre précédent) {r}')
    if any(len(i['scores']) < len(ordre) for i in SG['instituts']):
        check(pg.locator('#poll-note').is_visible() and "instituts variables selon le candidat" in pg.locator('#poll-note').inner_text(),
              "sondages : la couverture variable est signalée à côté des scores")
    # aperçu des liens partagés (WhatsApp, réseaux sociaux) et référencement de l'accueil
    import struct
    P = os.path.join(ROOT, 'public')
    idx = open(os.path.join(P, 'index.html')).read()
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', idx, re.S)
    check(all(x in idx for x in ('property="og:image" content="https://', 'name="twitter:card" content="summary_large_image"', 'rel="canonical"', 'property="og:title"', 'name="description"'))
          and lds and all(json.loads(x) for x in lds), "partage : image d'aperçu, titre, description, adresse canonique, données structurées valides")
    check(struct.unpack('>II', open(os.path.join(P, 'og.png'), 'rb').read(24)[16:24]) == (1200, 630) and os.path.getsize(os.path.join(P, 'og.png')) < 600_000,
          "partage : image d'aperçu 1200 × 630, moins de 600 Ko (limite de WhatsApp)")
    sm, rb = open(os.path.join(P, 'sitemap.xml')).read(), open(os.path.join(P, 'robots.txt')).read()
    check('<loc>https://' in sm and 'Sitemap: https://' in rb, 'référencement : plan du site et robots.txt')
    # Frais bancaires : la borne basse du gain annuel ne double pas pour un couple.
    pg.evaluate("go('moi')")
    resume = pg.locator('#simres .srow[data-c="le-pen"] > button')
    if resume.get_attribute("aria-expanded") == "false": resume.click()
    frais = pg.locator('#simres .srow[data-c="le-pen"] .rw').filter(has_text="Frais bancaires")
    solo = frais.locator(".v").all_text_contents()
    pg.locator('#s-foyer [data-v="couple"]').click()
    check(solo == frais.locator(".v").all_text_contents() == ["+8 €/mois"], "simulateur : les frais bancaires comptent 100 € par an une seule fois par foyer")
    b.close()
sys.exit(1 if fail else 0)
