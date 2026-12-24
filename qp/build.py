"""Stamp the Quiet Precision Soft layer into an SWTHZ app page.
   python3 build.py <layer> <in.html> <out.html>
   The block sits just before </head>, between two markers, and is replaced on every run (safe to re-run)."""
import re, sys, pathlib
HERE = pathlib.Path(__file__).parent
START, END = '<!-- qp-soft:start -->', '<!-- qp-soft:end -->'
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400&family=Manrope:wght@400;700&display=swap">\n')
BOOT = ("<script>(function(){var d=document.documentElement,K='swthzTheme';try{if(localStorage.getItem(K)==='light')d.setAttribute('data-theme','light')}catch(e){}"
        "if(%(switch)s)document.addEventListener('DOMContentLoaded',function(){var b=document.createElement('button'),w=document.createElement('div');b.type='button';b.className='qp-theme-switch';w.className='qp-theme-row';"
        "function lab(){b.textContent=d.getAttribute('data-theme')==='light'?'Switch to Dusk':'Switch to Daylight'}"
        "b.addEventListener('click',function(){var l=d.getAttribute('data-theme')==='light';if(l)d.removeAttribute('data-theme');else d.setAttribute('data-theme','light');try{localStorage.setItem(K,l?'dark':'light')}catch(e){}lab()});"
        "lab();w.appendChild(b);document.body.appendChild(w)})})();</script>\n")
def block(layer, switch=True):
    css = (HERE/'src'/'tokens.css').read_text() + '\n' + (HERE/'src'/f'{layer}.css').read_text()
    assert '</style' not in css and '</script' not in css
    boot = '' if switch is None else BOOT % {'switch': 'true' if switch else 'false'}
    return f"{START}\n{FONTS}<style id=\"qp-soft\">\n{css}</style>\n{boot}{END}\n"
def stamp(html, layer, switch=True):
    html = re.sub(re.escape(START)+r'.*?'+re.escape(END)+r'\n?', '', html, flags=re.S)
    assert html.count('</head>') == 1, 'expected exactly one </head>'
    return html.replace('</head>', block(layer, switch) + '</head>')
if __name__ == '__main__':
    layer, src, dst = sys.argv[1:4]
    switch = None if '--dusk-only' in sys.argv else ('--no-switch' not in sys.argv)
    out = stamp(pathlib.Path(src).read_text(encoding='utf-8'), layer, switch)
    pathlib.Path(dst).write_text(out, encoding='utf-8'); print(dst, len(out))
