from browser_setup import start
from allpairspy import AllPairs
from itertools import combinations,product
import csv,time,json
from pathlib import Path
from selenium.webdriver.support.ui import WebDriverWait
levels=[['','Ocean','Čaj & more'],['','Ana','Šimić'],['','Atlas','Život + mir']]
manual=[(i,j,(i+j)%3) for i in range(3) for j in range(3)]
auto=list(map(tuple,AllPairs([list(range(3)) for _ in levels])))
cases=list(dict.fromkeys(manual+auto))
for suite in [manual,auto]:
 for i,j in combinations(range(3),2):
  assert {(r[i],r[j]) for r in suite}==set(product(range(3),repeat=2))
print(manual,auto,flush=True)
with start() as d,open('UI.csv','w') as f:
 w=csv.writer(f);w.writerow(['ID','Ručni','AllPairs','ABC','Naslov','Autor','Opis','Očitano','Status'])
 d.get('https://archive.org/advancedsearch.php')
 WebDriverWait(d,35).until(lambda d:d.execute_script('return document.readyState')=='complete')
 Path('timing.json').write_text(json.dumps(d.execute_script('return performance.getEntriesByType("navigation")[0].toJSON()'),indent=2))
 fields=[d.find_element('name',k+'_query') for k in ['title','creator','description']]
 d.execute_script('arguments[0].scrollIntoView({block:"center"})',fields[0])
 d.save_screenshot('forma.png')
 for n,row in enumerate(cases,1):
  expected=[l[v] for l,v in zip(levels,row)]
  for e in fields:e.clear()
  for e,v in zip(fields,expected):
   e.click()
   if v:e.send_keys(v)
  actual=[e.get_property('value') for e in fields]
  ok=actual==expected and all(e.is_displayed() and e.is_enabled() for e in fields)
  ident=f'TC{n:02}'
  w.writerow([ident,int(row in manual),int(row in auto),''.join(map(str,row)),*expected,repr(actual),'PASS' if ok else 'FAIL'])
  d.save_screenshot(ident+'.png')
  assert ok
