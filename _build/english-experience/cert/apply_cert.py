#!/usr/bin/env python3
"""Adds the one KCE completion certificate (on screen + print button) to the four final English Experience lessons.
Idempotent. Run from anywhere:  python3 apply_cert.py [student ...]
Elina: replaces the old .cert block in the last slide. Bérénice / Camille / Hugo: extra engine lines after the
template engine (allowed by ee_validate.py --final) that insert the block above the goodbye on the victory slide."""
import re, sys
REPO = '/home/claude/kgh/'
S = {
 'elina':    ('elina/Elina_Lesson34_AllAboutMeShow.html', 'Elina Blot', '34 lessons', '34 leçons', 'English Explorer', "Exploratrice de l'anglais"),
 'berenice': ('berenice/Berenice_Lesson34_SeasonFinaleYoureTheHost.html', 'Bérénice Blot', '34 episodes', '34 épisodes', 'Talk Show Host', 'Animatrice de talk-show'),
 'camille':  ('camille/Camille_Lesson30_ShowAndTell.html', 'Camille Carreau', '30 lessons', '30 leçons', 'English Storyteller', 'Conteuse en anglais'),
 'hugo':     ('hugo/Hugo_Lesson30_ThePressConference.html', 'Hugo Carreau', '30 lessons', '30 leçons', 'Champion of the Year', "Champion de l'année"),
}
CSS = (
".kcert{box-sizing:border-box;margin:18px auto 8px;max-width:700px;background:#fff;border:3px solid #0A1F3D;border-radius:6px;padding:10px;text-align:center;color:#0A1F3D;font-family:Arial,Helvetica,sans-serif;line-height:1.35}"
".kcert *{box-sizing:border-box}"
".kcert .kc-in{border:2px solid #C9A84C;border-radius:3px;padding:20px 16px 14px}"
".kcert .kc-brand{font:700 12px/1.2 Arial,Helvetica,sans-serif;letter-spacing:3px;color:#C9A84C;text-transform:uppercase}"
".kcert .kc-title{font:700 clamp(22px,5vw,32px)/1.15 Georgia,'Times New Roman',serif;color:#0A1F3D;margin-top:8px}"
".kcert .kc-fr{display:block;font:italic 400 13px/1.3 Georgia,'Times New Roman',serif;color:#0047BA;margin-top:2px}"
".kcert .kc-rule{width:90px;height:3px;background:#C9A84C;margin:12px auto}"
".kcert .kc-pres{font-size:14px}"
".kcert .kc-name{font:700 clamp(32px,8vw,50px)/1.1 Georgia,'Times New Roman',serif;color:#0A1F3D;margin:8px 0 6px}"
".kcert .kc-for{font-size:15px;max-width:520px;margin:0 auto}"
".kcert .kc-award{display:inline-block;margin-top:12px;padding:6px 16px;border:2px solid #C9A84C;border-radius:999px;font:700 15px/1.25 Georgia,'Times New Roman',serif;color:#0A1F3D}"
".kcert .kc-award i{display:block;font:italic 400 12px/1.2 Georgia,'Times New Roman',serif;color:#0047BA}"
".kcert .kc-sign{display:flex;justify-content:space-between;gap:16px;margin:18px auto 0;max-width:520px;text-align:center}"
".kcert .kc-sign div{flex:1;border-top:1.5px solid #0A1F3D;padding-top:5px;font-size:11.5px}"
".kcert .kc-sign b{display:block;font:italic 700 15px/1.2 Georgia,'Times New Roman',serif}"
".kcert .kc-foot{margin-top:14px;font-size:9.5px;line-height:1.45;color:#0A1F3D}"
".kcert .kc-foot b{color:#C9A84C}"
".kcert-bar{text-align:center;margin:4px 0 12px}"
".kcert-btn{font:700 15px/1 Arial,Helvetica,sans-serif;color:#fff;background:#0A1F3D;border:2px solid #C9A84C;border-radius:999px;padding:11px 20px;cursor:pointer}"
".kcert-btn span{display:block;font:italic 400 11.5px/1.3 Georgia,serif;color:#C9A84C;margin-top:3px}"
"#kcertPrint{display:none}"
"@media print{@page{size:landscape;margin:0}"
"html.kc-printing,html.kc-printing body{background:#fff!important;margin:0!important;padding:0!important;height:auto!important;min-height:0!important;overflow:visible!important}"
"html.kc-printing body>*:not(#kcertPrint){display:none!important}"
"html.kc-printing #kce-legal{display:none!important}"
"html.kc-printing #kcertPrint{display:flex!important;align-items:stretch;position:fixed;left:0;top:0;right:0;bottom:0;padding:8mm;margin:0;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}"
"html.kc-printing #kcertPrint .kcert{flex:1;max-width:none;margin:0;border-width:5px;padding:4mm;display:flex}"
"html.kc-printing #kcertPrint .kc-in{flex:1;display:flex;flex-direction:column;justify-content:center;border-width:2.5px;padding:5mm 14mm 4mm}"
"html.kc-printing #kcertPrint .kc-brand{font-size:13pt;letter-spacing:5px}"
"html.kc-printing #kcertPrint .kc-title{font-size:34pt;margin-top:3mm}"
"html.kc-printing #kcertPrint .kc-fr{font-size:13pt}"
"html.kc-printing #kcertPrint .kc-rule{width:40mm;margin:4mm auto}"
"html.kc-printing #kcertPrint .kc-pres{font-size:15pt}"
"html.kc-printing #kcertPrint .kc-name{font-size:52pt;margin:2mm 0 3mm}"
"html.kc-printing #kcertPrint .kc-for{font-size:16pt;max-width:210mm}"
"html.kc-printing #kcertPrint .kc-award{align-self:center;margin-top:5mm;padding:2.5mm 9mm;font-size:16pt}"
"html.kc-printing #kcertPrint .kc-award i{font-size:13pt}"
"html.kc-printing #kcertPrint .kc-sign{width:100%;max-width:200mm;margin-top:9mm;gap:20mm}"
"html.kc-printing #kcertPrint .kc-sign div{font-size:12pt;padding-top:2mm}"
"html.kc-printing #kcertPrint .kc-sign b{font-size:17pt}"
"html.kc-printing #kcertPrint .kc-foot{font-size:10pt;margin-top:6mm}}"
)
JS = ("(function(){var c=document.getElementById('kcert');if(!c)return;var p=document.getElementById('kcertPrint');"
      "if(!p){p=document.createElement('div');p.id='kcertPrint';document.body.appendChild(p)}"
      "p.innerHTML='';p.appendChild(c.cloneNode(true)).removeAttribute('id');var h=document.documentElement;h.classList.add('kc-printing');"
      "var done=function(){h.classList.remove('kc-printing');p.innerHTML='';window.removeEventListener('afterprint',done)};"
      "window.addEventListener('afterprint',done);window.print()})()")
