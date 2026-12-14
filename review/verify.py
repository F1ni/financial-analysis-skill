"""Offline checks for these three review pairs only. Never strip arbitrary legacy lessons."""
from pathlib import Path
import sys, re, json
here = Path(__file__).resolve().parent
scripts = here.parent / '.agents/skills/financial-analysis/scripts'
sys.path.insert(0, str(scripts))
from calculate import calculate_batch
from render import Report, render_chart
css = (scripts/'report.css').read_text('utf8')
example = here.parent/'examples'
assert [x['value'] for x in calculate_batch(json.loads((example/'calculations.json').read_text())).values()] == ['25','4',None]
baseline = Report().render((example/'synthetic-earnings.md').read_text('utf8'),css)
assert all(x in baseline for x in ['class="lesson"', 'class="overview"', 'class="bar-chart"', 'cannot establish'])
for kind in ['bar','line','stacked','donut','waterfall']:
    config = dict(type=kind,title='Synthetic',unit='USD',column='Q')
    t = [['row','Q'],['a','1'],['b','2'],['c','3']]
    assert '<figure' in render_chart(config,t)
    t[2][1]='—'
    result = render_chart(config,t)
    assert ('Unavailable' in result if kind in ['bar','line'] else result=='')
for co,key,answer,marker in [('meta','fcf','-2370','lease principal'),('amd','bridge','2026','Data Center'),('sofi','adjusted_net_income','61.030','charge-off')]:
    batch = calculate_batch(json.loads((here/f'{co}-calc.json').read_text()))
    assert all(r['value'] is not None for r in batch.values()) and batch[key]['value']==answer
    b = (here/f'{co}-beginner.md').read_text('utf8')
    lessons = re.findall(r'^> \[!LEARN\] (.+)$',b,re.M)
    assert len(set(lessons))==len(lessons)>=2
    n = re.sub(r'^> \[!LEARN\] .*\n(?:>.*\n)+\n?', '', b,flags=re.M).replace('**Beginner**','**Normal**',1)
    assert '[!LEARN]' not in n and marker in n and 'verified' in n
    assert re.findall('^## (.*)$',n,re.M)==['Business overview','Financial performance','Worked examples','Guidance and expectations','Scenarios','Signals to monitor']
    assert len(n.split('## Worked examples')[1].split('## Guidance')[0])>400
    def verify(path,expected):
        if '--materialize' in sys.argv and not path.exists():
            with path.open('x',encoding='utf8',newline='\n') as f:
                f.write(expected)
        assert path.read_text('utf8')==expected,path
    verify(here/f'{co}-normal.md',n)
    outputs=[]
    for mode,md in [('beginner',b),('normal',n)]:
        html=Report().render(md,css)
        verify(here/f'{co}-{mode}.html',html)
        assert html.count('<figure')==2 and html.count('class="flow"')==2
        assert 'Chart omitted' not in html and 'class="overview"' in html
        outputs.append(re.sub(r'<details .*?</details>\s*','',html,flags=re.S).replace('>Beginner<','>Normal<'))
        visible=re.sub(r'<!--.*?-->|\]\(https:.*?\)','',md)
        print(co,mode,len(re.findall(r'\b\w+(?:[.,]\d+)*\b',visible)),round(len(md)/4),html.count('<details'),len(batch))
    assert outputs[0]==outputs[1],co
