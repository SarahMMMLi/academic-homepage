"""Read-only static site checks. Usage: python3 qa-site.py [site_directory]."""
import ctypes as ct
from ctypes.util import find_library
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re, shutil, subprocess, sys

DEFAULT = str(Path(__file__).resolve().parents[1])
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
errors = []
warnings = []

def require(ok, message):
    if not ok:
        errors.append(message)

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.stack = []
        self.refs = []
        self.scripts = []
        self.papers = []
        self.topics = set()
        self.counts = Counter()
        self.by_paper = defaultdict(set)
        self.paper_text = defaultdict(list)
        self.assets = set()
        self.script = None

    def handle_starttag(self, tag, attrs):
        a = {k:v or '' for k,v in attrs}
        ident = a.get('id', '')
        classes = a.get('class', '').split()
        if 'id' in a:
            self.ids[ident] += 1
        paper = self.stack[-1][1] if self.stack else None
        group = self.stack[-1][2] if self.stack else None
        if tag == 'article' and 'paper' in classes:
            paper = ident
            self.papers.append(paper)
            if a.get('data-topic'):
                self.topics.add(a['data-topic'])
        group_id = re.fullmatch(r'(talk|poster)-[0-9]+', ident)
        if group_id:
            group = group_id[1]
        elif ident in ('talk-list', 'poster-list'):
            group = ident.split('-')[0]
        elif ident in ('talks', 'posters'):
            group = ident[:-1]
        if tag == 'li' and group:
            self.counts[group] += 1
        if 'focus-area' in classes:
            self.counts['focus'] += 1
        if tag == 'img' and 'alt' not in a:
            warnings.append('Missing alt at line %d' % self.getpos()[0])
        if tag not in VOID:
            self.stack.append((tag, paper, group))
        for key in ('aria-controls', 'aria-labelledby', 'aria-describedby'):
            for name in a.get(key,'').split():
                self.refs.append(('',name,self.getpos()[0],tag,key,False))
        self.css_urls(a.get('style',''))
        if tag == 'script' and a.get('type','').lower() in ('','text/javascript','application/javascript','module'):
            if 'src' not in a:
                self.script = [self.getpos()[0], '', a.get('type') == 'module']
                self.scripts.append(self.script)
        for key in ('href','src','poster','data-src','data-href','data-full','srcset'):
            if key not in a:
                continue
            urls = [a[key]]
            if key == 'srcset' and 'data:' not in a[key]:
                urls = [s.strip().split()[0] for s in a[key].split(',') if s.strip()]
            for url in urls:
                target = urlsplit(url.strip())
                if target.scheme or target.netloc:
                    if target.scheme in ('file','javascript'):
                        errors.append('Unsafe link ' + url[:120])
                    continue
                path = unquote(target.path)
                self.refs.append((path, unquote(target.fragment), self.getpos()[0], tag, key, a.get('type') == 'module'))
                item = (tag, key, Path(path).as_posix())
                self.assets.add(item)
                if paper:
                    self.by_paper[paper].add(item)

    def handle_endtag(self, tag):
        if tag == 'script':
            self.script = None
        for n in reversed(range(len(self.stack))):
            if self.stack[n][0] == tag:
                del self.stack[n:]
                break

    def handle_data(self, data):
        if self.script is not None:
            self.script[1] += data
        if self.stack and self.stack[-1][0] == 'style':
            self.css_urls(data)
        if self.stack and self.stack[-1][1]:
            self.paper_text[self.stack[-1][1]].append(data)

    def css_urls(self, css):
        for match in re.finditer(r"""url\(\s*["']?([^"')]+)["']?\s*\)""", css, re.I):
            target = urlsplit(match[1].strip())
            if not (target.scheme or target.netloc):
                line = self.getpos()[0] + css.count('\n',0,match.start())
                self.refs.append((unquote(target.path),unquote(target.fragment),line,'style','url',False))

def check_js(scripts):
    if not scripts:
        print('No local JavaScript found')
        return
    node = shutil.which('node') or shutil.which('nodejs')
    if node:
        for name, code, module in scripts:
            args = [node, '--check'] + (['--input-type=module'] if module else []) + ['-']
            result = subprocess.run(args, input=code, text=True, capture_output=True)
            require(result.returncode == 0, 'JS syntax '+str(name)+' '+result.stderr[:600])
        print('JS syntax checked with node --check:', len(scripts))
        return
    lib = find_library('JavaScriptCore')
    if not lib:
        warnings.append('No local JS syntax checker available')
        return
    js = ct.CDLL(lib)
    ptr = ct.c_void_p
    def function(name, result, *args):
        f = getattr(js, name)
        f.restype, f.argtypes = result, args
        return f
    create = function('JSStringCreateWithUTF8CString', ptr, ct.c_char_p)
    release = function('JSStringRelease', None, ptr)
    syntax = function('JSCheckScriptSyntax', ct.c_bool, ptr, ptr, ptr, ct.c_int, ptr)
    ctx = function('JSGlobalContextCreate', ptr, ptr)(None)
    checked = 0
    try:
        for name, code, module in scripts:
            if module:
                warnings.append('Module syntax unsupported by JSCheckScriptSyntax: '+str(name))
                continue
            source = create(code.encode())
            try:
                require(syntax(ctx, source, None, 1, None), 'JS syntax error in '+str(name))
                checked += 1
            finally:
                release(source)
    finally:
        function('JSGlobalContextRelease', None, ptr)(ctx)
    print('JS syntax checked with JavaScriptCore:', checked)

