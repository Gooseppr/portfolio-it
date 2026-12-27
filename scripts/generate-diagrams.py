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
def group(x,y,w,h,fill='white',stroke='border'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{C[fill]}" stroke="{C[stroke]}" stroke-width="1.8" stroke-dasharray="7 5"/>'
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
    if sub:
        s+=text(x+58,y+28,label,22,650)
        s+=text(x+58,y+50,sub,17,470,'muted')
    else:
        s+=text(x+58,y+h/2+7,label,20,650)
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
    filename={'invoice-reader':'invoice','ppr-xml':'xml','ppr-culture':'culture','ppr-solution':'solution','coursite':'coursite','odoo-result':'odoo-result'}.get(name,name)
    p=OUT/f'{filename}.{lang}.svg'
    s=base(name+'-'+lang,title,desc,body,h)
    ET.fromstring(s)
    p.write_text(s,encoding='utf-8')
def reader(L):
    fr=L=='fr'
    title='Du fichier à la facture lisible' if fr else 'From file to readable invoice'
    sub='Lecture locale • navigateur' if fr else 'Local reading • in the browser'
    b=titlebar(title,sub)
    b+=group(40,104,600,100)
    b+=text(340,130,'Un fichier au choix' if fr else 'Choose one input file',20,650,'ink','middle')
    b+=chip(56,145,192,'Factur-X PDF')+chip(267,145,146,'UBL XML')+chip(432,145,192,'CII XML')
    b+=line(340,204,340,243,True)
    b+=rect(40,250,600,277,'pale','jade',15)
    b+=icon(60,266,'browser')+text(104,290,'Navigateur • traitement local' if fr else 'Browser • local processing',23,650,'jade')
    b+=box(70,309,540,70,'Extraction des données' if fr else 'Data extraction','Identification des champs' if fr else 'Identify invoice fields','code')
    b+=line(340,379,340,423,True)
    b+=box(70,430,540,70,'Facture lisible' if fr else 'Readable invoice','Parties, lignes, montants, taxes' if fr else 'Parties, lines, totals and taxes','report')
    b+=rect(40,549,600,70,'amber','border')+icon(58,568,'warn','gold')
    b+=text(105,578,'Lecture uniquement' if fr else 'Reading only',22,650)+text(105,602,'Ni envoi de fichier ni validation réglementaire' if fr else 'No file upload or regulatory validation',17,450,'muted')
    desc='Factur-X, UBL et CII sont lus dans le navigateur, où les champs sont extraits puis présentés. Aucun envoi de fichier ni validation réglementaire.' if fr else 'Factur-X, UBL and CII are read in the browser. Fields are extracted and displayed. No file upload or regulatory validation.'
    save('invoice-reader',L,title,desc,b,644)
def xml(L):
    fr=L=='fr'; title='Du catalogue XML à l’ERP' if fr else 'From XML catalogue to ERP'
    b=titlebar(title,'Transformation, contrôle et traçabilité' if fr else 'Transformation, checks and traceability')
    b+=box(99,104,482,70,'Catalogue fournisseur XML' if fr else 'Supplier XML catalogue','Échantillon fictif' if fr else 'Synthetic sample','file')+line(340,174,340,209,True)
    b+=box(99,216,482,70,'Mapping et contrôles' if fr else 'Mapping and checks','Correspondances et règles' if fr else 'Field matching and rules','code','pale')
    b+=path('M340 286 V310 H190 V344',True)+path('M340 310 H512 V344',True)
    b+=group(24,350,330,293,'pale','jade')+group(376,350,280,293,'amber','gold')
    b+=text(189,378,'À IMPORTER' if fr else 'IMPORT PATH',17,700,'jade','middle')
    b+=text(516,378,'À REVOIR' if fr else 'REVIEW PATH',17,700,'ink','middle')
    b+=box(41,392,296,65,'CSV accepté' if fr else 'Accepted CSV','Lignes exploitables' if fr else 'Usable rows','check')
    b+=line(189,457,189,480,True)
    b+=box(41,486,296,65,'Odoo (test)' if fr else 'Odoo (sandbox)','Import des tarifs' if fr else 'Price import','data')
    b+=line(189,551,189,574,True)
    b+=box(41,580,296,48,'Rejeu sans doublon' if fr else 'Replay: 0 duplicates','','replay')
    b+=icon(501,406,'warn','gold')
    b+=text(516,465,'Rapport d’écarts' if fr else 'Exception report',22,650,'ink','middle')
    b+=text(516,493,'Lignes mises à part' if fr else 'Rows set aside',19,500,'muted','middle')
    b+=line(405,516,627,516,color='gold')
    b+=text(516,551,'Aucun import' if fr else 'Not imported',20,700,'ink','middle')
    b+=text(516,577,'avant correction' if fr else 'until corrected',18,500,'muted','middle')
    b+=text(340,674,'Démonstration locale • pas de données client' if fr else 'Local demonstration • no client data',18,500,'muted','middle')
    desc='Un catalogue XML fictif passe par un mapping et des contrôles. Les lignes acceptées sont exportées en CSV puis importées dans Odoo de test; le rejeu ne crée pas de doublon. Les anomalies sont séparées dans un rapport.' if fr else 'A synthetic XML catalogue goes through mapping and checks. Accepted rows are exported as CSV and imported into sandbox Odoo; replay creates no duplicates. Exceptions are reported separately.'
    save('ppr-xml',L,title,desc,b,700)
def culture(L):
    fr=L=='fr'; title='Des notices à l’atlas culturel' if fr else 'From records to cultural atlas'
    b=titlebar(title,'Interopérabilité et provenance' if fr else 'Interoperability and provenance')
    b+=box(99,104,482,70,'Notices publiques' if fr else 'Public records','Données de patrimoine' if fr else 'Cultural heritage data','file')+line(340,174,340,194,True)
    b+=box(99,201,482,70,'Transformation XSLT' if fr else 'XSLT transformation','Structure LIDO' if fr else 'LIDO structure','code')+line(340,271,340,291,True)
    b+=box(99,298,482,70,'Contrôles LIDO' if fr else 'LIDO checks','XSD & règles documentaires' if fr else 'XSD and record rules','check','pale')
    b+=path('M340 368 V392 H212 V425',True)+path('M340 392 H535 V425',True)
    b+=group(24,431,378,243,'pale','jade')+group(421,431,235,243,'amber','gold')
    b+=text(213,459,'NOTICES ACCEPTÉES' if fr else 'ACCEPTED RECORDS',17,700,'jade','middle')
    b+=box(41,474,344,66,'Atlas / notices' if fr else 'Atlas / records','Vue accessible' if fr else 'Accessible view','map')
    b+=line(213,540,213,561,True)
    b+=rect(41,568,344,90,'white')+text(213,594,'Lieux documentés sur la fiche' if fr else 'Documented places on record',19,650,'ink','middle')
    b+=text(213,621,'Création · conservation' if fr else 'Creation · holding place',18,500,'ink','middle')
    b+=text(213,644,'Déplacements attestés' if fr else 'Attested movements',17,500,'muted','middle')
    b+=text(538,459,'À REVOIR' if fr else 'REVIEW',17,700,'ink','middle')
    b+=icon(522,482,'warn','gold')
    b+=text(538,546,'Mise à part' if fr else 'Quarantine',22,650,'ink','middle')
    b+=text(538,573,'Notices à corriger' if fr else 'Records to correct',18,500,'muted','middle')
    b+=text(538,609,'Non publiées' if fr else 'Not published',19,650,'ink','middle')
    desc='Les notices publiques sont transformées avec XSLT au format LIDO, contrôlées puis publiées dans l’atlas si elles sont qualifiées. Les notices problématiques restent à part. La provenance relie les lieux documentés, sans inventer des coordonnées.' if fr else 'Public records are transformed into LIDO using XSLT, checked and shown in the atlas when accepted. Problem records remain separate. Provenance connects documented places without inventing coordinates.'
    save('ppr-culture',L,title,desc,b,700)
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
    b+=path('M590 474 H632 V254 H595',True)
    b+=f'<g transform="translate(650 367) rotate(-90)">'+text(0,0,'Approfondir' if fr else 'Revisit',16,600,'jade','middle')+'</g>'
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
    assert r['input_rows']==r['accepted_rows']+r['held_rows'] and r['accepted_rows']==r['created']+1
    assert r['after_import']==r['after_replay']==r['accepted_rows']
    b=titlebar(title,sub)
    b+=rect(135,104,410,70,'white')+text(340,133,f"{r['input_rows']} "+('lignes XML fictives' if fr else 'synthetic XML rows'),24,700,'ink','middle')
    b+=text(340,157,'Contrôle avant import' if fr else 'Pre-import checks',17,500,'muted','middle')
    b+=path('M340 174 V198 H218 V233',True)+path('M340 198 H539 V233',True)
    # Only the left branch continues into the actual Odoo test.
    b+=group(24,240,390,367,'pale','jade')+group(435,240,221,367,'amber','gold')
    b+=text(219,274,f"{r['accepted_rows']} "+('lignes importables' if fr else 'importable rows'),24,700,'jade','middle')
    b+=text(545,273,f"{r['held_rows']} "+('lignes à revoir' if fr else 'rows for review'),21,700,'ink','middle')
    b+=text(545,303,'Écartées du CSV' if fr else 'Excluded from CSV',18,500,'muted','middle')
    b+=line(219,286,219,315,True)
    b+=rect(42,321,354,174,'white','jade')+text(219,350,'1. Import Odoo' if fr else '1. Odoo import',23,700,'ink','middle')
    b+=line(58,362,380,362,color='border')
    old=e['before'].replace('.',',')+' €' if fr else '€'+e['before']
    new=e['after'].replace('.',',')+' €' if fr else '€'+e['after']
    b+=text(58,385,'1 tarif mis à jour' if fr else '1 price updated',19,650)
    b+=text(58,414,old,23,600)+line(155,407,209,407,True)+text(225,414,new,23,700,'jade')
    b+=text(58,437,e['reference']+' · '+('même identifiant' if fr else 'same record ID'),16,500,'muted')
    b+=line(58,450,380,450,color='border')
    b+=text(58,477,f"{r['created']} "+('nouveaux tarifs' if fr else 'new price records'),22,650,'jade')
    b+=line(219,495,219,522,True)
    b+=rect(42,528,354,62,'white','jade')+text(219,553,'2. Rejeu du même CSV' if fr else '2. Replay the same CSV',20,700,'ink','middle')
    b+=text(219,577,f"{r['after_replay']} "+('tarifs • 0 doublon' if fr else 'prices • 0 duplicates'),19,650,'jade','middle')
    b+=icon(529,359,'warn','gold')
    b+=text(545,416,'Rapport d’écarts' if fr else 'Exception report',19,650,'ink','middle')
    b+=text(545,443,'À corriger' if fr else 'Review needed',18,500,'muted','middle')
    b+=line(459,469,632,469,color='gold')
    b+=text(545,499,'Aucune ligne' if fr else '0 imported',23,700,'ink','middle')
    b+=text(545,526,'importée dans Odoo' if fr else 'into Odoo',18,500,'muted','middle')
    b+=text(32,639,'Données fictives · aucune écriture en production' if fr else 'Synthetic data · no production writes',17,550,'muted')
    b+=text(32,663,'Synthèse du rapport de test, pas une capture.' if fr else 'Summary of the test report, not a screenshot.',17,450,'muted')
    desc=f"{r['input_rows']} lignes fictives : {r['accepted_rows']} acceptées, {r['held_rows']} écartées. Un tarif est mis à jour avec le même identifiant et quatre sont créés. Le rejeu ne crée aucun doublon." if fr else f"{r['input_rows']} synthetic rows: {r['accepted_rows']} accepted, {r['held_rows']} held. One price is updated with the same record ID and four are created. Replay creates no duplicates."
    save('odoo-result',L,title,desc,b,685)

def invoice_components(L):
    fr=L=='fr'; title='Deux composants, deux usages' if fr else 'Two components, two purposes'
    b=titlebar(title,'E-facturation • périmètres distincts' if fr else 'E-invoicing • separate scopes')
    b+=rect(40,105,600,70,'white')+text(340,134,'Factur-X PDF · UBL · CII',25,700,'ink','middle')+text(340,158,'Fichier de facture' if fr else 'Invoice file',18,500,'muted','middle')
    b+=path('M340 175 V201 H177 V236',True)+path('M340 201 H503 V236',True)
    b+=group(28,243,302,300,'pale','jade')+group(350,243,302,300,'white','gold')
    b+=text(179,271,'LECTEUR PUBLIC' if fr else 'PUBLIC READER',17,700,'jade','middle')
    b+=text(501,271,'MOTEUR LOCAL' if fr else 'LOCAL ENGINE',17,700,'ink','middle')
    b+=rect(45,291,268,62,'white')+text(179,318,'Navigateur / JS' if fr else 'Browser / JS',22,650,'ink','middle')+text(179,341,'Lecture des champs' if fr else 'Read invoice fields',17,500,'muted','middle')
    b+=rect(367,291,268,62,'white')+text(501,318,'Python / CLI',22,650,'ink','middle')+text(501,341,'Contrôles techniques' if fr else 'Technical checks',17,500,'muted','middle')
    b+=line(179,353,179,388,True)+line(501,353,501,388,True)
    b+=rect(45,395,268,70,'white')+text(179,424,'Facture lisible' if fr else 'Readable invoice',22,650,'ink','middle')+text(179,449,'Sans envoi serveur' if fr else 'No server upload',18,500,'muted','middle')
    b+=rect(367,395,268,70,'white')+text(501,424,'Rapport de contrôle' if fr else 'Validation report',21,650,'ink','middle')+text(501,449,'JSON ou texte' if fr else 'JSON or text',18,500,'muted','middle')
    b+=text(179,510,'En ligne' if fr else 'Published',21,700,'jade','middle')+text(501,510,'Non publié' if fr else 'Not published',21,700,'ink','middle')
    b+=text(340,579,'Le lecteur n’appelle pas le moteur Python.' if fr else 'The reader does not call the Python engine.',18,600,'muted','middle')
    save('invoice-components',L,title,'Lecteur web et moteur local indépendants ; le premier ne réalise pas les contrôles du second.' if fr else 'Independent web reader and local engine; the former does not run the latter’s checks.',b,607)

def culture_infra(L):
    fr=L=='fr'; title='PPR-Culture : architecture' if fr else 'PPR-Culture: architecture'
    b=titlebar(title,'Déploiement et échanges de données' if fr else 'Deployment and data exchange')
    b+=group(32,105,616,182,'white','border')+text(52,134,'1. LIVRAISON DU CODE' if fr else '1. CODE DELIVERY',19,700,'muted')
    b+=box(55,149,570,70,'GitHub','Code · PR · contrôles CI' if fr else 'Code · PRs · CI checks','code')
    b+=text(355,257,'Fusion dans main' if fr else 'Merge into main',18,600,'muted')+text(355,279,'Déploiement' if fr else 'Deployment',16,450,'muted')
    b+=group(32,309,616,317,'pale','jade')+text(52,339,'2. APPLICATION EN LIGNE' if fr else '2. LIVE APPLICATION',18,700,'jade')
    b+=line(340,219,340,349,True,True)
    b+=box(55,356,570,76,'Vercel / Next.js','Site et logique applicative' if fr else 'Website and application logic','browser')
    # Show separate user and database relations with no misleading sequential data path.
    b+=path('M190 479 V439',True)+text(202,457,'HTTPS',17,600,'muted')
    b+=path('M490 432 V472',True)+text(502,457,'API',17,600,'muted')
    b+=rect(55,479,270,95,'white')+icon(174,489,'browser')+text(190,548,'Visiteur' if fr else 'Visitor',22,650,'ink','middle')
    b+=rect(355,479,270,95,'white')+icon(474,489,'data')+text(490,548,'Supabase / PostgreSQL',20,650,'ink','middle')
    b+=text(490,569,'Territoires et ressources' if fr else 'Territories and resources',16,500,'muted','middle')
    save('culture-infra',L,title,'Le code est livré via GitHub vers Vercel. Le site et les données Supabase sont reliés à l’application; le visiteur accède au site.' if fr else 'Code is delivered through GitHub to Vercel. The app connects to Supabase data; the visitor accesses the website.',b,650)

def quickdata_infra(L):
    fr=L=='fr'; title='QuickData : laboratoire AWS' if fr else 'QuickData: AWS training lab'
    b=titlebar(title,'Infrastructure et observabilité' if fr else 'Infrastructure and observability')
    b+=box(62,104,556,70,'Terraform + Ansible','Provisionnement et configuration' if fr else 'Provisioning and configuration','code')
    b+=line(340,174,340,219,True,True)+text(352,202,'Prépare' if fr else 'Prepares',17,500,'muted')
    b+=group(30,226,620,358,'pale','jade')+text(50,254,'ENVIRONNEMENT AWS' if fr else 'AWS ENVIRONMENT',18,700,'jade')
    b+=box(50,270,580,65,'Traefik','Routage des requêtes' if fr else 'Request routing','browser')
    b+=group(50,365,580,108,'white','border')+text(613,388,'DOCKER SWARM',16,650,'muted','end')
    b+=path('M340 335 V350 H180 V394',True)
    b+=rect(65,400,230,54)+text(180,433,'NocoDB',23,650,'ink','middle')+line(295,427,370,427,True)+rect(376,400,238,54)+text(495,433,'PostgreSQL',23,650,'ink','middle')
    b+=line(495,454,495,507,True)+text(505,495,'Sauvegarde' if fr else 'Backup',16,500,'muted')
    b+=rect(376,514,238,52,'white')+text(495,547,'S3',23,650,'ink','middle')
    b+=rect(50,514,294,52,'white')+text(197,538,'Prometheus / Grafana',19,650,'ink','middle')+text(197,557,'Supervision du lab' if fr else 'Lab monitoring',15,500,'muted','middle')
    b+=text(340,614,'Laboratoire de formation · pas un site client' if fr else 'Training lab · not a customer deployment',18,500,'muted','middle')
    save('quickdata-infra',L,title,'Terraform et Ansible préparent la configuration AWS; Traefik, NocoDB et PostgreSQL; sauvegardes S3 et observabilité.' if fr else 'Terraform and Ansible prepare AWS; Traefik, NocoDB and PostgreSQL; S3 backups and monitoring.',b,637)

def apporgappr_flow(L):
    fr=L=='fr'; title='AppOrgappr : organiser les fichiers' if fr else 'AppOrgappr: organise files'
    b=titlebar(title,'Règles et protections' if fr else 'Rules and safeguards')
    b+=box(80,107,520,70,'Dossiers et fichiers' if fr else 'Folders and files','Sélection et règles configurables' if fr else 'Selection and configurable rules','file')
    b+=line(340,177,340,213,True)
    b+=box(80,220,520,70,'Règles de traitement' if fr else 'Processing rules','Protections contre les erreurs' if fr else 'Overwrite and deletion safeguards','check','pale')
    b+=path('M340 290 V314 H195 V351',True)+path('M340 314 H503 V351',True)
    b+=group(27,358,336,163,'pale','jade')+group(385,358,268,163,'white','border')
    b+=text(195,387,'ACTIONS LOCALES' if fr else 'LOCAL ACTIONS',18,700,'jade','middle')
    b+=text(195,427,'Tri · déplacement' if fr else 'Sort · move',23,650,'ink','middle')+text(195,465,'Archivage · suppression' if fr else 'Archive · delete',20,550,'ink','middle')
    b+=text(519,387,'OPTION' if fr else 'OPTIONAL',18,700,'muted','middle')
    b+=icon(503,401,'file')+text(519,462,'FTP / SFTP',23,650,'ink','middle')
    b+=text(340,559,'Application desktop · opérations paramétrables' if fr else 'Desktop application · configurable actions',17,500,'muted','middle')
    save('apporgappr-flow',L,title,'Les règles et protections s’appliquent aux opérations locales et aux transferts optionnels.' if fr else 'Rules and safeguards apply to local actions and optional transfers.',b,584)

def s1000d_flow(L):
    fr=L=='fr'; title='Du XML à la documentation' if fr else 'From XML to documentation'
    b=titlebar(title,'Prototype S1000D' if fr else 'S1000D prototype')
    b+=box(80,106,520,70,'Modules XML S1000D','Documents structurés' if fr else 'Structured documents','file')
    b+=line(340,176,340,217,True)
    b+=group(60,224,560,148,'pale','jade')+text(340,251,'CONTRÔLES' if fr else 'CHECKS',18,700,'jade','middle')
    b+=rect(78,267,245,80,'white')+text(200,299,'XSD',23,650,'ink','middle')+text(200,325,'Structure' if fr else 'Structure',18,500,'muted','middle')
    b+=rect(357,267,245,80,'white')+text(479,299,'BREX / Schematron',21,650,'ink','middle')+text(479,325,'Règles documentaires' if fr else 'Document rules',17,500,'muted','middle')
    b+=path('M340 372 V397 H179 V431',True)+path('M340 397 H501 V431',True)
    b+=rect(35,438,288,94,'white')+text(179,474,'HTML / PDF',25,700,'ink','middle')+text(179,504,'Generation' if not fr else 'Génération',19,500,'muted','middle')
    b+=rect(357,438,288,94,'white')+text(501,474,'API FastAPI',25,700,'ink','middle')+text(501,504,'Consultation / statuts' if fr else 'Access / status',18,500,'muted','middle')
    b+=text(340,565,'Prototype fonctionnel · schéma simplifié' if fr else 'Working prototype · simplified workflow',18,500,'muted','middle')
    save('s1000d-flow',L,title,'Modules XML, contrôles XSD et BREX/Schematron, génération et consultation.' if fr else 'XML modules, XSD and BREX/Schematron checks, generation and access.',b,591)

def devlauncher_flow(L):
    fr=L=='fr'; title='Devlauncher : piloter en local' if fr else 'Devlauncher: local control'
    b=titlebar(title,'Prototype d’orchestration' if fr else 'Orchestration prototype')
    b+=box(80,106,520,76,'Panneau de pilotage' if fr else 'Dashboard','Projets et commandes' if fr else 'Projects and commands','browser')
    b+=line(340,182,340,227,True)+text(354,209,'Lancement' if fr else 'Start',18,500,'muted')
    b+=group(40,234,600,258,'pale','jade')+text(60,262,'ENVIRONNEMENT LOCAL' if fr else 'LOCAL ENVIRONMENT',18,700,'jade')
    b+=box(70,278,500,70,'Agent local' if fr else 'Local agent','Exécution et supervision' if fr else 'Execution and monitoring','code')
    b+=line(340,348,340,389,True)
    b+=box(70,396,500,70,'Docker / Compose','Services et commandes' if fr else 'Services and commands','layers')
    b+=path('M570 313 H615 V144 H605',True)
    b+=text(600,228,'État' if fr else 'Status',16,600,'jade','end')
    b+=text(340,526,'Schéma fonctionnel · prototype local' if fr else 'Functional diagram · local prototype',18,500,'muted','middle')
    save('devlauncher-flow',L,title,'Le panneau lance des commandes via un agent local dans un environnement Docker et suit leur état.' if fr else 'The dashboard starts commands through a local agent in a Docker environment and monitors their status.',b,552)

def mpa2s_infra(L):
    fr=L=='fr'; title='MPA2S : site et messagerie' if fr else 'MPA2S: website and email'
    b=titlebar(title,'Hébergement statique et formulaire de contact' if fr else 'Static hosting and contact form')
    b+=rect(40,105,600,70,'white')+text(340,132,'Domaine client / DNS' if fr else 'Client domain / DNS',24,650,'ink','middle')+text(340,157,'Squarespace • enregistrements DNS' if fr else 'Squarespace • DNS records',18,500,'muted','middle')
    b+=path('M340 175 V195 H190 V243',True)+text(200,218,'Site web' if fr else 'Website',17,600,'muted')
    b+=path('M340 195 H508 V243',True)+text(518,218,'MX',17,600,'muted')
    b+=group(28,250,324,335,'pale','jade')+group(376,250,276,335,'white','border')
    b+=text(190,278,'SITE & FORMULAIRE' if fr else 'SITE & FORM',18,700,'jade','middle')
    b+=text(514,278,'MESSAGERIE' if fr else 'EMAIL',18,700,'ink','middle')
    b+=rect(45,294,290,80,'white')+text(190,324,'GitHub Pages',24,650,'ink','middle')+text(190,351,'Site vitrine statique' if fr else 'Static brochure website',17,500,'muted','middle')
    b+=line(190,374,190,430,True)+text(203,405,'Formulaire' if fr else 'Form submission',17,600,'muted')
    b+=rect(45,437,290,88,'white')+text(190,470,'Google Apps Script',22,650,'ink','middle')+text(190,498,'Traite la demande' if fr else 'Processes submission',17,500,'muted','middle')
    b+=rect(393,294,242,80,'white')+text(514,324,'Google Workspace',20,650,'ink','middle')+text(514,351,'Messagerie du domaine' if fr else 'Domain email service',17,500,'muted','middle')
    b+=line(514,374,514,430,True)+text(527,405,'Alias',17,600,'muted')
    b+=rect(393,437,242,88,'white')+text(514,470,'Gmail',24,650,'ink','middle')+text(514,498,'Boîte de contact' if fr else 'Contact mailbox',17,500,'muted','middle')
    # Separate form submission from DNS and mail routing. Only Apps Script sends the form message.
    b+=path('M190 525 V563 H514 V531',True)
    b+=rect(237,541,230,32,'white','border',7)+text(352,563,'Message du formulaire' if fr else 'Message from form',16,600,'jade','middle')
    b+=text(340,616,'Schéma d’architecture · pas une preuve d’envoi' if fr else 'Architecture diagram · not proof of delivery',17,500,'muted','middle')
    save('mpa2s-infra',L,title,'Le DNS du domaine relie le site GitHub Pages et la messagerie Google Workspace. Le formulaire transmet les données à Apps Script qui envoie le message à la boîte Gmail.' if fr else 'Domain DNS connects GitHub Pages and Google Workspace mail. The contact form submits data to Apps Script, which emails the Gmail mailbox.',b,641)

for L in ('fr','en'):
    for maker in (reader,xml,culture,solution,coursite,odoo_result,invoice_components,culture_infra,quickdata_infra,apporgappr_flow,s1000d_flow,devlauncher_flow,mpa2s_infra):
        maker(L)
print('Generated',len(list(OUT.glob('*.svg'))),'SVG files')
