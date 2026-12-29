# Zweiter Durchgang: fehlende schliessende Tags ergaenzen, dort wo ein Eltern-Element
# seine Kinder implizit schliesst. Browser machen das genauso, das Rendering bleibt gleich.
import sys
from html.parser import HTMLParser
VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
OPT={'p','li','dt','dd','option','optgroup','tr','td','th','thead','tbody','tfoot','rt','rp','colgroup','caption'}

class P(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.lines=text.split('\n'); self.stack=[]; self.orphan=[]; self.einfuegen=[]
    def stelle(self):
        z,sp=self.getpos()
        return sum(len(x)+1 for x in self.lines[:z-1])+sp
    def handle_starttag(self, tag, attrs):
        if tag in VOID: return
        self.stack.append((tag,self.stelle()))
    def handle_endtag(self, tag):
        if tag in VOID or tag in OPT: return
        for i in range(len(self.stack)-1,-1,-1):
            if self.stack[i][0]==tag:
                oben=[t for t,_ in self.stack[i+1:] if t not in OPT]
                if oben:
                    self.einfuegen.append((self.stelle(), ''.join('</%s>' % t for t in reversed(oben))))
                del self.stack[i:]; return
        self.orphan.append((tag,self.stelle()))

def repariere(text):
    for _ in range(4):
        p=P(text); p.feed(text)
        offen=[(t,o) for t,o in p.stack if t not in OPT]
        if not p.orphan and not p.einfuegen and not offen:
            return text, True
        # 1. ueberzaehlige schliessende Tags entfernen (von hinten nach vorn)
        for tag, off in sorted(p.orphan, key=lambda x:-x[1]):
            ende=text.find('>', off)+1
            text=text[:off]+text[ende:]
        # 2. fehlende schliessende Tags vor dem Eltern-Ende einsetzen
        for off, tags in sorted(p.einfuegen, key=lambda x:-x[0]):
            text=text[:off]+tags+text[off:]
        # 3. am Dateiende offene Elemente schliessen (vor </body>)
        if offen:
            tags=''.join('</%s>' % t for t,_ in reversed(offen))
            i=text.rfind('</body>')
            if i>0: text=text[:i]+tags+text[i:]
            else: text=text+tags
    p=P(text); p.feed(text)
    ok = not p.orphan and not p.einfuegen and not [1 for t,_ in p.stack if t not in OPT]
    return text, ok

if __name__=='__main__':
    trocken='--dry' in sys.argv
    dateien=0; warn=[]
    for f in sys.argv[2:]:
        if f=='--dry': continue
        s=open(f,encoding='utf-8').read()
        neu, ok = repariere(s)
        if neu!=s:
            dateien+=1
            if not ok: warn.append(f)
            if not trocken: open(f,'w',encoding='utf-8').write(neu)
    print(('trocken: ' if trocken else '')+'Dateien:', dateien, '| nicht sauber:', warn[:5])
