#!/usr/bin/env python3
"""Bundle per-language Archify HTML intermediates into ONE interactive single HTML file.

Unified manifest JSON format:
{
  "defaultLang": "en",
  "filePrefix": "eagle01-mainfw",
  "homeTab": "main",
  "languages": {
    "en":    {"title": "...", "hint": "...", "sourceStrip": {"codeLabel": "...", "codeUrl": "...", "note": "..."},
              "tabs": [{"id": "main", "file": "...-en.html", "label": "...", "group": "..."}]},
    "zh-TW": {...}, "zh-CN": {...}
  }
}
Tab files are resolved relative to the manifest file location.
Usage: python bundle.py <manifest.json> <output.html>
Language behavior: fresh open defaults to defaultLang (en); an explicit
hash (#/{lang}/{tab}) or ?lang= parameter selects that language instead.
Language preference is intentionally NOT persisted.
"""
import base64
import json
import pathlib
import re
import sys

LANG_NAMES = {
    "en": "English", "zh-TW": "繁體中文", "zh-CN": "简体中文", "ja": "日本語",
    "ko": "한국어", "es": "Español", "ru": "Русский", "th": "ไทย", "ar": "العربية",
    "de": "Deutsch", "fr": "Français", "it": "Italiano", "pt": "Português",
    "nl": "Nederlands", "vi": "Tiếng Việt", "id": "Bahasa Indonesia",
    "hi": "हिन्दी", "he": "עברית",
}

INTERCEPT = (
    "<script>document.addEventListener('click',function(e){"
    "var t=e.target;var a=t&&t.closest?t.closest('a[href]'):null;if(!a)return;"
    "var h=a.getAttribute('href');"
    "if(h&&/\\.html(\\?|#|$)/.test(h)){e.preventDefault();e.stopPropagation();"
    "try{parent.postMessage({type:'bl-nav',href:h},'*');}catch(_e){}}},true);"
    "window.addEventListener('message',function(e){var d=e.data||{};"
    "if(d.type!=='bl-theme')return;var t=d.theme;var p=d.pref||t;"
    "if(t!=='light'&&t!=='dark')return;"
    "var choice=p==='system'?'auto':p;"
    "var btn=document.querySelector('[data-theme-choice=\"'+choice+'\"]');"
    "if(btn){btn.click();return;}"
    "var cur=document.documentElement.getAttribute('data-theme');"
    "if(cur!==t){var tb=document.getElementById('btn-theme');"
    "if(tb){tb.click();}else{try{document.documentElement.setAttribute('data-theme',t);}catch(_e){}}}"
    "try{localStorage.setItem('archify-theme',t);}catch(_e2){}});"
    "document.addEventListener('click',function(e){"
    "var b=e.target&&e.target.closest?e.target.closest('#btn-parent-back'):null;"
    "if(!b)return;e.preventDefault();e.stopPropagation();"
    "var h=b.getAttribute('data-parent-href');"
    "if(!h){try{h=new URLSearchParams(location.search).get('from');}catch(_e){}}"
    "if(h){try{parent.postMessage({type:'bl-nav',href:h},'*');}catch(_e){}}},true);</script>"
)


def inject_intercept(html: str) -> str:
    idx = html.lower().rfind("</body>")
    if idx == -1:
        return html + INTERCEPT
    return html[:idx] + INTERCEPT + html[idx:]


