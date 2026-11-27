from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(accept_downloads=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text());
 def click(x):page.locator('#'+x).click()
 def val(x):return page.locator('#'+x).inner_text()
 assert val('out1')=='2\n9' and val('out2')=='YES';click('chain');assert val('out2')=='NO';click('start');assert val('count')=='0';click('next');assert val('count')=='1';click('prev');assert val('count')=='0';click('end');assert val('count')=='7';click('play');click('play');click('example');page.locator('#query').fill('4');click('search');assert 'Найдено: 4'==val('found');page.locator('g[data-v="7"]').click();assert 'Ключ: 7' in val('detail');page.locator('#order').select_option('pre');assert val('traversal').startswith('7 ');click('experiment');assert '127' in val('chart');click('theme');assert page.locator('body').get_attribute('class')=='light';
 with page.expect_download() as d:click('export')
 assert d.value.suggested_filename=='treelab.json';click('empty');assert val('count')=='0';click('random');assert int(val('count'))>0;page.locator('#data').fill('bad');click('build');assert val('error');click('example');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors;print('Browser checks passed');b.close()
