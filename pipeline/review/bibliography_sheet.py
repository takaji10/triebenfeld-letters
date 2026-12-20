# -*- coding: utf-8 -*-
"""
The spot sheet of the bibliography's incomplete entries (the editor, 2026-12-20: "show me a spot sheet of incomplete
Bibliography info, so I can provide it").

    python3 pipeline/review/bibliography_sheet.py [out.html]

One self-contained page, made for a phone: each row shows the entry as the bibliography prints it now, says what is
missing, and has the fields to fill in; "can't find" is an answer. The answers are kept in the browser as they are
typed and are handed over as a block of text ("Copy the answers") that is pasted back into the chat. The rows are
written below (ROWS); the entry shown is read from site/sources/bibliography.md, so a row whose gap has been closed
shows the finished entry and can be dropped from ROWS.

A field with a `prefill` carries Claude's proposal from general bibliographic knowledge, NOT from the site's records:
it is marked as such on the page, and is to be confirmed, corrected or cleared.
"""
import html
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

F = lambda key, label, hint='', prefill='': dict(key=key, label=label, hint=hint, prefill=prefill)

ROWS = [
    ('Printed works', [
        dict(id='dorow1843', entry='dorow1843', title='Dorow (1843): the publisher',
             ask='Who published part 2 of *Erlebtes aus den Jahren 1813–1820* at Leipzig in 1843? The records give only "Leipzig, 1843".',
             fields=[F('publisher', 'Publisher', 'as the title page prints it')]),
        dict(id='nmpol', entry='nmpol', title='Nazwy miejscowe Polski: the publisher',
             ask='Which publisher and place stand on the title pages of the volumes you cite? The series title and the editor are from your own source line.',
             fields=[F('publisher', 'Publisher', ''), F('place', 'Place', 'if not Kraków')]),
        dict(id='zychlinski1885', entry='zychlinski1885', title='Żychliński, Złota księga, year 7: year and publisher',
             ask='The year is reckoned from the series (one volume a year from 1879), not read off a title page, and no publisher is recorded. Year 13 (1891) has Jarosław Leitgeber, Poznań.',
             fields=[F('year', 'Year on the title page', ''), F('publisher', 'Publisher', 'Leitgeber again?')]),
        dict(id='boniecki1900', entry='boniecki1900', title='Boniecki, Herbarz polski, vol. 2: the year',
             ask='The record reckons 1900 from the usual date of volume 2; your bibliography gives the whole series, 1899–1913. What does the title page of volume 2 print?',
             fields=[F('year', 'Year on the title page of vol. 2', '')]),
        dict(id='pachonski1982', entry='pachonski1982', title='Pachoński in the Polski Słownik Biograficzny: volume and year',
             ask='Your bibliography says vol. 28, 1984–85; the record says vol. 27, 1982–83 (the file is named T.27). The pages, 582–84, agree. Which volume and years does the title page of the volume carry?',
             fields=[F('volume', 'Volume', ''), F('years', 'Years', '')]),
    ]),
    ('Newspapers and clippings', [
        dict(id='dziennikpoznanski19370807', entry='dziennikpoznanski19370807', title='Dziennik Poznański, 7 August 1937: the page',
             ask='On which page of the issue (R. 79, no. 180) does the column "Z Zagórowa" stand?', fields=[F('page', 'Page', '')]),
        dict(id='echotureckie1931018', entry='echotureckie1931018', title='Echo Tureckie, 6 May 1931: the page',
             ask='On which page of the issue (R. 8, no. 18) does "Zajście w Zagórowie" stand?', fields=[F('page', 'Page', '')]),
        dict(id='kurjerpoznanski19330712', entry='kurjerpoznanski19330712', title='Kurjer Poznański, 12 July 1933: issue and page',
             ask='What are the issue number and the page of "(Zhitleryzowani koloniści)"?',
             fields=[F('issue', 'Issue number', ''), F('page', 'Page', '')]),
        dict(id='kuryerpolski1754075', entry='kuryerpolski1754075', title='Kuryer Polski, no. 75, 1754: the page',
             ask='On which page does the report on Prusimski\'s funeral stand?', fields=[F('page', 'Page', '')]),
    ]),
    ('Your own survey', [
        dict(id='cemetery-survey', entry='cemetery-survey', title='The cemetery survey: date and place kept',
             ask='The records give only the year of the visit, 2023. The entry needs the exact date or dates of the visit, and where the survey is kept (a file or a report), if it is to be cited as unpublished.',
             fields=[F('date', 'Date(s) of the visit', ''), F('kept', 'Where the survey is kept', 'e.g. the file name or "in the author\'s papers"')]),
    ]),
    ('Archival holdings without a fonds', [
        dict(id='agad1174016', entry='agad1174016', title='AGAD 1/174/0/1/6: the fonds',
             ask='In which fonds of AGAD is this unit (the Governing Commission\'s collection of judgments and resolutions, 1807)? The signature starts 1/174.',
             fields=[F('fonds', 'Fonds', '')]),
        dict(id='agad11740273', entry='agad11740273', title='AGAD 1/174/0/2/73: the fonds',
             ask='The same question for the Governing Commission\'s papers kept at Dresden (1807).', fields=[F('fonds', 'Fonds', '')]),
        dict(id='app5371057', entry='app5371057', title='APP 53/71/0/-/57: the fonds',
             ask='In which fonds of the State Archive in Poznań is this court file of the Prince\'s hereditary-lease contract? The signature starts 53/71.',
             fields=[F('fonds', 'Fonds', '')]),
        dict(id='app539680801', entry='app539680801', title='APP 53/968/0/-/801: the fonds',
             ask='Your bibliography gives no fonds for the copies about the parcelling of 1805–1806 either. The unit sits among Breyer\'s papers (53/968): is the fonds "Albert Breyer – spuścizna", as for 545, 669, 716, 782 and 783?',
             fields=[F('fonds', 'Fonds', '')]),
    ]),
    ('The dictionaries the glossary cites', [
        dict(id='ref-mencel', entry='ref-mencel-patrimonial-courts-in-south-prussia', title='Mencel: the archival description',
             ask='The description on Szukaj w Archiwach that quotes T. Mencel\'s introduction: which fonds is it of, and what is its address?',
             fields=[F('fonds', 'Fonds', ''), F('url', 'Address (URL)', '')]),
        dict(id='ref-kruenitz', entry=None, title='Krünitz, Oekonomische Encyklopädie (40 entries): the work',
             ask='Claude\'s proposal, from general bibliographic knowledge and not from the site\'s records. Confirm, correct or clear it.',
             fields=[F('work', 'The work, in bibliography form', '', 'Krünitz, Johann Georg, et al. *Oekonomische Encyklopädie*. 242 vols. Berlin: Pauli, 1773–1858.')], proposal=True),
        dict(id='ref-adelung', entry=None, title='Adelung, Grammatisch-kritisches Wörterbuch (6 entries): the work',
             ask='Claude\'s proposal, from general bibliographic knowledge and not from the site\'s records. Confirm, correct or clear it.',
             fields=[F('work', 'The work, in bibliography form', '', 'Adelung, Johann Christoph. *Grammatisch-kritisches Wörterbuch der Hochdeutschen Mundart*. 2nd ed. 4 vols. Leipzig: Breitkopf, 1793–1801.')], proposal=True),
        dict(id='ref-grimm', entry=None, title='Grimm, Deutsches Wörterbuch (1 entry): the work',
             ask='Claude\'s proposal, from general bibliographic knowledge and not from the site\'s records. Confirm, correct or clear it.',
             fields=[F('work', 'The work, in bibliography form', '', 'Grimm, Jacob, and Wilhelm Grimm. *Deutsches Wörterbuch*. 16 vols. Leipzig: Hirzel, 1854–1961.')], proposal=True),
        dict(id='gloger-pages', entry=None, title='Gloger, Encyklopedia staropolska: the pages of five entries',
             ask='The volumes are from Wikisource (Folwark vol. 2; the other four vol. 4). Which pages do the entries stand on?',
             fields=[F('folwark', 'Folwark (vol. 2)', 'pages'), F('propinacja', 'Propinacja (vol. 4)', 'pages'),
                     F('soltys', 'Sołtys, sołtystwo (vol. 4)', 'pages'), F('starosta', 'Starosta (vol. 4)', 'pages'),
                     F('wloka', 'Włóka (vol. 4)', 'pages')]),
    ]),
    ('Two places where the sources disagree', [
        dict(id='arct-grod', entry='ref-arct-grod', title='Arct, "Gród": the page',
             ask='Your bibliography says p. 391 (no volume); the glossary\'s source line says vol. 1, p. 405. Which is right?',
             fields=[F('volume', 'Volume', ''), F('page', 'Page', '')]),
        dict(id='arct-stawisko', entry='ref-arct-stawisko', title='Arct, "Stawisko": the page',
             ask='Your bibliography says vol. 2, p. 774; the glossary\'s source line says vol. 2, p. 784. Which is right?',
             fields=[F('page', 'Page', '')]),
    ]),
]