def build(manifest_path: pathlib.Path, out_path: pathlib.Path) -> None:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    base = manifest_path.resolve().parent
    languages = manifest["languages"]
    default_lang = manifest.get("defaultLang", "en")
    home = manifest.get("homeTab", "main")

    blocks = []
    langs_js = {}
    for lang, ldata in languages.items():
        tabs_js = []
        for tab in ldata["tabs"]:
            src = (base / tab["file"]).resolve()
            raw = inject_intercept(src.read_text(encoding="utf-8"))
            b64 = base64.b64encode(raw.encode("utf-8")).decode("ascii")
            blocks.append(
                f'<script type="text/plain" data-lang="{lang}" data-page="{tab["id"]}" data-file="{pathlib.Path(tab["file"]).name}">\n{b64}\n</script>'
            )
            tabs_js.append({"id": tab["id"], "label": tab["label"], "group": tab.get("group", "")})
        langs_js[lang] = {
            "title": ldata.get("title", ""),
            "hint": ldata.get("hint", ""),
            "sourceStrip": ldata.get("sourceStrip", {}),
            "themeLabels": ldata.get("themeLabels", {}),
            "navLabels": ldata.get("navLabels", {}),
            "tabs": tabs_js,
        }

    lang_buttons = "".join(
        f'<button type="button" data-lang-btn="{code}">{ldata.get("langLabel") or LANG_NAMES.get(code, code)}</button>'
        for code, ldata in languages.items()
    )
    prefix = manifest.get("filePrefix", "report")
    langs_json = json.dumps(langs_js, ensure_ascii=False)

    shell = f"""<!DOCTYPE html>
<html lang="{default_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{languages[default_lang].get('title', 'Analysis Report')}</title>
<style>
  html,body{{height:100%}}
  body{{margin:0;height:100vh;display:flex;flex-direction:column;font-family:system-ui,'Microsoft JhengHei','PingFang TC','Noto Sans TC',sans-serif;background:#eceae6;color:#33383b}}
  header{{position:sticky;top:0;z-index:10;background:#34393d;color:#f2f0eb;padding:10px 14px 8px;border-bottom:1px solid #232628}}
  .title-row{{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center}}
  h1{{font-size:17px;margin:0;font-weight:600}}
  .langsw{{display:inline-flex;gap:4px;align-items:center}}
  .langsw button,.navsize button,.themesw button{{appearance:none;border:1px solid rgba(255,255,255,.30);background:transparent;color:#f2f0eb;border-radius:5px;padding:3px 10px;font-size:12px;cursor:pointer}}
  .langsw button:hover,.navsize button:hover,.themesw button:hover{{background:rgba(255,255,255,.14)}}
  .langsw button[aria-pressed="true"],.navsize button[aria-pressed="true"],.themesw button[aria-pressed="true"]{{background:#ece9e2;border-color:#ece9e2;color:#26292c;font-weight:700}}
  .navsize{{display:inline-flex;gap:4px;align-items:center;margin-left:auto}}
  .themesw{{display:inline-flex;gap:4px;align-items:center}}
  nav.tabs{{display:block;margin-top:6px}}
  .tabrow{{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:6px;border:1px solid rgba(255,255,255,.22);border-radius:6px;padding:6px 8px}}
  .tabrow.g-fw{{background:rgba(74,101,114,.16);border-color:rgba(148,178,193,.45)}}
  .tabrow.g-compile{{background:rgba(138,109,59,.16);border-color:rgba(201,171,111,.45)}}
  .tabrow.g-cunit{{background:rgba(79,107,88,.16);border-color:rgba(143,184,158,.45)}}
  button.tab{{appearance:none;border:1px solid rgba(255,255,255,.30);background:transparent;color:#f2f0eb;border-radius:5px;padding:5px 12px;font-size:13px;cursor:pointer}}
  button.tab:hover{{background:rgba(255,255,255,.14)}}
  button.tab[aria-selected="true"]{{background:#ece9e2;border-color:#ece9e2;color:#26292c;font-weight:700}}
  .tabgroup{{color:#fff;font-weight:700;font-size:12px;letter-spacing:.04em;padding:5px 12px;align-self:center;white-space:nowrap;min-width:104px;text-align:center;border-radius:5px;background:#555c60}}
  .g-fw .tabgroup{{background:#4a6572}}
  .g-compile .tabgroup{{background:#8a6d3b}}
  .g-cunit .tabgroup{{background:#059669}}
  .hint{{font-size:12px;color:#bcd3e8;margin-top:6px}}
  .sourcestrip{{display:none;flex-wrap:wrap;gap:2px 16px;align-items:baseline;padding:6px 2px 0;font-size:12px}}
  body[data-active="main"] .sourcestrip{{display:flex}}
  .sourcestrip .srclabel{{font-weight:700;color:#d8c9a3;white-space:nowrap}}
  .sourcestrip code{{font-family:ui-monospace,Consolas,monospace;font-size:11.5px;word-break:break-all}}
  .sourcestrip .srcnote{{color:rgba(255,255,255,.65)}}
  body[data-resolved-theme="light"] .sourcestrip .srclabel{{color:#8a6d3b}}
  body[data-resolved-theme="light"] .sourcestrip .srcnote{{color:#6b7178}}
  body.nav-compact .tab{{font-size:11px;padding:3px 8px}}
  body.nav-compact .tabgroup{{font-size:11px;min-width:76px;padding:3px 8px}}
  body.nav-compact .tabrow{{padding:3px 6px;margin-top:3px;gap:4px}}
  body.nav-compact .hint{{display:none}}
  body.nav-large .tab{{font-size:16px;padding:8px 16px}}
  body.nav-large .tabgroup{{font-size:14px;min-width:132px;padding:7px 14px}}
  body.nav-large .tabrow{{padding:10px 12px}}
  body.nav-hidden nav.tabs, body.nav-hidden .hint{{display:none}}
  body[data-resolved-theme="dark"]{{background:#1a1c1d}}
  body[data-resolved-theme="light"] header{{background:#f5f4f0;color:#33383b;border-bottom:1px solid #d8d4cc}}
  body[data-resolved-theme="light"] .hint{{color:#6b7178}}
  body[data-resolved-theme="light"] button.tab{{background:transparent;border-color:rgba(52,57,61,.35);color:#34393d}}
  body[data-resolved-theme="light"] button.tab:hover{{background:rgba(52,57,61,.08)}}
  body[data-resolved-theme="light"] button.tab[aria-selected="true"]{{background:#34393d;border-color:#34393d;color:#f5f4f0}}
  body[data-resolved-theme="light"] .navsize button, body[data-resolved-theme="light"] .themesw button, body[data-resolved-theme="light"] .langsw button{{background:transparent;border-color:rgba(52,57,61,.35);color:#34393d}}
  body[data-resolved-theme="light"] .navsize button:hover, body[data-resolved-theme="light"] .themesw button:hover, body[data-resolved-theme="light"] .langsw button:hover{{background:rgba(52,57,61,.08)}}
  body[data-resolved-theme="light"] .navsize button[aria-pressed="true"], body[data-resolved-theme="light"] .themesw button[aria-pressed="true"], body[data-resolved-theme="light"] .langsw button[aria-pressed="true"]{{background:#34393d;border-color:#34393d;color:#f5f4f0}}
  main{{flex:1;min-height:0}}
  iframe.page{{width:100%;height:100%;border:0;display:none;background:#fff}}
  iframe.page.active{{display:block}}
</style>
</head>
<body data-active="{home}" data-lang="{default_lang}">
<header>
  <div class="title-row">
    <h1 id="titleText">{languages[default_lang].get('title', 'Analysis Report')}</h1>
    <span class="langsw" role="group" aria-label="Language">{lang_buttons}</span>
    <span class="themesw" role="group" aria-label="Theme">
      <button type="button" data-theme-pref="system" aria-pressed="false">{languages[default_lang].get('themeLabels', {}).get('system', 'System')}</button><button type="button" data-theme-pref="dark" aria-pressed="false">{languages[default_lang].get('themeLabels', {}).get('dark', 'Dark')}</button><button type="button" data-theme-pref="light" aria-pressed="false">{languages[default_lang].get('themeLabels', {}).get('light', 'Light')}</button>
    </span>
    <span class="navsize" role="group" aria-label="Navigation size">
      <button type="button" data-navsize="large" aria-pressed="false">{languages[default_lang].get('navLabels', {}).get('large', 'Large')}</button><button type="button" data-navsize="standard" aria-pressed="false">{languages[default_lang].get('navLabels', {}).get('standard', 'Standard')}</button><button type="button" data-navsize="compact" aria-pressed="false">{languages[default_lang].get('navLabels', {}).get('compact', 'Compact')}</button><button type="button" data-navsize="hidden" aria-pressed="false">{languages[default_lang].get('navLabels', {}).get('hidden', 'Hide')}</button>
    </span>
  </div>
  <nav class="tabs" id="tabsNav" aria-label="Reports"></nav>
  <div class="hint" id="hintText">{languages[default_lang].get('hint', '')}</div>
  <div class="sourcestrip" id="sourceStrip"></div>
</header>
<main id="stage"></main>
{''.join(blocks)}
<script>
(function(){{
  var LANGS={langs_json};
  var DEFAULT_LANG='{default_lang}';
  var HOME_TAB='{home}';
  var stage=document.getElementById('stage');
  var navEl=document.getElementById('tabsNav');
  var blocks={{}};
  document.querySelectorAll('script[type="text/plain"][data-page]').forEach(function(b){{blocks[b.dataset.lang+'/'+b.dataset.page]=b;}});
  var created={{}};
  var currentLang=DEFAULT_LANG;
  var currentTab=HOME_TAB;
  function key(lang,tab){{return lang+'/'+tab;}}
  function decode(b64){{
    var bin=atob(b64.replace(/\\s+/g,''));
    var bytes=new Uint8Array(bin.length);
    for(var i=0;i<bin.length;i++)bytes[i]=bin.charCodeAt(i);
    return new TextDecoder('utf-8').decode(bytes);
  }}
  function groupClass(label){{
    if(label==='Firmware')return 'g-fw';
    if(label==='Compile')return 'g-compile';
    if(label.indexOf('CUNIT')===0)return 'g-cunit';
    return 'g-entry';
  }}
  function renderTabs(){{
    var tabs=(LANGS[currentLang]||{{}}).tabs||[];
    var html=''; var prevGroup=null;
    tabs.forEach(function(t){{
      if(t.group!==prevGroup){{ if(prevGroup!==null)html+='</div>'; html+='<div class="tabrow '+groupClass(t.group)+'"><span class="tabgroup">'+t.group+'</span>'; prevGroup=t.group; }}
      html+='<button type="button" class="tab" data-tab="'+t.id+'" aria-selected="'+(t.id===currentTab)+'">'+t.label+'</button>';
    }});
    if(prevGroup!==null)html+='</div>';
    navEl.innerHTML=html;
  }}
  function buildStrip(ss){{
    if(!ss)return '';
    var h='';
    if(ss.codeUrl)h+='<span><span class="srclabel">'+(ss.codeLabel||'')+'</span> <code>'+ss.codeUrl+'</code></span>';
    if(ss.docUrl)h+='<span><span class="srclabel">'+(ss.docLabel||'')+'</span> <code>'+ss.docUrl+'</code></span>';
    if(ss.note)h+='<span class="srcnote">'+ss.note+'</span>';
    return h;
  }}
  function activate(tabId,push){{
    var k=key(currentLang,tabId);
    if(!blocks[k])return;
    currentTab=tabId;
    document.querySelectorAll('iframe.page').forEach(function(f){{f.classList.toggle('active',f.dataset.key===k);}});
    document.querySelectorAll('button.tab').forEach(function(b){{b.setAttribute('aria-selected',b.dataset.tab===tabId?'true':'false');}});
    document.body.dataset.active=tabId;
    if(!created[k]){{
      var fr=document.createElement('iframe');
      fr.className='page active'; fr.dataset.key=k; fr.title=tabId;
      fr.srcdoc=decode(blocks[k].textContent);
      fr.addEventListener('load',function(){{try{{if(fr.contentWindow&&typeof resolveTheme==='function')fr.contentWindow.postMessage({{type:'bl-theme',theme:resolveTheme(currentThemePref),pref:currentThemePref}},'*');}}catch(e){{}}}});
      stage.appendChild(fr); created[k]=fr;
    }}
    if(push!==false){{try{{history.replaceState(null,'','#/'+currentLang+'/'+tabId);}}catch(e){{}}}}
  }}
  function setLang(lang,push){{
    if(!LANGS[lang])return;
    currentLang=lang;
    document.body.dataset.lang=lang;
    document.documentElement.lang=lang;
    var L=LANGS[lang];
    document.title=L.title||document.title;
    var t=document.getElementById('titleText'); if(t)t.textContent=L.title||'';
    var h=document.getElementById('hintText'); if(h)h.textContent=L.hint||'';
    var s=document.getElementById('sourceStrip'); if(s)s.innerHTML=buildStrip(L.sourceStrip||{{}});
    document.querySelectorAll('button[data-lang-btn]').forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.langBtn===lang?'true':'false');}});
    document.querySelectorAll('button[data-theme-pref]').forEach(function(b){{var lab=(L.themeLabels||{{}})[b.dataset.themePref]; if(lab)b.textContent=lab;}});
    document.querySelectorAll('button[data-navsize]').forEach(function(b){{var lab=(L.navLabels||{{}})[b.dataset.navsize]; if(lab)b.textContent=lab;}});
    renderTabs();
    activate(currentTab,false);
    if(push!==false){{try{{history.replaceState(null,'','#/'+lang+'/'+currentTab);}}catch(e){{}}}}
  }}
  navEl.addEventListener('click',function(e){{
    var b=e.target.closest?e.target.closest('button.tab'):null;
    if(b)activate(b.dataset.tab,true);
  }});
  document.querySelectorAll('button[data-lang-btn]').forEach(function(b){{
    b.addEventListener('click',function(){{setLang(b.dataset.langBtn,true);}});
  }});
  window.addEventListener('message',function(ev){{
    var d=ev.data||{{}};
    if(d.type!=='bl-nav'||!d.href)return;
    var path=String(d.href).split(/[?#]/)[0];
    var name=path.split('/').pop();
    var m=name.match(/^__FILE_PREFIX__-([a-z]+)(?:-(?:__LANG_ALT__))?\\.html$/);
    if(!m)return;
    var tid=m[1]==='report' ? HOME_TAB : m[1];
    if(blocks[key(currentLang,tid)])activate(tid,true);
  }});
  function parseHash(){{
    var parts=(location.hash||'').replace('#','').split('/').filter(function(x){{return x.length>0;}});
    if(parts.length>=2&&LANGS[parts[0]])return {{lang:parts[0],tab:parts[1]}};
    if(parts.length===1)return {{lang:null,tab:parts[0]}};
    return {{lang:null,tab:null}};
  }}
  window.addEventListener('hashchange',function(){{
    var p=parseHash();
    if(p.lang&&p.lang!==currentLang)setLang(p.lang,false);
    if(p.tab)activate(p.tab,false);
  }});
  var NAV_SIZES=['large','standard','compact','hidden'];
  function setNavSize(s,persist){{
    document.body.classList.remove('nav-large','nav-compact','nav-hidden');
    if(s==='large')document.body.classList.add('nav-large');
    if(s==='compact')document.body.classList.add('nav-compact');
    if(s==='hidden')document.body.classList.add('nav-hidden');
    document.querySelectorAll('button[data-navsize]').forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.navsize===s?'true':'false');}});
    if(persist){{try{{localStorage.setItem('bl-navsize',s);}}catch(e){{}}}}
  }}
  document.querySelectorAll('button[data-navsize]').forEach(function(b){{
    b.addEventListener('click',function(){{setNavSize(b.dataset.navsize,true);}});
  }});
  var navParam=new URLSearchParams(location.search).get('nav');
  var navStored=null;
  try{{navStored=localStorage.getItem('bl-navsize');}}catch(e){{}}
  setNavSize(NAV_SIZES.indexOf(navParam)>=0?navParam:(NAV_SIZES.indexOf(navStored)>=0?navStored:'standard'),false);
  var THEME_PREFS=['system','dark','light'];
  var currentThemePref='system';
  function resolveTheme(pref){{ if(pref==='light'||pref==='dark')return pref; return window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark'; }}
  function applyTheme(pref,persist){{
    currentThemePref=pref; var resolved=resolveTheme(pref);
    document.body.dataset.resolvedTheme=resolved;
    document.querySelectorAll('iframe.page').forEach(function(f){{try{{if(f.contentWindow)f.contentWindow.postMessage({{type:'bl-theme',theme:resolved,pref:pref}},'*');}}catch(e){{}}}});
    document.querySelectorAll('button[data-theme-pref]').forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.themePref===pref?'true':'false');}});
    if(persist){{try{{localStorage.setItem('bl-theme-pref',pref);}}catch(e){{}}}}
  }}
  document.querySelectorAll('button[data-theme-pref]').forEach(function(b){{
    b.addEventListener('click',function(){{applyTheme(b.dataset.themePref,true);}});
  }});
  var themeParam=new URLSearchParams(location.search).get('theme');
  var themeStored=null;
  try{{themeStored=localStorage.getItem('bl-theme-pref');}}catch(e){{}}
  applyTheme(THEME_PREFS.indexOf(themeParam)>=0?themeParam:(THEME_PREFS.indexOf(themeStored)>=0?themeStored:'system'),false);
  var themeMql=window.matchMedia('(prefers-color-scheme: light)');
  if(themeMql.addEventListener)themeMql.addEventListener('change',function(){{if(currentThemePref==='system')applyTheme('system',false);}});
  var langParam=new URLSearchParams(location.search).get('lang');
  var parsed0=parseHash();
  var initialLang=parsed0.lang||(LANGS[langParam]?langParam:DEFAULT_LANG);
  setLang(initialLang,false);
  if(parsed0.tab)activate(parsed0.tab,false); else activate(HOME_TAB,false);
}})();
</script>
</body>
</html>
"""
    shell = shell.replace("__FILE_PREFIX__", re.escape(prefix))
    shell = shell.replace("__LANG_ALT__", "|".join(re.escape(code) for code in languages))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(shell, encoding="utf-8")
    total_tabs = sum(len(v["tabs"]) for v in languages.values())
    print(f"bundled {total_tabs} tabs x {len(languages)} languages -> {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: python bundle.py <manifest.json> <output.html>", file=sys.stderr)
        raise SystemExit(2)
    build(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
