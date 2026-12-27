const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const script = source.match(/<script>([\s\S]*?)<\/script>/)[1];
const ids = [...source.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
const nodes = new Map();
const get = id => {
  if (!nodes.has(id)) nodes.set(id, {
    innerHTML: '', textContent: '', style: {}, children: [],
    querySelectorAll: () => [], setAttribute: () => {},
    appendChild(el) { this.children.push(el); }
  });
  return nodes.get(id);
};
const scope = vm.createContext({
  document: {documentElement:{lang:"fr"},
    getElementById: get, addEventListener() {}, querySelectorAll: ()=>[],
    createElement: ()=>({ innerHTML:'', setAttribute(){} })
  },
  window: {innerWidth: 1440, addEventListener(){}},
  IntersectionObserver: class {observe(){} unobserve(){}},
  setTimeout, clearTimeout
});
vm.runInContext(script, scope);
const evaluate = code => vm.runInContext(code, scope);

test('structure, metadata and navigation anchors', () => {
  assert.equal(new Set(ids).size, ids.length);
  for (const id of ['hero','parcours','projets','competences','contact']) {
    assert.ok(ids.includes(id));
  }
  assert.ok(source.includes('Support Cloud, ERP & intégration XML'));
  assert.ok(source.includes('Pédagogie & visualisation'));
  assert.ok(source.indexOf('<section id="parcours">') < source.indexOf('<section id="projets">'));
});

test('experience timeline shows the current role and keeps earlier experience', () => {
  assert.equal(evaluate('XP.length'), 10);
  assert.equal(evaluate('XP[0].company'), 'Scaleway');
  assert.match(get('tl-xp').children[0].innerHTML, /Scaleway/);
  assert.match(get('tl-xp').children[1].innerHTML, /Delsey/);
  assert.equal(evaluate('FORMATIONS.length'), 5);
});

test('projects render in the intended independent groups', () => {
  const featured = get('proj-featured-grid').innerHTML;
  const freelance = get('proj-freelance-grid').innerHTML;
  const other = get('proj-perso-grid').innerHTML;
  assert.equal((featured.match(/class="proj-card/g)||[]).length,5);
  assert.equal((freelance.match(/class="proj-card/g)||[]).length,4);
  assert.equal((other.match(/class="proj-card/g)||[]).length,5);
  for (const title of ['Lecteur de factures électroniques','PPR-XML','PPR-Culture','PPR-Solution','Coursite']) {
    assert.ok(featured.includes(title),title);
  }
  assert.match(featured,/sans validation réglementaire/);
  assert.match(featured,/Atelier local/);
  for(const markup of [featured,freelance,other]) assert.doesNotMatch(markup,/<img|<figure|assets\/diagrams|assets\/projects/);
  assert.ok(evaluate('PROJETS_PERSO.some(p=>p.stack.length>5)'));
  assert.match(other,/\+4/);
  const links=evaluate('PROJETS_PERSO.filter(p=>p.url).map(p=>p.url)');
  assert.equal(links.length,4);
  assert.ok(links.every(link=>link.startsWith('https://')));
  assert.ok(!links.some(link=>/github.com\/Gooseppr\/(ppr-xml|e-facturation$|ppr-culture)/i.test(link)));
});

test('six compact practice areas, with real experience distinct from learning', () => {
  assert.equal(evaluate('SKILL_DATA.length'),6);
  assert.equal(evaluate('new Set(SKILL_DATA.map(s=>s.id)).size'),6);
  assert.equal(evaluate('SKILL_DATA.filter(s=>s.kind==="learning").length'),1);
  assert.ok(evaluate('SKILL_DATA.every(s=>s.context && s.description && s.evidence)'));
  const markup=get('skill-grid').innerHTML;
  assert.equal((markup.match(/class="skill-card/g)||[]).length,6);
  assert.match(markup,/Scaleway/);
  assert.match(markup,/Business Central/);
  assert.match(markup,/MPA2S/);
  assert.match(markup,/FrameMaker/);
  assert.match(markup,/skill-card learning/);
  assert.match(markup,/Formation \+ pratique personnelle/);
  assert.doesNotMatch(source,/skill-families|skill-stats|skill-legend|activeFilters/);
  assert.match(source,/Autodidacte/);
});

test('current Scaleway role and Orosound freelance information are up to date', () => {
  assert.equal(evaluate('XP[0].role'),'Technicien support cloud');
  assert.match(get('tl-xp').children[0].innerHTML,/Scaleway/);
  assert.match(evaluate('XP[0].missions.join(" ")'),/DNS/);
  assert.match(evaluate('XP[0].missions.join(" ")'),/stockage bloc et objet S3/);
  assert.match(evaluate('XP[0].missions.join(" ")'),/cPanel.*FTP/);
  assert.match(evaluate('SKILL_DATA.find(s=>s.id==="web").evidence'),/Scaleway/);
  assert.match(evaluate('SKILL_DATA.find(s=>s.id==="web").description'),/cPanel, FTP, domaines\/DNS/);
  assert.match(get('proj-freelance-grid').innerHTML,/Orosound/);
  assert.match(evaluate('PROJETS_FREELANCE[1].desc'),/assistance IA/i);
  assert.doesNotMatch(source,/n8n/i);
});

test('language switch, complete English view and corresponding SVG assets', () => {
  const enSource=fs.readFileSync(path.join(__dirname,'..','index.en.html'),'utf8');
  assert.match(source,/<html lang="fr">/);
  assert.match(enSource,/<html lang="en">/);
  assert.match(source,/class="lang-option active" lang="fr" aria-current="page"/);
  assert.match(source,/class="lang-option lang-switch" href="index.en.html"/);
  assert.match(enSource,/class="lang-option active" lang="en" aria-current="page"/);
  assert.match(enSource,/class="lang-option lang-switch" href="index.html"/);
  assert.equal((source.match(/aria-current="page"/g)||[]).length,1);
  assert.equal((enSource.match(/aria-current="page"/g)||[]).length,1);
  assert.match(enSource,/rel="canonical" href="https:\/\/gooseppr.github.io\/portfolio-it\/index.en.html"/);
  const local=new Map();
  const g=id=>{
    if(!local.has(id))local.set(id,{innerHTML:'',textContent:'',style:{},children:[],
      classList:{add(){},remove(){},contains(){return true}},
      querySelectorAll:()=>[], setAttribute(){}, focus(){}, appendChild(e){this.children.push(e)}});
    return local.get(id);
  };
  const doc={
    documentElement:{lang:'en'},body:{style:{}},getElementById:g,
    querySelector:()=>g('focus-target'),querySelectorAll:()=>[],
    addEventListener(){},createElement:()=>({innerHTML:'',setAttribute(){}})
  };
  const ctx=vm.createContext({document:doc,window:{innerWidth:390,addEventListener(){}},
    IntersectionObserver:class{observe(){} unobserve(){}},setTimeout,clearTimeout});
  vm.runInContext(enSource.match(/<script>([\s\S]*?)<\/script>/)[1],ctx);
  assert.equal(vm.runInContext('XP.length',ctx),evaluate('XP.length'));
  assert.equal(vm.runInContext('SKILL_DATA.length',ctx),evaluate('SKILL_DATA.length'));
  assert.match(g('tl-xp').children[0].innerHTML,/Cloud Support Specialist/);
  assert.match(g('proj-featured-grid').innerHTML,/Electronic invoice reader/);
  for(const id of ['proj-featured-grid','proj-freelance-grid','proj-perso-grid']) assert.doesNotMatch(g(id).innerHTML,/<img|<figure|assets\/diagrams|assets\/projects/);
  assert.match(g('skill-grid').innerHTML,/Professional experience/);
  assert.match(g('skill-grid').innerHTML,/Training \+ personal practice/);
  assert.equal((g('skill-grid').innerHTML.match(/class="skill-card/g)||[]).length,6);
  assert.doesNotMatch(enSource,/n8n/i);
  assert.match(g('proj-freelance-grid').innerHTML,/After-sales support & AI assistance/);
  vm.runInContext("openModal('projet',PROJETS_PERSO[1])",ctx);
  assert.match(g('modal-body').innerHTML,/Verified demonstration result/);
  assert.match(g('modal-body').innerHTML,/odoo-result\.en\.svg/);
  assert.match(g('modal-body').innerHTML,/assets\/evidence\/odoo-demo\.json/);
  assert.match(g('modal-body').innerHTML,/Illustration of the workflow, not a screenshot/);
  vm.runInContext("openModal('projet',PROJETS_PERSO.find(p=>p.galleryId==='quickdata'))",ctx);
  assert.match(g('modal-body').innerHTML,/<button type="button" class="modal-gallery-item"/);
  assert.match(g('modal-body').innerHTML,/assets\/projects\/quickdata\/quickdata-grafana.png/);
  assert.match(g('modal-body').innerHTML,/Open screenshot 1/);
  assert.match(g('modal-body').innerHTML,/quickdata-infra\.en\.svg/);
  const projects=[['PROJETS_FREELANCE[0]','mpa2s-infra'],['PROJETS_PERSO[0]','invoice-components'],['PROJETS_PERSO[2]','culture-infra'],['PROJETS_PERSO[6]','apporgappr-flow'],['PROJETS_PERSO[7]','s1000d-flow'],['PROJETS_PERSO[8]','devlauncher-flow']];
  for(const [expr,diagram] of projects){
    vm.runInContext("openModal('projet',"+expr+")",ctx);
    assert.ok(g('modal-body').innerHTML.includes(diagram+'.en.svg'), diagram);
    assert.match(g('modal-body').innerHTML,/Open full-size diagram/);
  }
  for(const i of [1,2,3]){
    vm.runInContext("openModal('projet',PROJETS_FREELANCE["+i+"])",ctx);
    assert.doesNotMatch(g('modal-body').innerHTML,/assets\/diagrams/);
  }
  assert.match(g('skill-grid').innerHTML,/Scaleway · MPA2S/);
  assert.match(g('skill-grid').innerHTML,/cPanel, FTP/);

  assert.match(source,/"galleryId":\s*"quickdata"/);
  assert.match(source,/Agrandir la capture/);

  for(const lang of ['fr','en']){
    for(const id of ['invoice','xml','culture','solution','coursite','odoo-result','invoice-components','culture-infra','quickdata-infra','apporgappr-flow','s1000d-flow','devlauncher-flow','mpa2s-infra']){
      const svg=fs.readFileSync(path.join(__dirname,'..','assets','diagrams',id+'.'+lang+'.svg'),'utf8');
      assert.match(svg,/viewBox="/);
      assert.match(svg,/<title id="/);
      assert.match(svg,/<desc id="/);
      assert.doesNotMatch(svg,/<script\b|\bhref="https?:/);
    }
  }
  const p=JSON.parse(fs.readFileSync(path.join(__dirname,'..','assets','evidence','odoo-demo.json'),'utf8'));
  assert.equal(p.input_rows,p.accepted_rows+p.held_rows);
  assert.equal(p.after_import,p.after_replay);
  assert.equal(p.duplicates_on_replay,0);
  assert.equal(p.replay_equal,true);
});
