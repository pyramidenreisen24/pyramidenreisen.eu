# Entfernt ueberzaehlige schliessende Tags (z.B. </main></main></main>).
# Browser ignorieren sie ohnehin, das Rendering bleibt gleich, das Markup wird gueltig.
import sys, json
from html.parser import HTMLParser
VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
OPT={'p','li','dt','dd','option','optgroup','tr','td','th','thead','tbody','tfoot','rt','rp','colgroup','caption'}

class P(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.lines = text.split('\n')
        self.stack=[]; self.orphan=[]
    def stelle(self):
        z, sp = self.getpos()
        return sum(len(x)+1 for x in self.lines[:z-1]) + sp
    def handle_starttag(self, tag, attrs):
        if tag in VOID: return
        self.stack.append((tag, self.stelle()))
    def handle_endtag(self, tag):
        if tag in VOID or tag in OPT: return
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i][0]==tag:
                del self.stack[i:]
                return
        self.orphan.append((tag, self.stelle()))

def fixe(text):
    p=P(text); p.feed(text)
    if not p.orphan: return text, []
    stellen=[]
    for tag, off in p.orphan:
        # Position des schliessenden Tags im Originaltext
        ende = text.find('>', off)+1
        stellen.append((off, ende, tag))
    neu=text
    for off, ende, tag in sorted(stellen, reverse=True):
        neu = neu[:off] + neu[ende:]
    return neu, [t for _,_,t in stellen]

if __name__ == '__main__':
    ziele=sys.argv[2:]
    trocken = '--dry' in sys.argv
    gesamt=0; dateien=0
    for f in ziele:
        s=open(f,encoding='utf-8').read()
        neu, weg = fixe(s)
        if weg:
            dateien+=1; gesamt+=len(weg)
            # Gegenprobe: nach der Korrektur darf nichts mehr uebrig sein
            p=P(neu); p.feed(neu)
            if p.orphan:
                print('WARNUNG, noch uebrig:', f, p.orphan[:3])
                continue
            if not trocken:
                open(f,'w',encoding='utf-8').write(neu)
    print(('trocken: ' if trocken else '')+'Dateien:', dateien, '| entfernte Tags:', gesamt)
