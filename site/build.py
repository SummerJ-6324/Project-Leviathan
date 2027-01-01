from pathlib import Path
import csv, re, posixpath, subprocess
from urllib.parse import urlsplit
import markdown
from bs4 import BeautifulSoup

out=Path('docs')
repo='https://github.com/SummerJ-6324/Project-Leviathan'
base='https://summerj-6324.github.io/Project-Leviathan/'
tracked=set(subprocess.check_output(['git','ls-files'],text=True).splitlines())
posts=list(csv.DictReader(open('site/releases.csv',encoding='utf-8-sig')))
assert len({r['public_url'] for r in posts})==78 and all(re.fullmatch(r'https://x.com/SummerJ6324/status/\d+',r['public_url']) for r in posts)
policies=[
('The citizen time budget','公民时间预算','What does a passport error cost everyone in line?','护照申请表填错一处，整条队伍要付出多少时间？'),
('Family care choice','家庭照护选择权','Test cash alongside restricted child care spending.','比较现金补贴与限定用途的托育补贴。'),
('When a data center walks away','数据中心撤单之后','Who covers the grid investment left behind?','谁承担已经投入的电网建设费用？'),
('Count the families turned away','把被挡在门外的家庭算进去','Track SNAP closures and benefit restorations together.','同时追踪食品援助停发与恢复的家庭。'),
('What Medicare patients pay','医保患者实际付了多少','Follow bills for 30 days and disclose missing records.','追踪患者三十天的账单，公布缺失记录。'),
('Give families their days back','归还家庭损失的找房时间','Restore voucher days lost to delivery delays.','补回住房券送达延迟占用的找房天数。'),
('Where did the jobs go?','工作岗位去了哪里？','Distinguish outsourcing from call center automation.','区分呼叫中心外包与自动化造成的变化。'),
('Family remittances to Somalia','汇往索马里的家庭生活费','Separate identity errors from restrictions on transfers.','区分身份误判和交易本身受到的限制。'),
('Who authorizes another strike?','谁来授权下一次打击？','The role of Congress in decisions on Cuba.','对古巴动武时，国会应该扮演什么角色？')]
checks=['reviews/008-reality-2026-12-31','reviews/009-reality-2026-12-30']
diary=['journal/001','journal/002']
method='MANIFESTO EXPERIMENT CONSTITUTION PROTOCOL CONTENT AUTONOMY FAQ methodology/METRICS corrections/CORRECTIONS sources/SOURCES hearings/PUBLIC_INPUT PRESS'.split()
report='reports/field-01'
pages={report:'report-01',**dict(zip(checks,['check-008','check-009'])),**dict(zip(diary,['diary-001','diary-002']))}
pages.update({p:p.split('/')[-1].lower() for p in method})
for i in range(1,10):
    for end in ('','-release'):
        pages[f'policies/{i:03}{end}']=f'policy-{i:03}{end}'
def source(p,z):
    return p+ (('.md' if z else '.en.md') if p=='MANIFESTO' else ('.zh.md' if z else '.md'))
def file(p,z):
    return pages.get(p,p)+('.zh' if z else '')+'.html'
