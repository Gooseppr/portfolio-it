/** Build the English static page from the French template + translated data.
 * Run from anywhere: node scripts/build-en.cjs
 */
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname, '..');
let h = fs.readFileSync(path.join(root,'index.html'),'utf8');
const en=JSON.parse(fs.readFileSync(path.join(root,'content/en.json'),'utf8'));
const start=h.indexOf('const XP = [');
const end=h.indexOf('const LEVEL_COLORS=',start);
if(start<0||end<0)throw Error('Missing data boundaries');
const scope=vm.createContext({});
const keys=['XP','FORMATIONS','PROJETS_FREELANCE','PROJETS_PERSO','SKILL_DATA','FAMILIES'];
vm.runInContext(h.slice(start,end)+'\nthis.data={'+keys.join(',')+'}',scope);
const fr=scope.data;
for(const key of keys){
  if(!Array.isArray(en[key]) || fr[key].length!==en[key].length)throw Error('Untranslated/mismatched data: '+key);
}
const alt={
  invoice:'Factur-X, UBL or CII files are read in the browser, then displayed in an understandable format. No server upload.',
  xml:'An XML catalogue is checked and transformed. Accepted data is sent to a test Odoo import; anomalies are reported separately.',
  culture:'Public cultural records are transformed into LIDO, checked and displayed in an atlas with documented locations.',
  solution:'A static website form sends a contact request to Google Apps Script, which forwards it to the contact mailbox.',
  coursite:'A learning goal is broken into modules, examples, exercises and revision materials.'
};
for(let i=0;i<fr.PROJETS_PERSO.length;i++){
  const p=fr.PROJETS_PERSO[i],v=en.PROJETS_PERSO[i];
  if(p.url!==v.url)throw Error('Translated project link differs: '+p.name);
  if(p.galleryId)v.galleryId=p.galleryId;
  if(p.diagramId){v.diagramId=p.diagramId;v.diagramAlt=alt[p.diagramId];if(!v.diagramAlt)throw Error('No alt text for '+p.diagramId);}
}
const dataSource=keys.map(k=>'const '+k+' = '+JSON.stringify(en[k],null,2)+';').join('\n\n')+'\n\n';
h=h.slice(0,start)+dataSource+h.slice(end);