def run(root):
    index = root / 'index.html'
    if not index.is_file():
        sys.exit('Build missing: '+str(index))
    html = index.read_text(encoding='utf-8')
    page = Document()
    page.feed(html)
    page.close()
    require('@@' not in html, 'Unresolved placeholder @@')
    require('/Users/' not in html and '/tmp/' not in html, 'Local filesystem path leaked')
    require('' not in page.ids, 'Empty HTML id')
    for key, count in page.ids.items():
        require(count == 1, 'Duplicate id #'+key)
    expected = ['paper-'+str(i) for i in range(1,13)]
    require(sorted(page.papers) == sorted(expected), 'Expected 12 article.paper IDs, found '+str(page.papers))
    import json
    from html import escape
    from xml.etree import ElementTree
    about = json.loads((root/'data/about.json').read_text(encoding="utf-8"))
    bio = html.partition('<section id="about"')[2].partition('<section id="research"')[0]
    require(bool(bio) and 'id="about-title"' in bio, 'About must precede Research')
    require('<p class="lead">' in bio and 'Quantum Circuit Zoo' in bio, 'Missing research introduction or Zoo')
    nav = html.partition('<nav aria-label="Main">')[2].partition('</nav>')[0]
    require('Beyond Research' in nav and 'href="https://sarahmengli.com/"' in nav, 'Missing Beyond Research link')
    require(len(about['profiles']) == 7, 'Expected seven profile links')
    guide = (root/'README.md').read_text(encoding='utf-8')
    for key,label,href in about['profiles']:
        require(('href="'+escape(href)+'"') in bio, 'Missing profile link '+key)
        require(('href="'+escape(href)+'"') in guide, 'Missing GitHub profile link '+key)
        icon = root/'assets/icons'/(key+'.svg')
        require(ElementTree.parse(icon).getroot().tag.endswith('svg'), 'Invalid icon '+key)
    require(bio.count('<svg ')==7, 'Missing inline icons')
    print('About section and seven profile icons verified')
    for ident in ('paper-query','filter-status','clear-query','reset-papers','no-papers'):
        require(page.ids[ident]==1, 'Search control missing #'+ident)
    require((root/'tools/paper-search.js').read_text(encoding="utf-8") in html, 'Rebuild to refresh paper search')
    require(html.count('class="resource-hits"') == len(page.papers), 'Missing paper resource slots')
    for item in json.loads((root/'data/papers.json').read_text(encoding="utf-8")):
        ident = 'paper-'+str(item['id'])
        start, _, body = html.partition('id="'+ident+'"')
        require(escape(item.get('author_names','')) in start.rpartition('<article ')[2], 'Search author names out of date for '+ident)
        article = body.partition('</article>')[0]
        citation = guide.partition(f"**[{item['id']}] ")[2].partition('\n\n')[0]
        for href in [item['source']] + [link['href'] for link in item['links']]:
            require(article.count('href="'+escape(href)+'"') == 1, 'Missing or duplicate link in '+ident+' '+href)
            if href.startswith('https://'):
                require(']('+href+')' in citation, 'Missing resource in GitHub guide for '+ident+' '+href)
    zoo = json.loads((root/'data/zoo.json').read_text(encoding="utf-8"))
    require('href="'+escape(zoo[0]['href'])+'"' in bio, 'Missing Zoo link in About')
    for entry in zoo:
        href = entry['href']
        require(']('+href+')' in guide, 'Missing Zoo resource in GitHub guide '+href)
    research = html.partition('<section id="research"')[2].partition('<section id="papers"')[0]
    require('Research resources' not in research and 'id="zoo"' not in research, 'Unexpected resource blocks below Research')
    print('Paper search, per-paper resources and Zoo links in About and the GitHub guide verified')
    focus = html.partition('<div class="focus-list">')[2].partition('<section class="area"')[0]
    areas = ['circuits', 'nisq', 'qec', 'ftqc']
    require(page.counts['focus'] == len(areas), 'Expected four research directions')
    require('assets/cover.' not in html + guide, 'Unexpected cover illustration')
    require(re.findall(r'<h3><a href="#([^"]+)">', focus) == areas, 'Research focus order')
    require(re.findall(r'<section class="area" id="([^"]+)">', research) == areas, 'Research section order')
    require(re.findall(r'<button data-filter="([^"]+)"', html) == ['all', *areas], 'Paper filter order')
    topics = len(page.topics)
    require(page.topics == set(areas), 'Unexpected topics: '+str(page.topics))
    assigned = {int(num):topic for topic,num in re.findall(r'<article class="paper" data-topic="([^"]+)"[^>]* id="paper-([0-9]+)"', html)}
    require({n for n,t in assigned.items() if t == 'nisq'} == {4,10,12}, 'Unexpected NISQ papers')
    for area in areas:
        row = focus.partition('href="#'+area+'"')[2].partition('</section>')[0]
        link = re.search(r'class="overview" href="#paper-([0-9]+)">[^<]+</a>', row)
        require(link and assigned.get(int(link[1])) == area, 'Missing or misplaced overview link for '+area)
        section = research.partition('<section class="area" id="'+area+'">')[2].partition('</section>')[0]
        pubs = {int(n) for ids in re.findall(r'data-pubs="([^"]+)"', section) for n in ids.split()}
        require(pubs == {n for n,t in assigned.items() if t == area}, 'Research and Papers disagree for '+area)
    for label, count in [('talk',54), ('poster',8)]:
        require(page.counts[label] == count, 'Expected %d %s appearances, found %d' % (count,label,page.counts[label]))
    scripts = list(page.scripts)
    docs = {index:page}
    for path, anchor, line, tag, key, module in page.refs:
        target = (root/path.lstrip('/')).resolve() if path else index
        if not target.is_relative_to(root):
            errors.append('Path outside site at line %d: %s' % (line,path))
            continue
        if target.is_dir():
            target /= 'index.html'
        if not target.is_file() or not target.stat().st_size:
            errors.append('Missing or empty file at line %d: %s' % (line,path))
            continue
        if tag == 'script' and key == 'src':
            scripts.append((path, target.read_text(encoding='utf-8'), module))
        if anchor and target.suffix.lower() in ('.html','.htm'):
            if target not in docs:
                other = Document()
                other.feed(target.read_text(encoding='utf-8'))
                other.close()
                docs[target] = other
            require(anchor in docs[target].ids, 'Broken anchor at line %d: %s#%s' % (line,path,anchor))
    print('Articles',len(page.papers),'topics',topics,'talks',page.counts['talk'],'posters',page.counts['poster'],
          'local references',len(page.refs),'fragments',sum(bool(r[1]) for r in page.refs))
    pdfinfo = shutil.which('pdfinfo')
    if not pdfinfo:
        warnings.append('pdfinfo unavailable, PDF page counts unchecked')
    def file_check(path):
        file = root/path
        if not file.is_file():
            errors.append('Missing '+path)
            return
        with file.open('rb') as f:
            data = f.read(16)
        if path.endswith('.png'):
            require(data.startswith(b'\x89PNG\r\n\x1a\n'), 'Invalid PNG '+path)
        elif path.endswith('.webp'):
            require(data[:4] == b'RIFF' and data[8:12] == b'WEBP', 'Invalid WebP '+path)
        else:
            require(data.startswith(b'%PDF-'), 'Invalid PDF '+path)
            if pdfinfo:
                result = subprocess.run([pdfinfo,str(file)],capture_output=True,text=True)
                m = re.search(r'^Pages:\s+(\d+)',result.stdout,re.M)
                pages = int(m[1]) if m else None
                if path.endswith('Research-in-Pictures.pdf'):
                    print('Combined PDF pages:',pages)
                    require(pages and pages >= 12, 'Combined PDF has fewer than 12 pages or is unreadable')
                else:
                    require(pages == 1, 'Expected one page in '+path+', found '+str(pages))
    for i, paper in enumerate(expected, 1):
        if '?' not in ''.join(page.paper_text[paper]):
            warnings.append(paper+' has no visible story question')
        art = f'assets/originals/{i:02}.png'
        preview = f'assets/preview/{i:02}.webp'
        pdf = f'illustrated/{i:02}.pdf'
        refs = page.by_paper[paper]
        for name in (art,preview,pdf):
            file_check(name)
        for name in (art,pdf):
            require(('a','href',name) in refs, paper+' missing link to '+name)
        require(any(tag in ('img','source') and path == preview for tag, key, path in refs), paper+' missing image '+preview)
    combined = 'illustrated/Research-in-Pictures.pdf'
    file_check(combined)
    intro = html.partition('<section id="papers"')[2].partition('</header>')[0]
    require('href="'+combined+'"' in intro, 'Missing illustrated collection in Papers')
    check_js(scripts)
    for message in warnings:
        print('WARN',message)
    for message in errors:
        print('FAIL',message)
    if errors:
        sys.exit('%d checks failed' % len(errors))
    print('PASS: all static checks passed, %d warnings.' % len(warnings))

if __name__ == '__main__':
    run(Path(sys.argv[1] if len(sys.argv)>1 else DEFAULT).resolve())
