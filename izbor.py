from browser_setup import start
import datetime,time
with start() as d:
 d.get('https://randomgenerate.io/random-website-generator')
 time.sleep(3)
 print(d.title,d.find_element('tag name','body').text[:300])
 d.save_screenshot('generator.png')
 # Zabilježi URL bez otvaranja nepoznatih stranica.
 d.execute_script('window.open=(url)=>{window.izbor=url}')
 with open('izbor.txt','w') as f:
  for i in range(1200):
   url=d.execute_script("document.querySelector('.generate_btn').click();return window.izbor")
   print(datetime.datetime.now(datetime.timezone.utc).isoformat(),url,file=f)
   if not url or url=='https://www.archive.org/':break
 print(i,url)