function rep(a,b){
  if(!h.includes(a))throw Error('Template text changed: '+a.slice(0,100));
  h=h.replaceAll(a,b);
}
const labels=[
['<html lang="fr">','<html lang="en">'],
['Grégoire Elmacin — Support Cloud, ERP & intégration XML','Grégoire Elmacin — Cloud Support, ERP & XML Integration'],
['Support cloud et applicatif, ERP, intégration XML, diagnostic, formation technique et projets documentés.','Cloud and application support, ERP, XML integration, troubleshooting, technical training and documented projects.'],
['<link rel="canonical" href="https://gooseppr.github.io/portfolio-it/"/>','<link rel="canonical" href="https://gooseppr.github.io/portfolio-it/index.en.html"/>'],
['content="fr_FR"','content="en_GB"'],
['href="index.en.html" lang="en" hreflang="en" aria-label="View this portfolio in English">EN','href="index.html" lang="fr" hreflang="fr" aria-label="Voir ce portfolio en français">FR'],
['>Parcours</a>','>Experience</a>'],
['>Réalisations</a>','>Projects</a>'],
['>Compétences</a>','>Skills</a>'],
['// Support cloud · Applications métier · XML','// Cloud support · Business applications · XML'],
['Actuellement : support cloud chez Scaleway','Currently: cloud support at Scaleway'],
['Je m’intéresse au fonctionnement des systèmes autant qu’à leurs usages. Mon expérience en support cloud et applicatif, ERP, flux de données et documentation technique me permet de diagnostiquer des problèmes, d’intégrer des solutions et de transmettre des connaissances. J’utilise le code et l’automatisation comme des outils au service de ces objectifs.','I care about how systems work and how people use them. My background in cloud and application support, ERP, data flows and technical documentation helps me diagnose problems, integrate solutions and share knowledge. I use code and automation as practical tools to achieve these goals.'],
['>Support cloud</span>','>Cloud support</span>'],
['>ERP · Applications métier</span>','>ERP · Business applications</span>'],
['>XML · EDI</span>','>XML · EDI</span>'],
['>Formation technique</span>','>Technical training</span>'],
['>Diagnostic & QA</span>','>Troubleshooting & QA</span>'],
['>SVG & visualisation</span>','>SVG & visualisation</span>'],
['🇫🇷 Français natif','🇫🇷 Native French'],
['🇬🇧 Anglais B2','🇬🇧 English (B2)'],
['Voir mon parcours','View my experience'],
['Mes réalisations','My projects'],
['Mon approche professionnelle','My professional approach'],
['// Ce qui relie mes expériences','// What connects my experience'],
['Comprendre.<br/>Diagnostiquer.<br/>Intégrer. <em>Transmettre.</em>','Understand.<br/>Troubleshoot.<br/>Integrate. <em>Teach.</em>'],
['Infrastructures & applications','Infrastructure & applications'],
['Support cloud, réseau, stockage, ERP et résolution d’incidents.','Cloud support, networking, storage, ERP and incident resolution.'],
['Données & interopérabilité','Data & interoperability'],
['XML, SQL, EDI, transformations, contrôle et traçabilité.','XML, SQL, EDI, transformation, validation and traceability.'],
['Pédagogie & visualisation','Teaching & visualisation'],
['Formation technique, documentation, schémas SVG et exploration de l’animation.','Technical training, documentation, SVG diagrams and exploring animation.'],
['Je privilégie la compréhension, la validation et la preuve d’usage.','I value understanding, testing and evidence that things work.'],
['// 01 — Mon parcours','// 01 — My background'],
['Expé<em>rience</em> & formations','Expe<em>rience</em> & education'],
['>Expériences</button>','>Experience</button>'],
['>Formations</button>','>Education</button>'],
['Cliquer sur un poste pour voir le détail','Select a role to see details'],
['··· Voir tout le parcours','··· Show full experience'],
['Cliquer sur une formation pour voir le détail','Select a qualification to see details'],
['// 02 — Ce que je construis','// 02 — What I build'],
['Pro<em>jets</em> & réalisations','Pro<em>jects</em> & work'],
['Des outils et démonstrations pour résoudre des problèmes concrets. Je distingue les missions professionnelles des projets personnels, des prototypes et des sujets que j’approfondis.','Tools and demonstrations that address practical problems. I distinguish professional work from personal projects, prototypes and subjects I am still exploring.'],
['Cliquer sur un projet pour voir le détail','Select a project to see details'],
['// Projets phares · preuves de savoir-faire','// Featured projects · evidence of skills'],
['// Missions freelance','// Freelance engagements'],
['// Autres projets et expérimentations','// Other projects and experiments'],
['// 03 — Cartographie','// 03 — Skills map'],
['Compé<em>tences</em>','Ski<em>lls</em>'],
['// 04 — Me contacter','// 04 — Get in touch'],
['Travaillons <em>ensemble</em>','Let’s work <em>together</em>'],
['Échanger autour du support cloud, de l’intégration des applications métier, de la documentation XML ou de la formation technique.','Let’s talk about cloud support, business application integration, XML documentation or technical training.'],
['Fermer le détail','Close details'],['✕ fermer','✕ close'],['← Prec','← Previous'],['Suiv →','Next →'],
['Ouvrir le menu','Open menu'],['Fermer le menu','Close menu'],
[' compétence${visible.length>1?\'s\':\'\'} affichée${visible.length>1?\'s\':\'\'}',' skill${visible.length>1?\'s\':\'\'} shown'],
['✕ Tout afficher','✕ Show all'],['Cliquer sur une famille pour filtrer','Select a category to filter'],
['title="${tag}"','title="${displayLevel(tag)}"'],['<span>${l}</span>','<span>${displayLevel(l)}</span>'],
["? 'Entreprise'","? 'Professional'"],["? 'Formation'","? 'Training'"],["? 'Projets'","? 'Projects'"],[": 'Apprentissage';",": 'Learning';"],
['voir le détail','view details'],['Salarié','Employee'],['↑ Réduire','↑ Show less'],['↗ cliquer pour le détail','↗ view details'],
['>Schéma de fonctionnement</figcaption>','>How it works</figcaption>'],
['>Missions</p>','>Responsibilities</p>'],
['>Technologies</p>','>Technologies</p>'],
['>Formation</span>','>Education</span>'],
['>Ce qui a été appris</p>','>What I learned</p>'],
['>Compétences acquises</p>','>Skills developed</p>'],
["data.category==='Projet de formation'","data.category==='Training project'"],
["? 'Mission freelance' : (data.category||'Projet perso')","? 'Freelance engagement' : (data.category||'Personal project')"],
['Statut :','Status:'],
["?'Ce qui a été livré':'Ce que ça fait'","?'What I delivered':'What it does'"],
['>Schéma explicatif</p>','>Explanatory diagram</p>'],
['Illustration du fonctionnement, pas une capture d’écran.','Illustration of the workflow, not a screenshot.'],
['Agrandir le schéma ↗','Open full-size diagram ↗'],
['>Captures</p>','>Screenshots</p>'],
['Agrandir la capture','Open screenshot'],
['Aperçu de capture','Screenshot preview'],
['Fermer la capture','Close screenshot'],
[', capture ${i+1}',', screenshot ${i+1}'],
['>Résultat de démonstration vérifié</p>','>Verified demonstration result</p>'],
['Dix lignes fictives : cinq importables, cinq écartées. Un tarif est mis à jour avec le même identifiant, quatre sont créés et aucun doublon au rejeu.','Ten synthetic rows: five importable, five held. One price is updated with the same record ID, four are created and no duplicates appear on replay.'],
['Synthèse du test du 9 décembre 2026, sur une base Odoo locale et des données fictives.','Summary of the 9 December 2026 test, using a local Odoo database and synthetic data.'],
['Lire les résultats de la recette (JSON) ↗','Read the test results (JSON) ↗'],
['>Réalisation</p>','>Evidence and outcomes</p>'],
['||"Voir le projet"','||"View the project"']
];
for(const [a,b] of labels){if(a!==b)rep(a,b)}
const legend = { 'Utilisé en entreprise':'Professional experience','Utilisé en formation':'Training','Utilisé dans mes projets':'Personal projects','En apprentissage':'Currently learning','Missions freelance':'Freelance engagements' };
rep('let activeFilters = new Set();','const LEVEL_LABELS_EN='+JSON.stringify(legend)+';\nfunction displayLevel(level){return LEVEL_LABELS_EN[level]||level;}\nlet activeFilters = new Set();');
for(const key of ['priorityNames','featuredNames']){
  const re=new RegExp('const '+key+' = (\\[[^\\n]+\\]);');
  const match=h.match(re);if(!match)throw Error('Missing '+key);
  const originals=vm.runInNewContext(match[1]);
  const translated=originals.map(name=>{
    const i=fr.SKILL_DATA.findIndex(s=>s.name===name);
    return i<0?name:en.SKILL_DATA[i].name;
  });
  h=h.replace(match[0],'const '+key+' = '+JSON.stringify(translated)+';');
}
const out=path.join(root,'index.en.html');
if(process.argv.includes('--check')){
  if(!fs.existsSync(out)||fs.readFileSync(out,'utf8')!==h)throw Error('English page needs rebuilding.');
  console.log('English page is up to date.');
}else{
  fs.writeFileSync(out,h);
  console.log('Generated index.en.html');
}
