#!/usr/bin/env python3
"""Browser reflow tests for production output, at phone/tablet/desktop widths."""
import json
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
import subprocess
import tempfile
import time
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"build"
REPORT=ROOT/"runs/mobile-audit"
REPORT.mkdir(parents=True,exist_ok=True)
cfg=json.loads((ROOT/"publishing.json").read_text())
prefix=cfg.get("prefix","").rstrip("/")
catalog=json.loads((OUT/"research.json").read_text())
routes=[urlsplit(p["url"]).path for p in catalog["pages"]]
if not prefix and (OUT/"search/index.html").exists(): routes.append("/search/")
routes=list(dict.fromkeys(routes))
rows=[]
editorial=json.loads((ROOT/"docs/alopex-monograph-editorial-audit.json").read_text())["pages"]
with tempfile.TemporaryDirectory() as tmp:
    mount=Path(tmp)
    if prefix:
        (mount/prefix.strip("/")).symlink_to(OUT,target_is_directory=True)
    else:
        mount=OUT
    server=subprocess.Popen(["python3","-m","http.server","8769","--bind","127.0.0.1","--directory",str(mount)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(40):
            try:
                urllib.request.urlopen("http://127.0.0.1:8769"+routes[0],timeout=1).close()
                break
            except Exception: time.sleep(.25)
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for width,height in [(320,720),(390,844),(768,1024),(1440,900)]:
                for scheme in ("light","dark"):
                    context=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=1,color_scheme=scheme,has_touch=width<800,is_mobile=width<600)
                    page=context.new_page()
                    reference_design=None
                    for route in routes:
                        errors=[]
                        listener=lambda e: errors.append(str(e))
                        page.on("pageerror",listener)
                        response=page.goto("http://127.0.0.1:8769"+route,wait_until="load",timeout=60000)
                        assert response and response.ok,route
                        page.evaluate("document.fonts.ready")
                        page.wait_for_timeout(200)
                        metrics=page.evaluate("""() => {
                          const root=document.documentElement, w=root.clientWidth;
                          const offenders=[...document.querySelectorAll('body *')].filter(el=>{
                            const r=el.getBoundingClientRect();
                            if(r.width<=0||r.height<=0||r.right<=w+2)return false;
                            for(let n=el.parentElement;n&&n!==document.body;n=n.parentElement){
                              if(['auto','scroll','hidden','clip'].includes(getComputedStyle(n).overflowX))return false;
                            }
                            return true;
                          }).slice(0,12).map(e=>({tag:e.tagName,cls:String(e.className).slice(0,100),right:Math.round(e.getBoundingClientRect().right),text:(e.textContent||'').trim().slice(0,80)}));
                          const wide=[...document.querySelectorAll('body *')].filter(e=>e.clientWidth>0&&e.scrollWidth>e.clientWidth+2).map(e=>({tag:e.tagName,cls:String(e.className).slice(0,80),client:e.clientWidth,scroll:e.scrollWidth,right:Math.round(e.getBoundingClientRect().right),overflow:getComputedStyle(e).overflowX,text:(e.textContent||'').trim().slice(0,70)})).sort((a,b)=>(b.scroll-b.client)-(a.scroll-a.client)).slice(0,12);
                          return {viewport:w,scrollWidth:root.scrollWidth,bodyWidth:document.body.scrollWidth,offenders,wide,meta:!!document.querySelector('meta[name=viewport]')};
                        }""")
                        design=page.evaluate("""() => {
                          const shell=document.querySelector('body > .section'), nav=document.querySelector('.navbar'), title=document.querySelector('#content > .title'), subtitle=document.querySelector('#content > .subtitle'), container=document.querySelector('#content'), content=document.querySelector('#content > .content,#content > .article-content > .content');
                          if(!shell||!nav||!title||!subtitle||!container||!content||!document.body.classList.contains('site-reference'))return null;
                          const b=getComputedStyle(document.body), t=getComputedStyle(title), st=getComputedStyle(subtitle), n=getComputedStyle(nav), c=getComputedStyle(content), r=container.getBoundingClientRect();
                          return {font:t.fontFamily,titleSize:t.fontSize,titleWeight:t.fontWeight,titleColor:t.color,subtitleSize:st.fontSize,subtitleColor:st.color,bodyColor:b.color,background:b.backgroundColor,contentFont:c.fontFamily,contentSize:c.fontSize,contentColor:c.color,contentLineHeight:c.lineHeight,navColor:n.color,nav:nav.textContent.replace(/\\s+/g,' ').trim(),shellWidth:Math.round(r.width),shellLeft:Math.round(r.left),titleLeft:Math.round(title.getBoundingClientRect().left),contentLeft:Math.round(content.getBoundingClientRect().left),contentWidth:Math.round(content.getBoundingClientRect().width),apple:!!title.querySelector('svg')};
                        }""")
                        design_required=bool(prefix) or route=="/"
                        design_ok=not design_required or design is not None
                        if design is not None:
                            # Article rails intentionally narrow the desktop reading column.
                            comparable={k:v for k,v in design.items() if k!="contentWidth"}
                            if reference_design is None: reference_design=comparable
                            design_ok=design_ok and comparable==reference_design
                        if design is not None:
                            # The refinement must not replace Bulma's existing scheme.
                            theme_ok=page.evaluate("""() => {
                              const body=document.body, title=document.querySelector('#content > .title'), nav=document.querySelector('.navbar');
                              const sample=()=>[getComputedStyle(body).backgroundColor,getComputedStyle(body).color,getComputedStyle(title).color,getComputedStyle(nav).backgroundColor];
                              const before=sample();
                              body.classList.remove('site-reference');
                              const original=sample();
                              body.classList.add('site-reference');
                              return before.every((value,i)=>value===original[i]);
                            }""")
                            design_ok=design_ok and theme_ok
                        toc=page.locator("details.article-toc:visible").first
                        toc_ok=True
                        if toc.count():
                            if width<1024:
                                toc_ok=not toc.evaluate("(e)=>e.open")
                                toc.locator(":scope > summary").click()
                                toc_ok=toc_ok and toc.evaluate("(e)=>e.open")
                                toc.locator(":scope > summary").click()
                                toc_ok=toc_ok and toc.evaluate("(e)=>getComputedStyle(e).position==='static'")
                            else:
                                # The rail must occupy its own column and track the reading position.
                                toc_ok=toc.evaluate("""e=>{
                                  const main=e.parentElement.querySelector(':scope > .content');
                                  const r=e.getBoundingClientRect(), m=main.getBoundingClientRect();
                                  const links=[...e.querySelectorAll('.table-of-contents a[href^="#"]')];
                                  return e.open && getComputedStyle(e).position==='sticky' &&
                                    r.left>=m.right-1 && r.width>0 &&
                                    links.filter(a=>a.getAttribute('aria-current')==='location').length===1;
                                }""")
                                # Exercise the sticky behavior on articles long enough to scroll.
                                sticky=page.evaluate("""()=>{
                                  const e=document.querySelector('.article-toc');
                                  const p=e.parentElement.getBoundingClientRect();
                                  const initial=e.getBoundingClientRect();
                                  const offset=parseFloat(getComputedStyle(e).top);
                                  const dy=Math.max(0,initial.top-offset+60);
                                  if(document.documentElement.scrollHeight-innerHeight<dy ||
                                     p.bottom-dy<offset+initial.height+10) return null;
                                  window.scrollTo(0,dy);
                                  return {offset,dy};
                                }""")
                                if sticky is not None:
                                    page.wait_for_timeout(100)
                                    toc_ok=toc_ok and abs(toc.evaluate("e=>e.getBoundingClientRect().top")-sticky["offset"])<=2
                                    page.evaluate("window.scrollTo(0,0)")
                                    page.wait_for_timeout(100)
                        # Search depends on other separately deployed subsite indexes; do not treat
                        # absent sibling builds as a rendering failure in isolated CI.
                        good=metrics["meta"] and metrics["scrollWidth"]<=metrics["viewport"]+2 and metrics["viewport"]<=width+2 and toc_ok and design_ok
                        # Validate actual chapter table layout and typeset equations, not just markup.
                        monograph_math={"alopex-foundations","alopex-consequence-driven-dynamics","alopex-formation-of-computation","alopex-associative-interference","alopex-stability-adaptability","neural-manifold-alopex-v1"}
                        monograph_routes=monograph_math|{"alopex-thread","activation-space-alopex","alopex-beyond","alopex-evidence"}
                        chapter=route.strip("/").split("/")[-1]
                        if chapter in monograph_routes:
                            if chapter in monograph_math:
                                page.wait_for_selector(".article-content .katex",timeout=15000)
                            table_ok=page.evaluate("""() => {
                                const tables=[...document.querySelectorAll('.article-content .scientific-data-table')];
                                return tables.length>0 && tables.every(t=>{
                                    const wrap=t.closest('.scientific-table-scroll');
                                    const r=t.getBoundingClientRect();
                                    return !!wrap && getComputedStyle(t).display==='table' && r.width>0 && wrap.clientWidth>0 &&
                                      (t.scrollWidth<=wrap.clientWidth+2 || ['auto','scroll'].includes(getComputedStyle(wrap).overflowX)) &&
                                      t.querySelector('thead th[scope="col"]');
                                });
                            }""")
                            good=good and table_ok and not errors
                        # Inspect new technical figures and all newly typeset math.
                        report_figures=page.locator(".cnd-figure")
                        if report_figures.count():
                            page.wait_for_selector(".article-content .katex",timeout=15000) if chapter in monograph_math|{"activation-space-alopex","alopex-evidence"} else None
                            figure_ok=page.evaluate("""() => [...document.querySelectorAll('.cnd-figure')].every(f=>{
                              const r=f.getBoundingClientRect();
                              const caption=f.querySelector('figcaption');
                              const scroll=f.querySelector('.cnd-chart-scroll');
                              const bars=[...f.querySelectorAll('.cnd-bar-row')];
                              return r.width>0 && !!caption && !!caption.querySelector('a[href]') &&
                                (!scroll || (scroll.clientWidth>0 && ['auto','scroll'].includes(getComputedStyle(scroll).overflowX) && scroll.querySelector('svg').getBoundingClientRect().width>0 && scroll.querySelector('svg').getBoundingClientRect().width<=scroll.clientWidth+2)) &&
                                bars.every(b=>b.querySelector('.cnd-bar-label').getBoundingClientRect().width>0 && b.querySelector('.cnd-bar-track').getBoundingClientRect().width>0);
                            })""")
                            good=good and figure_ok and not page.locator(".katex-error").count()
                            if width in (390,1440):
                                for fig in report_figures.all():
                                    fid=fig.get_attribute("data-cnd-figure")
                                    fig.screenshot(path=str(REPORT/(f"figure-{fid}-{width}-{scheme}.png")))
                                page.evaluate("window.scrollTo(0,0)")
                        # Validate all numbered display blocks, including those formerly rendered inline.
                        equation_count=editorial.get(chapter,{}).get("equations",0)
                        equation_ok=True
                        rendered_equations=0
                        if equation_count:
                            page.wait_for_selector(".article-content .katex-display",timeout=15000)
                            rendered_equations=page.locator(".article-content .katex-display").count()
                            tags=editorial[chapter]["numbered_tags"]
                            annotations=page.locator(".article-content .katex-display annotation[encoding='application/x-tex']").all_text_contents()
                            normalized=lambda tex: "".join(tex.split())
                            expected=[normalized(f["tex"]) for f in editorial[chapter]["formulas"]]
                            observed=[normalized(a) for a in annotations]
                            labels=page.locator(".article-content .cnd-equation-number").all_text_contents()
                            equation_ok=(rendered_equations>=equation_count and all(a in observed for a in expected) and labels==["Equation ("+t+")" for t in tags] and page.locator(".article-content .katex-error").count()==0)
                            if not equation_ok:
                                print("Equation mismatch",chapter,{"missing":[a for a in expected if a not in observed],"labels":labels,"annotations":observed},flush=True)
                            math_style=page.evaluate("""() => {
                                const link=document.querySelector('link[href*="/assets/katex-0.16.10/katex.min.css"]');
                                const ml=document.querySelector('.article-content .katex-display .katex-mathml');
                                const html=document.querySelector('.article-content .katex-display .katex-html');
                                const fonts=[...document.fonts].filter(f=>f.family.includes('KaTeX')&&f.status==='loaded');
                                const bounds=ml?.getBoundingClientRect();
                                return {sheet:!!link?.sheet,hiddenMathML:!!bounds&&bounds.width<=2&&bounds.height<=2&&getComputedStyle(ml).position==='absolute',visualHTML:!!html&&html.getBoundingClientRect().height>0,loadedFonts:fonts.length};
                            }""")
                            equation_ok=equation_ok and math_style["sheet"] and math_style["hiddenMathML"] and math_style["visualHTML"] and math_style["loadedFonts"]>0
                            if not equation_ok: print("Math asset/layout audit",chapter,math_style,flush=True)
                            good=good and equation_ok
                            if width in (390,1440):
                                for eq_i,eq in enumerate(page.locator('.article-content .katex-display').all(),1):
                                    eq.screenshot(path=str(REPORT/(f'equation-{chapter}-{eq_i}-{width}-{scheme}.png')))
                                page.evaluate('window.scrollTo(0,0)')
                        inline_expected=editorial.get(chapter,{}).get("inline_formulas",[])
                        inline_ok=True
                        if inline_expected:
                            from collections import Counter
                            normalize=lambda tex: "".join(tex.split())
                            inline_observed=page.locator(".article-content .katex:not(.katex-display .katex) annotation[encoding='application/x-tex']").all_text_contents()
                            missing=Counter(map(normalize,inline_expected))-Counter(map(normalize,inline_observed))
                            inline_ok=not missing
                            if missing: print("Inline math mismatch",chapter,dict(missing),flush=True)
                            good=good and inline_ok
                        # Re-measure after KaTeX and figure rendering; local scroll is allowed.
                        final_width=page.evaluate("document.documentElement.scrollWidth")
                        good=good and final_width<=metrics["viewport"]+2 and not errors
                        record={"route":route,"width":width,"scheme":scheme,"pass":bool(good),"toc_ok":bool(toc_ok),"design_ok":bool(design_ok),"design":design,"page_errors":errors,"equation_ok":equation_ok,"inline_ok":inline_ok,"expected_equations":equation_count,"rendered_equations":rendered_equations,"final_width":final_width,**metrics}
                        rows.append(record)
                        if not good or width in (390,1440) or route in (routes[0],routes[-1]):
                            name=(route.strip("/").replace("/","-") or "home")+f"-{width}-{scheme}.png"
                            page.screenshot(path=str(REPORT/name),full_page=False)
                        if route.endswith("/alopex-partial-negative-result/") and width==390:
                            assert page.locator(".paper-section").count()==12
                            assert page.locator(".equation-list > li").count()==38
                            assert page.locator(".reference-main").count()==72
                            assert page.locator(".interactive-data.is-ready").count()==6
                            table=page.locator(".interactive-data").nth(1)
                            table.locator("input").fill("d32")
                            assert table.locator("tbody tr:visible").count()==2
                            table.get_by_role("button",name="Chart",exact=True).click()
                            assert table.locator(".alopex-chart svg rect").count()==4
                            table.get_by_role("button",name="Table",exact=True).click()
                            bibliography=page.locator(".bibliography-browser")
                            bibliography.locator("input").fill("Adam")
                            assert 0<bibliography.locator(".references-list > li:visible").count()<72
                        if route.endswith("/activation-space-alopex/") and width==390:
                            assert page.locator(".family-cohort:visible").count()==3
                            page.get_by_label("Experiment cohort").select_option("pilot")
                            assert page.locator(".family-cohort:visible").count()==1
                        page.remove_listener("pageerror",listener)
                        print(json.dumps(record),flush=True)
                    context.close()
            browser.close()
    finally:
        server.terminate()
        server.wait(timeout=10)
(REPORT/"report.json").write_text(json.dumps(rows,indent=2))
bad=[r for r in rows if not r["pass"]]
print(f"Mobile and desktop reflow: {len(rows)-len(bad)}/{len(rows)} passed")
if bad: raise SystemExit(1)
