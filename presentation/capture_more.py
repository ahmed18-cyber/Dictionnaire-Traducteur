from playwright.sync_api import sync_playwright
p = sync_playwright().start()
b = p.chromium.launch(headless=True)
page = b.new_page()

# Dictionary Page search
page.goto('http://localhost:5175')
page.click('text=Ouvrir le dictionnaire')
page.wait_for_load_state('networkidle')
page.wait_for_timeout(1000)

page.fill('#dictionary-word', 'livre')
page.click('button[type="submit"]')
page.wait_for_timeout(3000)
page.screenshot(path='presentation/presentation_assets/screenshot_dictionary_result.png', full_page=True)
print('dictionary result captured')

# Arabic dictionary search
page.fill('#dictionary-word', 'كتاب')
page.select_option('#dictionary-language', 'ar')
page.click('button[type="submit"]')
page.wait_for_timeout(3000)
page.screenshot(path='presentation/presentation_assets/screenshot_dictionary_ar.png', full_page=True)
print('dictionary arabic captured')

# Translator search
page.goto('http://localhost:5175')
page.click('text=Ouvrir le traducteur')
page.wait_for_load_state('networkidle')
page.wait_for_timeout(1000)

page.fill('#translator-source-text', 'Bonjour tout le monde')
page.select_option('#translator-target-language', 'en')
page.click('button[type="submit"]')
page.wait_for_timeout(3000)
page.screenshot(path='presentation/presentation_assets/screenshot_translator_result.png', full_page=True)
print('translator result captured')

# Translator Arabic
page.fill('#translator-source-text', 'Hello world')
page.select_option('#translator-target-language', 'ar')
page.click('button[type="submit"]')
page.wait_for_timeout(3000)
page.screenshot(path='presentation/presentation_assets/screenshot_translator_ar.png', full_page=True)
print('translator arabic captured')

b.close()
p.stop()
print('all screenshots captured successfully!')