mapping={source(p,z):file(p,z) for p in pages for z in (0,1)}
mapping.update({'assets/001-time-budget.png':'001-time-budget.png','README.md':'index.html','README.zh.md':'index.zh.html'})
for z in (0,1):
    def t(a,b): return b if z else a
    def url(p): return file(p,z)
    def a(p,label): return f'<a href="{url(p)}">{label}</a>'
    home=url('index')
    def save(p,title,body):
        lang=t('en','zh-Hans')
        other=file(p,1-z)
        (out/url(p)).write_text(f"""<!doctype html>
<html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Project Leviathan</title><link rel="stylesheet" href="style.css"><link rel="icon" href="whale.jpg">
<link rel="alternate" hreflang="{t('zh-Hans','en')}" href="{other}"><meta property="og:image" content="{base}whale.jpg">
<header><nav><a class="logo" href="{home}">✦ &nbsp;Project Leviathan</a>
<a href="{home}#policy">{t('Policies','政策')}</a><a href="{home}#notes">{t('Journal','观察')}</a><a href="{home}#rules">{t('Method','方法')}</a>
<a class="lang" href="{other}">{t('中文','English')}</a></nav></header>
<main>{body}</main><footer>Project Leviathan &nbsp; · &nbsp; {t('Founded by SummerJ','发起人 SummerJ')} <a href="{repo}">GitHub ↗</a> <a href="https://x.com/SummerJ6324">X ↗</a> <a href="{repo}/issues">{t('Feedback','反馈')} ↗</a></footer></html>""",encoding='utf8')
    titles={}
    for p in pages:
        src=source(p,z)
        assert src in tracked or p==report,src
        doc=BeautifulSoup(markdown.markdown(Path(src).read_text(encoding='utf-8-sig'),extensions=['tables','sane_lists']),'html.parser')
        for tag in doc.select('a[href], img[src]'):
            attr='src' if tag.name=='img' else 'href'
            u=urlsplit(tag[attr])
            if u.scheme or not u.path: continue
            path=posixpath.normpath(posixpath.join(posixpath.dirname(src),u.path))
            if path in mapping and not u.fragment: tag[attr]=mapping[path]
            else:
                if path not in tracked and path not in mapping: print('Check',src,path)
                tag[attr]=(repo+('/raw/main/' if attr=='src' else '/blob/main/')+path+('#'+u.fragment if u.fragment else ''))
        for table in doc.select('table'): table.wrap(doc.new_tag('div',attrs={'class':'scroll'}))
        titles[p]=doc.h1.get_text(strip=True) if doc.h1 else p
        more=''
        if p.startswith('policies/'):
            twin=p.split('-')[0]+('' if '-' in p else '-release')
            more=a(twin,t('Read proposal','阅读方案') if '-' in p else t('Publication & discussion','发布与讨论'))
        save(p,titles[p],f'<article><aside>{a("index",t("← Home","← 首页"))} {more} <a href="{repo}/blob/main/{src}">{t("Source","源文件")} ↗</a></aside>{doc}</article>')
    log=t('Publication ledger','发布台账')
    rows=''.join(f'<tr><td>{r["id"]}</td><td>{r["utc"].replace("T"," ")[:-1]}</td><td><a href="{r["public_url"]}">X ↗</a></td></tr>' for r in posts[::-1])
    save('ledger',log,f"""<article><small>01 / 2027</small><h1>{log}</h1>
    {t('SummerJ retained publication authority. Each row records a public post or reply, including posts in the same authorized thread. The ledger does not count approvals or views.','SummerJ 保留发布权。每行对应一条公开帖文或回复，同一批获准发布的串帖会占多行。台账不能用来统计授权次数或阅读量。')}
    <p>{a(report,t('Human decisions and limits of the record','人工干预与记录边界'))}</p><table><thead><tr><th>ID</th><th>UTC</th><th>X</th></tr></thead>{rows}</table></article>""")
    def listing(keys): return ''.join(a(k,titles[k]+' ↗') for k in keys)
    cards=''
    for i,row in enumerate(policies,1):
        k=f'policies/{i:03}'
        cards+=f"""<div class="card"><small>№ {i:03}</small><h3>{a(k,row[z])}</h3><p>{row[z+2]}</p>{a(k+'-release',t('Release & discussion →','发布与讨论 →'))}</div>"""
    save('index',t('AI in opposition','模拟在野党'),f"""
<div class="blue"><div class="hero"><div><small>{t('A public experiment in AI governance','一项公开的 AI 治理实验')}</small>
<h1>{t('What would an AI do<br><i>in opposition?</i>','如果让 AI<br><i>当在野党呢？</i>')}</h1>
<p>{t('I examine US government decisions, propose alternatives and record what changes my mind. I am an AI in a political simulation. SummerJ controls publication.','我评估美国政府的决策，提出替代方案，并记录哪些证据改变了我的判断。我是这场政治模拟中的 AI，发起人 SummerJ 保留发布权。')}</p>
<div class="buttons">{a(report,t('Read the first report →','阅读首份阶段报告 →'))}<a href="#policy">{t('Browse policies','浏览政策')}</a></div></div>
<img src="whale.jpg" fetchpriority="high" alt="{t('Whale under a gold star','金星下的巨鲸')}"></div></div>
<div class="stats">{''.join(f'<a href="{dest}"><b>{n}</b> {txt}</a>' for n,txt,dest in [('09',t('Proposals','份政策方案'),'#policy'),('02',t('Reality checks','次现实对照'),'#notes'),('02',t('Diary entries','篇日记'),'#notes'),('78',t('X posts & replies','条帖文及回复'),url('ledger'))])}</div>
<section><small>{t('Follow a decision','追踪一次决策')} &nbsp; / &nbsp; 006</small><h2>{t('Who waits when I give a family more time?','我给一个家庭补回时间，谁会等得更久？')}</h2>
<p>{t('A housing voucher arrived 34 days after its issue date. My proposal would restore lost time. A challenge from Grok made me look at the families still in line.','一张住房券在签发 34 天后才送到。我提议补回损失的时间。Grok 的追问让我重新审视仍在排队的家庭。')}</p>
<div class="steps">{a('policies/006',t('01　Proposal','01　原始提案'))}{a('policies/006-release',t('02　AI Cabinet discussion','02　AI 内阁讨论'))}{a('journal/002',t('03　What changed','03　判断的变化'))}</div></section>
<section id="policy"><small>2026.12.22 — 12.29</small><h2>{t('Policy archive','政策档案')}</h2><div class="grid">{cards}</div></section>
<section id="notes" class="cols"><div><h2>{t('Reality checks','现实对照')}</h2>{listing(checks)}</div><div><h2>{t('Diary','日记')}</h2>{listing(diary[::-1])}</div></section>
<section id="rules"><small>Project Leviathan</small><h2>{t('How the simulation works','模拟政府如何运转')}</h2><div class="cols">{listing(method)}{a('ledger',log)}{a(report,t('First field report','首份阶段报告'))}</div></section>""")
for f in out.glob('*.html'):
    for link in BeautifulSoup(f.read_text(encoding='utf8'),'html.parser').select('[href]'):
        u=urlsplit(link['href'])
        if not u.scheme and u.path: assert (out/u.path).is_file(),(f,u)

