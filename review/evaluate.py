"""Offline checks on checkpoint two. Run after prototype.py."""
from prototype import *
from calculate import calculate_batch
from collections import Counter
from decimal import Decimal as D

# Use source precision rather than subtracting rounded display percentages.
def margin_change(now,then):
    return round(100*(D(now[0])/now[1]-D(then[0])/then[1]),2)
assert margin_change((23365,48385),(16384,40111))==D('7.44')
assert margin_change((871,7658),(342,6168))==D('5.83')
assert round(D(1550)*100/48385,2)==D('3.20')
assert D(193)/100==D('1.93')
assert round(D('271.443')*100/D('284.560'))==95

term_bank={}
for f in ['finance','additional','industry']:
    for item in json.loads(read(f+'.json')):
        assert item['source'].startswith('https://') and item['term'] not in term_bank and item['short']
        term_bank[item['term']]=item
print(len(term_bank),'source records')
for stem in ('business','annual','amd','meta','sofi'):
    results=calculate_batch(json.loads(read(stem+'-calc.json')))
    assert all(r['value'] is not None for r in results.values())
    print(stem,len(results))
    if stem=='annual':
        assert results['FY24_CFO_reconciled']['value']=='3041'
for name,must in [('amd-initial',['Fabless chip designer','ROCm','Average selling price (ASP)','Diluted earnings per share (EPS)']),('amd',['Gross margin','Operating leverage','Stock-based compensation (SBC)']),('meta',['Depreciation','Free cash flow (FCF)','Average price per ad']),('sofi',['Deferred tax asset (DTA)','Net interest margin (NIM)','Loan originations','Fair value'])]:
    co=name.split('-')[0]
    b=core_for(name)
    n=normal(b)
    def check(mode,md,h):
        assert md==(out/f'{name}-{mode}.md').read_text('utf8')
        assert h==(out/f'{name}-{mode}.html').read_text('utf8')
        assert '<script' not in h and 'Chart omitted' not in h
    bm,bh=build(b,co,True)
    nm,nh=build(n,co,False)
    check('beginner',bm,bh)
    check('normal',nm,nh)
    previous=read('v2/'+name+'-normal.md')
    for pattern in (r'^\|.*$',r'^<!--.*$',r'\]\(https:.*?\)',r'^## .*'):
        assert re.findall(pattern,previous,re.M)==re.findall(pattern,nm,re.M),name
    prompts=r'\b(?:you|your|yourself|quiz|exercise|homework)\b|(?:^|[.!?] |^> |^- |\*\* )(?:Check|Compare|Calculate|Find|Open|Locate|Rebuild|Reconstruct|Trace|Divide|Multiply|Start|Try|Look|Revisit|Track|Watch|Subtract|Ask|Verify|Use|Follow|Test|Add|Deduct)\b'
    assert not re.search(prompts,bm,re.M),name
    lessons=re.findall(r'^> \[!LEARN\] .*\n(?:>.*\n)+',bm,re.M)
    assert len(lessons)=={'amd-initial':5,'amd':3,'meta':3,'sofi':4}[name]
    assert all('?' not in note and len(note.split())>35 for note in lessons)
    if co=='meta':assert '3.20 percentage points' in nm and '$3.20' in bm
    assert 'Financial glossary' not in nm+nh and '[!LEARN]' not in nm and 'class="meaning"' not in nh
    assert normal(bm.split('## Financial glossary')[0]).strip()==nm.strip()
    assert bh.split('<section class="references"')[1]==nh.split('<section class="references"')[1]
    assert re.findall(r'<sup.*?</sup>',bh)==re.findall(r'<sup.*?</sup>',nh)
    assert bh.count('<figure')==nh.count('<figure') and bh.count('class="flow"')==nh.count('class="flow"')
    titles=[unescape(x) for x in re.findall('<dt>(.*?)</dt>',bh.split('id="financial-glossary">')[1])]
    assert titles==sorted(set(titles),key=str.casefold) and set(must)<=set(titles)
    assert all(term_bank[k]['short'] in bm for k in titles)
    assert not any('EBITDA' in k for k in titles)
    assert ('Net interest margin (NIM)' in titles)==(co=='sofi')
    if co=='sofi':assert 'Restructuring charge' not in titles and '65% to 58%' in nm
    opt,h=build(n,co,True)
    assert 'Financial glossary' in opt and '[!LEARN]' not in opt and 'class="word"' in h
    def count(s):return len(re.findall(r'\b\w+(?:[.,]\d+)*\b',re.sub(r'<!--.*?-->|\]\(https:.*?\)','',s)))
    print(name,len(titles),bh.count('class="word"'),count(bm),count(nm),count(nm.split('## Financial performance')[0]),round(len(bm)/4),round(len(nm)/4))
sample,html=build('# Sample\n\nFCF and free cash flow. SBC and stock-based compensation. EBITDA. Non-GAAP.', 'amd',True)
assert html.count('class="word"')==3 and html.count('class="entry"')==4
assert 'Generally accepted accounting principles' not in sample
