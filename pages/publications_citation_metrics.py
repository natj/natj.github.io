"""Citation metrics over time for the papers listed in publications.md.

Paper set: every entry of publications.md that carries an arXiv id or a DOI.
Each citation is dated to the day the citing work first became public:
  ADS     - first arXiv version of the citing paper (arXiv API), else its ADS entry date
  INSPIRE - the citing record's earliest_date
Own papers are dated the same way, so the paper count steps on posting day.

    python3 publications_citation_metrics.py            # plot from publications_citation_metrics.json, fetching it if missing
    python3 publications_citation_metrics.py --refresh  # re-fetch everything (ADS needs $ADS_DEV_KEY)
"""
import os, re, sys, json, time, datetime as dt
import urllib.request, urllib.parse, xml.etree.ElementTree as ET
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = os.path.splitext(os.path.basename(__file__))[0]
CACHE = os.path.join(HERE, f'{NAME}.json')


def get_json(url, headers={}):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60))


def papers_from_page():
    """(arXiv id or None, DOI or None) for every list entry of publications.md that has either."""
    text = open(os.path.join(HERE, 'publications.md')).read()
    out = []
    for item in re.split(r'\n\s*\n', text):
        ax = re.search(r'arxiv\.org/pdf/([\d.]+)', item)
        doi = re.search(r'doi\.org/(\S+?)\)', item)
        if ax or doi:
            out.append((ax and ax.group(1), doi and doi.group(1)))
    return out


def arxiv_dates(ids):
    """First-version posting date (YYYY-MM-DD) of each arXiv id."""
    ids, out = sorted(set(ids)), {}
    for i in range(0, len(ids), 100):
        url = 'http://export.arxiv.org/api/query?' + urllib.parse.urlencode(
            {'id_list': ','.join(ids[i:i + 100]), 'max_results': 100})
        feed = ET.fromstring(urllib.request.urlopen(url, timeout=60).read())
        ns = {'a': 'http://www.w3.org/2005/Atom'}
        for e in feed.findall('a:entry', ns):
            aid = re.sub(r'v\d+$', '', e.find('a:id', ns).text.split('/abs/')[-1])
            out[aid] = e.find('a:published', ns).text[:10]
        time.sleep(3)  # arXiv API etiquette
    return out


def fetch_ads(papers):
    hdr = {'Authorization': 'Bearer ' + os.environ['ADS_DEV_KEY']}
    def q(query, fl, rows=2000, start=0):
        return get_json('https://api.adsabs.harvard.edu/v1/search/query?' + urllib.parse.urlencode(
            {'q': query, 'fl': fl, 'rows': rows, 'start': start}), hdr)['response']
    first_arxiv = lambda d: next((i[6:] for i in d.get('identifier', []) if re.match(r'arXiv:\d', i)), None)
    own, cites = {}, {}  # key -> ADS doc / list of citing docs
    for ax, doi in papers:
        key = ax or doi
        docs = q(f'identifier:"arXiv:{ax}"' if ax else f'doi:"{doi}"', 'bibcode,entry_date,identifier,citation_count')['docs']
        assert len(docs) == 1, (key, docs)
        own[key] = docs[0]
        cites[key], start = [], 0
        while True:
            r = q(f'citations(bibcode:"{docs[0]["bibcode"]}")', 'bibcode,entry_date,identifier', start=start)
            cites[key] += r['docs']; start += len(r['docs'])
            if start >= r['numFound']: break
        if len(cites[key]) != docs[0]['citation_count']:  # ADS's stored count can lag its citation index by a few
            print(f'ADS {key}: {len(cites[key])} dated citations, citation_count says {docs[0]["citation_count"]}')
    ids = [first_arxiv(d) for d in list(own.values()) + [c for cs in cites.values() for c in cs]]
    adates = arxiv_dates(i for i in ids if i)
    date = lambda d: adates.get(first_arxiv(d)) or d['entry_date'][:10]
    return {'papers': {k: date(d) for k, d in own.items()},
            'cites': {k: sorted(date(c) for c in cs) for k, cs in cites.items()}}


def fetch_inspire(papers):
    api = 'https://inspirehep.net/api/literature?'
    def search(query, fields):
        hits, page = [], 1
        while True:
            r = get_json(api + urllib.parse.urlencode({'q': query, 'fields': fields, 'size': 250, 'page': page}))
            hits += r['hits']['hits']; time.sleep(0.4)  # INSPIRE allows 15 requests / 5 s
            if len(hits) >= r['hits']['total']: return [h['metadata'] for h in hits]
            page += 1
    pad = lambda d: (d + '-01-01')[:10] if len(d) == 4 else (d + '-01')[:10]  # year/month-only dates -> first day
    out = {'papers': {}, 'cites': {}}
    for ax, doi in papers:
        # INSPIRE may hold a paper twice (e.g. an arXiv and a journal record): merge all, dedupe citers
        query = ' or '.join(f'{f}:{v}' for f, v in (('arxiv', ax), ('doi', doi)) if v)
        recs = search(query, 'control_number,earliest_date')
        if not recs: continue  # not indexed by INSPIRE
        citers = {c['control_number']: c['earliest_date'] for r in recs
                  for c in search(f'refersto:recid:{r["control_number"]}', 'control_number,earliest_date')}
        out['papers'][ax or doi] = min(pad(r['earliest_date']) for r in recs)
        out['cites'][ax or doi] = sorted(pad(d) for d in citers.values())
    return out


