from playwright.sync_api import sync_playwright
p = sync_playwright().start()
b = p.chromium.launch(headless=True)
page = b.new_page()

page.goto('http://localhost:5175/translator')
page.wait_for_load_state('networkidle')
page.wait_for_timeout(2000)

page.wait_for_selector('#translator-source-text:not([disabled])', timeout=10000)

page.fill('#translator-source-text', 'Bonjour tout le monde')
page.select_option('#translator-target-language', 'en')
page.click('button[type="submit"]')
page.wait_for_timeout(3000)
page.screenshot(path='presentation/presentation_assets/screenshot_translator_result.png', full_page=True)
print('translator result captured')

page.fill('#translator-source-text', 'Hello world')
page.select_option('#translator-target-language', 'ar')
page.click('button[type="submit"]')
page.wait_for_timeout(3000)
page.screenshot(path='presentation/presentation_assets/screenshot_translator_ar.png', full_page=True)
print('translator arabic captured')

b.close()
p.stop()
