"""Review-only authoring experiment for the fixed checkpoint fixtures."""
from pathlib import Path
from html import escape, unescape
import json, re, sys

root = Path(__file__).resolve().parent
scripts = root.parent/'.agents/skills/financial-analysis/scripts'
sys.path.insert(0, str(scripts))
from render import Report
css = (scripts/'report.css').read_text('utf8')
extra = (root/'glossary.css').read_text('utf8')
out = root/'v3'
def read(name):
    return (root/name).read_text('utf8').strip()

def entries(company):
    aliases = {}
    for name in ('industry','finance','additional'):
        if not (root/f'{name}.json').exists():
            continue
        for item in json.loads(read(name+'.json')):
            if item.get('scope') not in (None,{'meta':'advertising','amd':'chips','sofi':'lending'}[company]):
                continue
            for alias in item['aliases']:
                key=escape(alias.casefold())
                if key in aliases and aliases[key]!=item:
                    raise ValueError('Ambiguous alias '+key)
                aliases[key]=item
    return aliases

# Only scan text runs emitted by the known renderer. Never edit attributes,
# nav, links, chart replicas, code, headings, comments or the source index.
def decorate(body,company):
    aliases=entries(company)
    rx=re.compile(r'(?<![\w-])(?:'+'|'.join(map(re.escape,sorted(aliases,key=len,reverse=True)))+r')(?![\w-])',re.I)
    header,body=body.split('<body>')
    parts=re.split('(<[^>]+>)',body)
    stack=[]
    matches={}
    block=0
    for i,p in enumerate(parts):
        if p.startswith('<'):
            tag=p.split()[0].strip('<>/')
            if p.startswith('</'):
                assert stack.pop()==tag
            elif tag!='br':
                stack.append(tag)
                if tag in ('p','li','th','td'):
                    block+=1
            continue
        if set(stack)&{'style','a','code','figure','nav','sup','summary','title','h1','h2','h3','h4','dl'}:
            continue
        for m in rx.finditer(p):
            item=aliases[m[0].casefold()]
            rank=2 if 'details' in stack else 1 if 'table' in stack else 0
            matches.setdefault(item['term'],[]).append((rank,i,m.start(),m.end(),block,item))
    edits={}
    used={}
    terms=[]
    for title in sorted(matches,key=lambda t: (len(matches[t]),matches[t][0][1])):
        hits=matches[title]
        item=hits[0][-1]
        key='def-'+re.sub('[^a-z0-9]+','-',title.lower()).strip('-')
        terms.append((key,item))
        for rank,i,start,end,b,_ in sorted(hits):
            if used.get(b,0)>= (1 if rank==1 else 3):
                continue
            used[b]=used.get(b,0)+1
            label=parts[i][start:end]
            t=escape(title)
            popup='quick-'+key
            fragment=(f'<a class="word-link" href="#{key}">{label}</a>'
                      f'<button class="word" type="button" popovertarget="{popup}" aria-label="{label} — definition">{label}</button>'
                      f'<span class="meaning" id="{popup}" popover="auto" role="dialog" aria-labelledby="{popup}-title" aria-describedby="{popup}-text">'
                      f'<button type="button" popovertarget="{popup}" popovertargetaction="hide" autofocus>Close</button>'
                      f'<strong id="{popup}-title">{t}</strong><span id="{popup}-text">{escape(item["short"])}</span></span>')
            edits.setdefault(i,[]).append((start,end,fragment))
            break
    for i,changes in edits.items():
        for start,end,frag in sorted(changes,reverse=True):
            parts[i]=parts[i][:start]+frag+parts[i][end:]
    return header+'<body>'+''.join(parts),sorted(terms,key=lambda pair:pair[1]['term'].casefold())

def build(core,company,gloss):
    if not gloss:
        return core,Report().render(core,css)
    heading='## Financial glossary'
    doc=Report().render(core+'\n\n'+heading,css+'\n'+extra)
    before,after=doc.split('<h2 id="financial-glossary">Financial glossary</h2>')
    before,terms=decorate(before,company)
    before=before.replace('</header>','<p class="lookup">Select a dotted term for a quick definition or browse the <a href="#financial-glossary">financial glossary</a>.</p></header>')
    md=core.rstrip()+'\n\n'+heading+'\n'
    definitions=[]
    for key,item in terms:
        title=item['term']
        desc=' '.join(filter(None,[item['short'],item.get('detail')]))
        md+=f'\n**{title}.** {desc}\n'
        definitions.append(f'<div class="entry" tabindex="-1" id="{key}"><dt>{escape(title)}</dt><dd>{escape(desc)}</dd></div>')
    letters={}
    for key,item in terms:
        letters.setdefault(item['term'][0].upper(),key)
    jumps=''
    if len(terms)>=30:
        jumps='<div class="letters" role="group" aria-label="Glossary initials">'+''.join(
            f'<a href="#{key}">{letter}</a>' for letter,key in letters.items())+'</div>'
    return md,before+'<h2 id="financial-glossary">Financial glossary</h2>\n'+jumps+'<dl>'+''.join(definitions)+'</dl>'+after

def normal(md):
    return re.sub(r'^> \[!LEARN\] .*\n(?:>.*\n)+\n?', '', md,flags=re.M).replace('**Beginner**','**Normal**',1)

def core_for(name):
    """Apply the reviewed insights to the frozen v2 analysis."""
    b = read('v2/'+name+'-beginner.md').split('## Financial glossary')[0].strip()+'\n'
    b = b.replace('Â·','·')
    notes = read('insights.md').split('\n\n')
    selections={'amd-initial':[0,1,2,4,5],'amd':[3,4,5],'meta':[6,7,8],'sofi':[9,10,11,12]}
    selected=iter(selections[name])
    b,count=re.subn(r'^> \[!LEARN\] .*\n(?:>.*\n)+',lambda _:notes[next(selected)]+'\n',b,flags=re.M)
    assert count==len(selections[name])
    edits=json.loads(read('commentary.json'))
    for old,new in edits.items():
        b=b.replace(old,new)
    return b

if __name__=='__main__':
    out.mkdir(exist_ok=True)
    for name in ('meta','sofi','amd','amd-initial'):
        b=core_for(name)
        for mode in ('beginner','normal'):
            md,html=build(b if mode=='beginner' else normal(b),name.split('-')[0],mode=='beginner')
            for ext,data in [('md',md),('html',html)]:
                (out/f'{name}-{mode}.{ext}').write_text(data,encoding='utf8',newline='\n')
            print(name,mode,len(md),html.count('class="entry"'),html.count('class="word"'))

