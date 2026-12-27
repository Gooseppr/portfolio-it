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
  document: {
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
  const links=evaluate('PROJETS_PERSO.filter(p=>p.url).map(p=>p.url)');
  assert.equal(links.length,4);
  assert.ok(links.every(link=>link.startsWith('https://')));
  assert.ok(!links.some(link=>/github.com\/Gooseppr\/(ppr-xml|e-facturation$|ppr-culture)/i.test(link)));
});

test('competence families and freelance/apprentissage context are rendered', () => {
  assert.equal(evaluate('new Set(SKILL_DATA.map(s=>s.name)).size===SKILL_DATA.length'),true);
  assert.equal(evaluate('SKILL_DATA.every(s=>FAMILIES.some(f=>f.id===s.family))'),true);
  evaluate("activeFilters.add('pedago');renderSkills()");
  const markup=get('skill-grid').innerHTML;
  assert.equal((markup.match(/class="skill-card/g)||[]).length,4);
  assert.match(markup,/Formation technique/);
  assert.match(markup,/class="skill-tag mission"/);
  assert.match(markup,/Animation d’interfaces/);
  assert.match(markup,/Apprentissage/);
  evaluate("activeFilters.clear();renderSkills()");
  assert.match(get('skill-grid').innerHTML,/Scaleway/);
});
