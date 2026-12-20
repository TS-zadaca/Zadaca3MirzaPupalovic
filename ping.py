from browser_setup import start
import time
with start() as d:
 d.get('https://tools.pingdom.com/')
 time.sleep(4)
 for b in d.find_elements('id','onetrust-reject-all-handler'):
  if b.is_displayed():b.click()
 d.find_element('id','urlInput').send_keys('https://archive.org/advancedsearch.php')
 d.find_element('css selector','input[type=submit]').click()
 for i in range(6):
  time.sleep(5)
  d.save_screenshot('pingdom.png')
  print(d.current_url,d.find_element('tag name','body').text[:500],flush=True)