def indices(c):
    """h, i10, i100 of a citation-count vector."""
    c = np.sort(c)[::-1]
    h = int(np.sum(c >= np.arange(1, len(c) + 1)))
    return h, int(np.sum(c >= 10)), int(np.sum(c >= 100))


def timeline(src):
    """Exact step functions: values right after each event date, plus today."""
    keys = list(src['papers'])
    pdate = np.array([np.datetime64(src['papers'][k]) for k in keys])
    cdate = [np.array(src['cites'][k], dtype='datetime64[D]') for k in keys]
    today = np.datetime64(dt.date.today())
    t = np.unique(np.concatenate([pdate, *cdate, [today]]))
    t = t[t >= pdate.min()]  # a citer's first arXiv version can predate the cited paper; it counts from then on
    rows = []
    for ti in t:  # O(events x papers); fine for a few thousand citations
        c = np.array([np.sum(cd <= ti) if pd <= ti else 0 for pd, cd in zip(pdate, cdate)])
        rows.append((np.sum(pdate <= ti), c.sum(), *indices(c)))
    year = 1970 + t.astype('datetime64[D]').astype(float) / 365.2425
    return year, np.array(rows).T  # papers, citations, h, i10, i100


def plot(data):
    # layout in inches, so every panel is exactly golden (width/height = 1.618) at any figure width
    W, L, R, B, T, GAP = 10.0, 0.42, 0.06, 0.40, 0.05, 0.55  # GAP holds the next panel's y labels
    w = (W - L - R - 3 * GAP) / 4
    h = w / ((1 + 5**0.5) / 2)
    H = B + h + T
    fig = plt.figure(1, figsize=(W, H))
    plt.rc('font', family='serif')
    plt.rc('text', usetex=False)
    plt.rc('xtick', top=True, direction='out', labelsize=7)
    plt.rc('ytick', right=True, direction='out', labelsize=7)
    plt.rc('axes', labelsize=8)
    plt.rc('legend', handlelength=4.0)

    nrow_fig, ncol_fig = 1, 4
    gs = plt.GridSpec(nrow_fig, ncol_fig)
    gs.update(wspace=GAP / w)
    axs = [plt.subplot(gs[0, j]) for j in range(ncol_fig)]
    for ax in axs:
        ax.minorticks_on()
    fig.subplots_adjust(left=L / W, bottom=B / H, right=1 - R / W, top=1 - T / H)

    # colour = database in the first three panels; the metrics panel is ADS only, one tab10 colour
    # per metric, starting after the database colours so the two never read as the same thing
    sources = [('ads', 'ADS', 'C0'), ('scholar', 'Google Scholar', 'C1'), ('inspire', 'INSPIRE', 'C2')]
    others = [('$i_{10}$', 3, 'C3'), ('$i_{100}$', 4, 'C4')]
    tmin, ymax = np.inf, np.zeros(4)
    for key, label, col in sources:
        if key not in data: continue
        t, v = timeline(data[key])
        tmin = min(tmin, t[0])
        for ax, row in zip(axs[:3], (0, 1, 2)):
            ax.step(t, v[row], where='post', color=col, lw=1, label=label)
        if key == 'ads':
            for name, row, col in others:
                axs[3].step(t, v[row], where='post', color=col, lw=1, label=name)
            ymax[3] = v[3:].max()
        ymax[:3] = np.maximum(ymax[:3], [v[0].max(), v[1].max(), v[2].max()])

    for ax, lab, ym in zip(axs, ('# papers', '# citations', 'h-index', 'Other metrics'), ymax):
        ax.set_xlabel('Year')
        ax.set_ylabel(lab, labelpad=2)
        ax.set_xlim(np.floor(tmin), t[-1])
        ax.set_ylim(0, ym * 1.02)
        ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(4))
        ax.xaxis.set_minor_locator(matplotlib.ticker.MultipleLocator(1))
    axs[0].legend(frameon=False, fontsize=7, loc='upper left', handlelength=2.0)
    axs[3].legend(frameon=False, fontsize=7, loc='upper left', handlelength=2.0)

    for ext in ('pdf', 'svg'):  # pdf per plotting rules, svg for the web page
        # write to a dot-file (Jekyll ignores those) and rename: a running `jekyll serve`
        # otherwise copies the figure half-written, as an empty file
        tmp = os.path.join(HERE, f'.{NAME}_fig.{ext}')
        fig.savefig(tmp, format=ext)
        os.replace(tmp, os.path.join(HERE, f'{NAME}_fig.{ext}'))


if __name__ == '__main__':
    assert indices(np.array([3, 10, 4, 8, 5, 120])) == (4, 2, 1)  # 5th paper has 4 < 5 citations
    if '--refresh' in sys.argv or not os.path.exists(CACHE):
        papers = papers_from_page()
        data = {'fetched': str(dt.date.today()), 'ads': fetch_ads(papers), 'inspire': fetch_inspire(papers)}
        json.dump(data, open(CACHE, 'w'), indent=1)
    plot(json.load(open(CACHE)))