def block(name, n_en, n_fr, aw_en, aw_fr):
    return ('<style>' + CSS + '</style>'
      '<div class="cert kcert" id="kcert"><div class="kc-in">'
      '<div class="kc-brand">KingCretot Experience</div>'
      '<div class="kc-title">Certificate of Completion</div><span class="kc-fr">Certificat de réussite</span>'
      '<div class="kc-rule"></div>'
      '<div class="kc-pres">This certificate is proudly presented to<span class="kc-fr">Ce certificat est décerné à</span></div>'
      f'<div class="kc-name">{name}</div>'
      f'<div class="kc-for">for completing the English Experience: {n_en} of English with KingCretot Experience, 2026–2027 school year.'
      f"<span class=\"kc-fr\">pour avoir terminé le parcours English Experience : {n_fr} d'anglais avec KingCretot Experience, année scolaire 2026-2027.</span></div>"
      f'<div class="kc-award">{aw_en}<i>{aw_fr}</i></div>'
      '<div class="kc-sign"><div><b>Jonathan King-Cretot</b>Co-Founder and CEO, KingCretot Experience</div><div><b>May 2027</b>Date · mai 2027</div></div>'
      '<div class="kc-foot"><b>KingCretot Experience</b> · Approved Provider: Step Up For Students · Arizona ESA · West Virginia Hope Scholarship<br>kingcretot.com · kce@kingcretot.com · 914.809.0112 · PO Box 2322, Arcadia, FL 34265</div>'
      '</div></div>'
      f'<div class="kcert-bar"><button type="button" class="kcert-btn" onclick="{JS}">🖨️ Print the certificate<span>Imprimer le certificat</span></button></div>')
MARK0, MARK1 = '/* ---------- completion certificate (final lesson only) ---------- */', '/* ---------- end completion certificate ---------- */'
for st in (sys.argv[1:] or list(S)):
    f, name, n_en, n_fr, aw_en, aw_fr = S[st]; p = REPO + f; s = open(p, encoding='utf-8').read(); b = block(name, n_en, n_fr, aw_en, aw_fr)
    if st == 'elina':
        if 'id="kcert"' in s:
            a = s.index('<style>.kcert{'); z = s.index('</button></div>', a) + len('</button></div>'); s = s[:a] + b + s[z:]
        else:
            m = re.search(r'<div class="cert">.*?\n  </div>\n', s, re.S); assert m and s.count('<div class="cert">') == 1
            s = s[:m.start()] + b + '\n' + s[m.end():]
    else:
        if MARK0 in s: s = s[:s.index(MARK0)] + s[s.index(MARK1) + len(MARK1) + 1:]
        m = re.search(r'<script>\nconst L = \{[^\n]*\};\n', s); end = s.find('</script>', m.end()); assert s[end-1] == '\n'
        js = (MARK0 + '\n(function(){\n  const v = document.querySelector(".victory"); if (!v) return;\n  const g = v.querySelector(".goal");\n'
              '  const html = ' + repr(b).replace('</', '<\\/') + ';\n  if (g) g.insertAdjacentHTML("beforebegin", html); else v.insertAdjacentHTML("beforeend", html);\n})();\n' + MARK1 + '\n')
        s = s[:end] + js + s[end:]
    open(p, 'w', encoding='utf-8').write(s); print('certificate applied:', f)
