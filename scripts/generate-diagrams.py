from pathlib import Path
import json
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

OUT=Path(__file__).resolve().parents[1]/'assets'/'diagrams'
OUT.mkdir(parents=True, exist_ok=True)
C={'bg':'#F5F0E8','ink':'#1A1A18','muted':'#58574F','jade':'#2D6A4F','gold':'#A07C3C','pale':'#E9EEE6','border':'#CFC9B9','white':'#FFFCF5','amber':'#F2E6D0'}
def text(x,y,s,size=23,weight=500,fill='ink',anchor='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="system-ui, -apple-system, sans-serif" font-size="{size}" font-weight="{weight}" fill="{C[fill]}">{escape(s)}</text>'
def rect(x,y,w,h,fill='white',stroke='border',rx=9):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{C[fill]}" stroke="{C[stroke]}" stroke-width="2"/>'
def line(x1,y1,x2,y2,arrow=False,dash=False,color='jade'):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{C[color]}" stroke-width="2.6" fill="none" stroke-linecap="round"'+(' marker-end="url(#arrow)"' if arrow else '')+(' stroke-dasharray="6 6"' if dash else '')+'/>'
def path(d,arrow=False,color='jade'):
    return f'<path d="{d}" stroke="{C[color]}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"'+(' marker-end="url(#arrow)"' if arrow else '')+'/>'
def icon(x,y,kind,col='jade'):
    # each symbol fits a 32 x 32 bounding box
    shapes={
      'file':'<path d="M6 3h13l7 7v19H6z M19 3v8h7 M10 17h12 M10 22h12"/>',
      'map':'<path d="M5 8l7-4 8 4 7-4v22l-7 4-8-4-7 4z M12 4v22 M20 8v22"/>',
      'browser':'<rect x="3" y="5" width="27" height="23" rx="3"/><path d="M3 11h27 M8 8h1 M12 8h1 M11 17l-3 3 3 3 M21 17l3 3-3 3 M17 15l-2 10"/>',
      'check':'<circle cx="16" cy="16" r="13"/><path d="m9 16 5 5 9-10"/>',
      'code':'<path d="m11 7-9 9 9 9 M21 7l9 9-9 9 M19 4l-6 24"/>',
      'data':'<ellipse cx="16" cy="7" rx="12" ry="5"/><path d="M4 7v18c0 3 5.4 5 12 5s12-2 12-5V7 M4 16c0 3 5.4 5 12 5s12-2 12-5"/>',
      'mail':'<rect x="3" y="7" width="27" height="19" rx="2"/><path d="m4 8 12 11 13-11"/>',
      'book':'<path d="M16 8C12 3 7 3 3 5v22c5-2 9-1 13 3 4-4 8-5 13-3V5c-4-2-9-2-13 3z M16 8v22"/>',
      'target':'<circle cx="16" cy="16" r="13"/><circle cx="16" cy="16" r="8"/><circle cx="16" cy="16" r="3"/>',
      'report':'<path d="M6 3h20v26H6z M10 10h12 M10 16h12 M10 22h6"/>',
      'warn':'<path d="m16 3 14 25H2z M16 11v8 M16 23h.1"/>',
      'replay':'<path d="M7 11a11 11 0 1 1-1 13 M7 11V3 M7 11h8"/>',
      'layers':'<path d="m16 3 14 8-14 8L2 11z M2 17l14 8 14-8 M2 23l14 8 14-8"/>'
    }
    return f'<g transform="translate({x} {y})" stroke="{C[col]}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round">{shapes[kind]}</g>'
def box(x,y,w,h,label,sub,kind,fill='white',col='jade'):
    s=rect(x,y,w,h,fill)
    s+=icon(x+15,y+(h-32)//2,kind,col)
    s+=text(x+58,y+30,label,22,650)
    s+=text(x+58,y+52,sub,17,470,'muted')
    return s
def chip(x,y,w,label):
    return rect(x,y,w,42,'white','border',21)+text(x+w/2,y+27,label,20,600,'ink','middle')
def titlebar(title,subtitle):
    return text(32,38,title,29,680)+text(32,68,subtitle,19,450,'muted')+line(32,84,648,84,color='gold')
def base(id,title,desc,body,h=600):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 {h}" role="img" aria-labelledby="{id}-title {id}-desc" focusable="false">
<title id="{id}-title">{escape(title)}</title>
<desc id="{id}-desc">{escape(desc)}</desc>
<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="strokeWidth"><path d="M1 1L7 4 1 7" fill="none" stroke="#2D6A4F" stroke-width="1.2" stroke-linejoin="round"/></marker></defs>
<rect width="680" height="{h}" rx="16" fill="#F5F0E8"/>
{body}
</svg>'''
def save(name,lang,title,desc,body,h=600):
    filename={'invoice-reader':'invoice','ppr-xml':'xml','ppr-culture':'culture','ppr-solution':'solution','coursite':'coursite','odoo-result':'odoo-result'}[name]
    p=OUT/f'{filename}.{lang}.svg'
    s=base(name+'-'+lang,title,desc,body,h)
    ET.fromstring(s)
    p.write_text(s,encoding='utf-8')
def reader(L):
    fr=L=='fr'
    title='Du fichier à la facture lisible' if fr else 'From file to readable invoice'
    sub='Lecture locale • navigateur' if fr else 'Local reading • in the browser'
    b=titlebar(title,sub)
    b+=chip(64,106,184,'Factur-X PDF')+chip(267,106,146,'UBL XML')+chip(432,106,184,'CII XML')
    b+=path('M156 148 V171 H524 V148')+line(340,148,340,199,True)
    b+=rect(40,205,600,257,'pale','jade',15)
    b+=icon(60,221,'browser')+text(104,245,'Navigateur • traitement local' if fr else 'Browser • local processing',23,650,'jade')
    b+=box(70,264,540,70,'Extraction des données' if fr else 'Data extraction','Identification des champs' if fr else 'Identify invoice fields','code')
    b+=line(340,334,340,360,True)
    b+=box(70,366,540,70,'Facture lisible' if fr else 'Readable invoice','Parties, lignes, montants, taxes' if fr else 'Parties, lines, totals and taxes','report')
    b+=rect(40,484,600,70,'amber','border')+icon(58,503,'warn','gold')
    b+=text(105,513,'Lecture uniquement' if fr else 'Reading only',22,650)+text(105,537,'Ni envoi de fichier ni validation réglementaire' if fr else 'No file upload or regulatory validation',17,450,'muted')
    desc='Factur-X, UBL et CII sont lus dans le navigateur, où les champs sont extraits puis présentés. Aucun envoi de fichier ni validation réglementaire.' if fr else 'Factur-X, UBL and CII are read in the browser. Fields are extracted and displayed. No file upload or regulatory validation.'
    save('invoice-reader',L,title,desc,b,579)
def xml(L):
    fr=L=='fr'; title='Du catalogue XML à l’ERP' if fr else 'From XML catalogue to ERP'
    b=titlebar(title,'Transformation, contrôle et traçabilité' if fr else 'Transformation, checks and traceability')
    b+=box(99,104,482,70,'Catalogue fournisseur XML' if fr else 'Supplier XML catalogue','Échantillon fictif' if fr else 'Synthetic sample','file')+line(340,174,340,194,True)
    b+=box(99,201,482,70,'Mapping et contrôles' if fr else 'Mapping and checks','Correspondances et règles' if fr else 'Field matching and rules','code','pale')
    b+=path('M340 271 V290 H169 V309',True)+path('M340 290 H506 V309',True)
    b+=box(30,316,285,70,'CSV accepté' if fr else 'Accepted CSV','Lignes exploitables' if fr else 'Usable rows','check','pale')
    b+=box(365,316,285,70,'Rapport d’écarts' if fr else 'Exception report','Lignes mises à part' if fr else 'Rows set aside','warn','amber','gold')
    b+=line(169,386,169,415,True)
    b+=box(30,422,285,70,'Odoo (test)' if fr else 'Odoo (sandbox)','Import des tarifs' if fr else 'Price import','data')
    b+=line(169,492,169,521,True)
    b+=box(30,528,285,70,'Rejeu contrôlé' if fr else 'Controlled replay','Sans doublon' if fr else 'No duplicates','replay','pale')
    b+=text(368,442,'Traitement des écarts' if fr else 'Review exceptions',20,650,'muted')
    b+=text(368,469,'avant un nouvel import' if fr else 'before any new import',17,450,'muted')
    b+=path('M506 386 V416',False,'gold')
    b+=text(369,565,'Démonstration locale' if fr else 'Local demonstration',18,600,'jade')
    b+=text(369,590,'Pas de données client' if fr else 'No client data',17,450,'muted')
    desc='Un catalogue XML fictif passe par un mapping et des contrôles. Les lignes acceptées sont exportées en CSV puis importées dans Odoo de test; le rejeu ne crée pas de doublon. Les anomalies sont séparées dans un rapport.' if fr else 'A synthetic XML catalogue goes through mapping and checks. Accepted rows are exported as CSV and imported into sandbox Odoo; replay creates no duplicates. Exceptions are reported separately.'
    save('ppr-xml',L,title,desc,b,623)
def culture(L):
    fr=L=='fr'; title='Des notices à l’atlas culturel' if fr else 'From records to cultural atlas'
    b=titlebar(title,'Interopérabilité et provenance' if fr else 'Interoperability and provenance')
    b+=box(99,104,482,70,'Notices publiques' if fr else 'Public records','Données de patrimoine' if fr else 'Cultural heritage data','file')+line(340,174,340,194,True)
    b+=box(99,201,482,70,'Transformation XSLT' if fr else 'XSLT transformation','Structure LIDO' if fr else 'LIDO structure','code')+line(340,271,340,291,True)
    b+=box(99,298,482,70,'Contrôles LIDO' if fr else 'LIDO checks','XSD & règles documentaires' if fr else 'XSD and record rules','check','pale')
    b+=path('M340 368 V387 H153 V405',True)+path('M340 387 H512 V405',True)
    b+=box(30,412,285,70,'Atlas / notices' if fr else 'Atlas / records','Notices qualifiées' if fr else 'Accepted records','map','pale')
    b+=box(365,412,285,70,'Mise à part' if fr else 'Quarantine','Notices à revoir' if fr else 'Records for review','warn','amber','gold')
    b+=line(173,482,173,508,True)
    b+=rect(30,514,620,97,'white','border')+text(48,543,'Relations de lieux attestées' if fr else 'Documented place relations',22,650)
    b+=chip(48,556,174,'Création' if fr else 'Creation')+chip(250,556,178,'Provenance')+chip(456,556,178,'Conservation' if fr else 'Holding place')
    b+=line(222,577,247,577,True)+line(428,577,453,577,True)
    desc='Les notices publiques sont transformées avec XSLT au format LIDO, contrôlées puis publiées dans l’atlas si elles sont qualifiées. Les notices problématiques restent à part. La provenance relie les lieux documentés, sans inventer des coordonnées.' if fr else 'Public records are transformed into LIDO using XSLT, checked and shown in the atlas when accepted. Problem records remain separate. Provenance connects documented places without inventing coordinates.'
    save('ppr-culture',L,title,desc,b,635)
def solution(L):
    fr=L=='fr'; title='Un formulaire sans serveur dédié' if fr else 'A form without a dedicated server'
    b=titlebar(title,'Schéma de fonctionnement' if fr else 'Illustrative workflow')
    b+=box(80,108,520,82,'Site web statique' if fr else 'Static website','Page et formulaire de contact' if fr else 'Page and contact form','browser')
    b+=line(340,190,340,251,True)+text(355,225,'Soumission HTTPS' if fr else 'HTTPS submission',18,500,'muted')
    b+=box(80,258,520,82,'Google Apps Script','Réception et traitement' if fr else 'Receive and process submission','code','pale')
    b+=line(340,340,340,401,True)+text(355,375,'Transmission' if fr else 'Forward message',18,500,'muted')
    b+=box(80,408,520,82,'Boîte de contact' if fr else 'Contact mailbox','Lecture et suivi du message' if fr else 'Read and follow up on message','mail')
    b+=rect(80,516,520,62,'amber','border')+text(340,541,'Exemple d’architecture' if fr else 'Architecture example',21,650,'ink','middle')+text(340,563,'Pas une preuve d’envoi en direct' if fr else 'Not evidence of live delivery',16,450,'muted','middle')
    desc='Un formulaire sur un site statique transmet une soumission HTTPS à Google Apps Script, qui traite la demande et achemine un message vers la boîte de contact. C’est un schéma d’architecture, pas une preuve d’envoi.' if fr else 'A static website contact form submits over HTTPS to Google Apps Script, which processes the request and forwards a message to the contact mailbox. This is an architecture diagram, not evidence of delivery.'
    save('ppr-solution',L,title,desc,b,602)
def coursite(L):
    fr=L=='fr'; title='Du besoin à la révision' if fr else 'From learning goal to revision'
    b=titlebar(title,'Organisation pédagogique' if fr else 'Learning structure')
    steps=[
      ('Objectif de formation','Savoir expliquer ou réaliser','target'),
      ('Parcours en modules','Progression par notions','layers'),
      ('Exemples et exercices','Comprendre puis appliquer','book'),
      ('Révision','Revenir sur les points clés','replay')
    ] if fr else [
      ('Learning goal','Explain or perform a task','target'),
      ('Modular pathway','Progress through concepts','layers'),
      ('Examples and exercises','Understand, then apply','book'),
      ('Revision','Revisit key concepts','replay')
    ]
    for i,(label,sub,kind) in enumerate(steps):
        y=105+i*110
        b+=box(90,y,500,78,label,sub,kind,'pale' if i==3 else 'white')
        if i<3:b+=line(340,y+78,340,y+103,True)
    b+=path('M590 474 H627 V254 H595',True)
    b+=text(90,557,'Parcours illustratif • contenu en évolution' if fr else 'Illustrative learning path • evolving content',18,450,'muted')
    desc='Une progression pédagogique commence par un objectif, puis des modules, des exemples et exercices, et enfin la révision. Le cycle encourage à revenir aux modules pour approfondir.' if fr else 'An illustrative learning pathway begins with a goal, proceeds through modules, examples and exercises, and ends with revision. The cycle encourages revisiting modules.'
    save('coursite',L,title,desc,b,582)
def odoo_result(L):
    fr=L=='fr'
    r=json.loads((OUT.parent/'evidence'/'odoo-demo.json').read_text())
    e=r['example']
    assert r['data']=='synthetic' and e['same_record_id']
    assert r['replay_equal'] and r['duplicates_on_replay']==0
    title='Import Odoo : résultat observé' if fr else 'Odoo import: observed result'
    sub='09/12/2026 • base locale de test' if fr else '9 Dec 2026 • local test database'
    b=titlebar(title,sub)
    b+=rect(40,105,600,62,'white')+text(60,144,f"{r['input_rows']} "+('lignes XML fictives' if fr else 'synthetic XML rows'),24,650)
    b+=line(340,167,340,188,True)
    b+=rect(30,194,300,88,'pale')+text(52,230,str(r['accepted_rows']),34,700,'jade')+text(52,258,'Lignes importables' if fr else 'Importable rows',19,550)
    b+=rect(350,194,300,88,'amber')+text(372,230,str(r['held_rows']),34,700,'gold')+text(372,258,'Lignes à revoir' if fr else 'Rows held for review',19,550)
    b+=rect(30,303,620,108,'white')+text(52,333,e['reference']+' • '+('mise à jour' if fr else 'update'),23,650)
    old=e['before'].replace('.',',')+' €' if fr else '€'+e['before']
    new=e['after'].replace('.',',')+' €' if fr else '€'+e['after']
    b+=text(52,370,old,27,600)+line(184,361,240,361,True)+text(264,370,new,27,700,'jade')
    b+=text(52,396,'Même identifiant de tarif' if fr else 'Same price record ID',17,450,'muted')
    b+=rect(30,430,300,88,'pale')+text(52,466,str(r['created']),34,700,'jade')+text(52,494,'Tarifs créés' if fr else 'New price records',19,550)
    b+=rect(350,430,300,88,'pale')+text(372,466,str(r['duplicates_on_replay']),34,700,'jade')+text(372,494,'Doublon au rejeu' if fr else 'Duplicates on replay',19,550)
    b+=text(32,552,'Données fictives · aucune écriture en production' if fr else 'Synthetic data · no production writes',17,550,'muted')
    b+=text(32,577,'Synthèse du rapport de test, pas une capture.' if fr else 'Summary of the test report, not a screenshot.',17,450,'muted')
    desc=f"{r['input_rows']} lignes fictives : {r['accepted_rows']} acceptées, {r['held_rows']} écartées. Un tarif est mis à jour avec le même identifiant et quatre sont créés. Le rejeu ne crée aucun doublon." if fr else f"{r['input_rows']} synthetic rows: {r['accepted_rows']} accepted, {r['held_rows']} held. One price is updated with the same record ID and four are created. Replay creates no duplicates."
    save('odoo-result',L,title,desc,b,600)

for L in ('fr','en'):
    for maker in (reader,xml,culture,solution,coursite,odoo_result):
        maker(L)
print('Generated',len(list(OUT.glob('*.svg'))),'SVG files')