def entry_html(eid):
    """The entry as the bibliography page prints it now (its <li id="bib-...">)."""
    if not eid:
        return ''
    md = io.open(os.path.join(ROOT, 'site', 'sources', 'bibliography.md'), encoding='utf-8').read()
    m = re.search(r'<li id="bib-' + re.escape(eid) + r'">(.*?)</li>', md, re.S)
    if not m:
        return ''
    s = re.sub(r'<mark class="bib-gap">.*?</mark>', '', m.group(1), flags=re.S)
    s = re.sub(r'<a [^>]*>(.*?)</a>', r'\1', s)
    return s.strip()


def italics(t):
    return re.sub(r'\*([^*]+)\*', r'<em>\1</em>', html.escape(t, quote=False))


def build():
    rows, n = [], 0
    for sect, items in ROWS:
        rows.append(f'<h2>{html.escape(sect)}</h2>')
        for r in items:
            n += 1
            cur = entry_html(r.get('entry'))
            rows.append(f'<section class="row" id="row-{r["id"]}" data-id="{r["id"]}">')
            rows.append(f'<h3><span class="n">{n}</span> {html.escape(r["title"])}</h3>')
            if cur:
                rows.append(f'<p class="entry">{cur}</p>')
            rows.append(f'<p class="ask">{italics(r["ask"])}</p>')
            if r.get('proposal'):
                rows.append('<p class="prop">Claude\'s proposal, not from the site\'s records.</p>')
            for f in r['fields']:
                fid = f'{r["id"]}--{f["key"]}'
                if f['prefill']:
                    rows.append(f'<label for="{fid}">{html.escape(f["label"])}</label>'
                                f'<textarea id="{fid}" rows="3" data-pre="{html.escape(f["prefill"])}">{html.escape(f["prefill"])}</textarea>')
                else:
                    rows.append(f'<label for="{fid}">{html.escape(f["label"])}'
                                f'{(" <small>(" + html.escape(f["hint"]) + ")</small>") if f["hint"] else ""}</label>'
                                f'<input id="{fid}" type="text" autocomplete="off">')
            if r.get('proposal'):
                rows.append(f'<label class="cant"><input id="{r["id"]}--ok" type="checkbox"> The proposal is right as it stands</label>')
            rows.append(f'<label class="cant"><input id="{r["id"]}--cant" type="checkbox"> I can\'t find it</label>')
            rows.append('</section>')
    return n, '\n'.join(rows)


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bibliography: details to supply</title>
<meta name="claude:search" content="A form of short questions, one per incomplete bibliography entry, each showing the entry as it stands, what is missing, and fields to fill in. Answers are kept as typed and copied as one block of text. Also called a spot sheet.">
<style>
:root{--bg:#fbfaf7;--fg:#222;--mute:#666;--line:#ddd;--ok:#2a6b2a;--card:#fff;--hi:#8a5a00}
@media (prefers-color-scheme:dark){:root{--bg:#1b1a18;--fg:#e8e6e1;--mute:#9a968e;--line:#3a3834;--ok:#7fc27f;--card:#242320;--hi:#e0b060}}
*{box-sizing:border-box}body{font:16px/1.5 Georgia,serif;max-width:760px;margin:0 auto;padding:0 14px 90px;background:var(--bg);color:var(--fg)}
h1{font-size:1.35rem;margin:1rem 0 .3rem}h2{font-size:1.05rem;margin:1.8rem 0 .4rem;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}
h3{font-size:1rem;margin:0 0 .4rem}.n{display:inline-block;min-width:1.6em;color:var(--mute)}
.row{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:11px 13px;margin:11px 0}
.row.done{border-left:5px solid var(--ok)}
.entry{font-size:.9rem;margin:.2rem 0 .5rem;padding:.4rem .6rem;border-left:3px solid var(--line);overflow-wrap:anywhere}
.ask{margin:.3rem 0 .6rem}.prop{color:var(--hi);font-size:.85rem;margin:.1rem 0 .4rem}
label{display:block;font-size:.88rem;margin:.55rem 0 .15rem}small{color:var(--mute)}
input[type=text],textarea{width:100%;font:inherit;padding:7px 8px;background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:4px}
label.cant{display:flex;gap:.5rem;align-items:center;margin-top:.7rem;color:var(--mute)}label.cant input{width:auto}
#bar{position:fixed;left:0;right:0;bottom:0;background:var(--card);border-top:1px solid var(--line);padding:9px 14px;display:flex;gap:10px;align-items:center;justify-content:center}
button{font:inherit;padding:8px 16px;border-radius:5px;border:1px solid var(--fg);background:var(--fg);color:var(--bg);cursor:pointer}
#out{display:none;width:100%;margin:1rem 0;font:13px/1.4 ui-monospace,Consolas,monospace;min-height:12rem}
#status{color:var(--mute);font-size:.9rem}
</style></head><body>
<h1>Bibliography: details to supply</h1>
<p>__N__ entries are marked "Incomplete" on the bibliography page. Each card shows the entry as it reads now and what is
missing. Fill in what you have; tick "I can't find it" where you cannot, and leave the rest. Your answers are kept as you
type. When you are done, tap <b>Copy the answers</b> and paste them into the chat.</p>
__ROWS__
<textarea id="out" readonly aria-label="The answers"></textarea>
<div id="bar"><span id="status"></span><button id="copy" type="button">Copy the answers</button></div>
<script>
var KEY='bibsheet-2026-12-20';
var rows=[].slice.call(document.querySelectorAll('.row'));
function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}');}catch(e){return {};}}
function store(o){try{localStorage.setItem(KEY,JSON.stringify(o));}catch(e){}}
function fields(row){return [].slice.call(row.querySelectorAll('input,textarea'));}
function val(e){return e.type==='checkbox'?e.checked:e.value;}
function state(){var o={};rows.forEach(function(r){fields(r).forEach(function(e){o[e.id]=val(e);});});return o;}
function refresh(){var done=0;rows.forEach(function(r){var any=fields(r).some(function(e){
  if(e.type==='checkbox')return e.checked;
  var pre=e.getAttribute('data-pre');return e.value.trim()!==''&&e.value!==pre;});
  r.classList.toggle('done',any);if(any)done++;});
  document.getElementById('status').textContent=done+' of '+rows.length+' answered';}
function text(){var L=['Bibliography details, answered '+new Date().toISOString().slice(0,10)];
  rows.forEach(function(r){var id=r.getAttribute('data-id'),parts=[],cant=false;
    var ok=false;
    fields(r).forEach(function(e){if(e.type==='checkbox'){if(e.id.slice(-4)==='--ok')ok=e.checked;else cant=e.checked;return;}});
    fields(r).forEach(function(e){if(e.type==='checkbox')return;
      var v=e.value.trim(),pre=e.getAttribute('data-pre');
      if(pre!==null){if(v==='')parts.push(e.id.split('--')[1]+': (cleared)');
        else if(v!==pre)parts.push(e.id.split('--')[1]+': '+v);
        else if(ok)parts.push(e.id.split('--')[1]+': (proposal confirmed)');}
      else if(v)parts.push(e.id.split('--')[1]+': '+v);});
    if(cant)L.push(id+' | can\\'t find it'+(parts.length?' | '+parts.join(' | '):''));
    else if(parts.length)L.push(id+' | '+parts.join(' | '));});
  return L.join('\\n');}
var saved=load();
rows.forEach(function(r){fields(r).forEach(function(e){
  if(e.id in saved){if(e.type==='checkbox')e.checked=!!saved[e.id];else e.value=saved[e.id];}
  e.addEventListener('input',function(){store(state());refresh();});
  e.addEventListener('change',function(){store(state());refresh();});});});
refresh();
document.getElementById('copy').addEventListener('click',function(){
  var t=text(),out=document.getElementById('out');out.value=t;out.style.display='block';out.select();
  var done=function(){document.getElementById('status').textContent='Copied: paste it into the chat';};
  try{navigator.clipboard.writeText(t).then(done,function(){document.getElementById('status').textContent='Select the text above and copy it';});}
  catch(e){document.getElementById('status').textContent='Select the text above and copy it';}
});
</script>
<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>
</body></html>
"""


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'review', 'bibliography_sheet', 'index.html')
    n, rows = build()
    page = PAGE.replace('__N__', str(n)).replace('__ROWS__', rows)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    io.open(out, 'w', encoding='utf-8', newline='\n').write(page)
    print(f'{n} rows -> {out}')


if __name__ == '__main__':
    main()
