from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1];O="https://mzunguway.com";L=["en","fr","sw","ja"];P={"en":"","fr":"/fr","sw":"/sw","ja":"/ja"}
def u(l,r):return O+P[l]+(r if r!="/" else "/")
def main():
 d=sorted(p.parent.name for p in (ROOT/"domains").glob("*/index.html"));b=sorted(p.parent.name for p in (ROOT/"bundles").glob("*/index.html") if p.parent.name!="bundles");routes=["/"]+[f"/domains/{x}/" for x in d]+[f"/bundles/{x}/" for x in b]+["/contact/"];assert len(routes)==22
 for r in routes:
  for l in L:
   rel=(P[l].lstrip("/")+r).lstrip("/");p=ROOT/(rel+("index.html" if rel.endswith("/") else "/index.html"));p=ROOT/"index.html" if r=="/" and l=="en" else ROOT/l/"index.html" if r=="/" else p;s=p.read_text();assert re.search(fr'<html\s+lang="{l}"',s);assert re.findall(r'<link rel="canonical" href="([^"]+)">',s)==[u(l,r)];a=re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">',s);assert [x for x,_ in a]==["en","fr","sw","ja","x-default"];assert a[-1][1]==u("en",r);[json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S)]
 ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
 entries=ET.parse(ROOT/"sitemap.xml").getroot().findall("s:url",ns)
 urls=[e.find("s:loc",ns).text for e in entries]
 assert len(urls)==len(set(urls)), "Duplicate sitemap URLs"
 core={u(l,r) for r in routes for l in L}
 assert core <= set(urls), "Missing localized domain, bundle or contact URLs"
 for url in urls:
  parsed=urlsplit(url);assert parsed.netloc=="mzunguway.com"
  rel=parsed.path.lstrip("/");p=ROOT/(rel+"index.html" if rel.endswith("/") or not rel else rel)
  assert p.is_file(), f"Sitemap target missing: {url}"
  assert re.findall(r'<link rel="canonical" href="([^\"]+)">',p.read_text())==[url], f"Sitemap target is not canonical: {url}"
 print(f"SEO locale validation passed: {len(core)} core locale routes and {len(urls)} canonical sitemap URLs.")
if __name__=="__main__":main()
