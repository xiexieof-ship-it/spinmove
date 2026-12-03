import requests
r = requests.get('https://xiexieof-ship-it.github.io/spinmove/index.html?v=3', timeout=15)
print('Status:', r.status_code)
t = r.text
print('Has lang-en-btn:', 'lang-en-btn' in t)
print('Has lang-zh-btn:', 'lang-zh-btn' in t)  
print('Has lang-ur-btn:', 'lang-ur-btn' in t)
print('Has setLang:', 'function setLang' in t)
print('Has applyI18n:', 'function applyI18n' in t)
print('Has I18N:', 'I18N' in t)
print('Has onclick setLang:', "setLang('en')" in t)
print('Has I18N.en.nav:', "app.nav.home" in t)
print('Size:', len(t))
