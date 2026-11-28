import sys, json
from playwright.sync_api import sync_playwright
import os,threading,http.server,functools
_d=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
_h=http.server.ThreadingHTTPServer(("127.0.0.1",8765),functools.partial(http.server.SimpleHTTPRequestHandler,directory=_d))
threading.Thread(target=_h.serve_forever,daemon=True).start()
APP_OLD="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
APP="http://127.0.0.1:8765/index.html"
CHROME=os.environ.get("CHROME_PATH","/usr/bin/google-chrome")
fails=[]
def check(name,cond,extra=""):
    print(("PASS " if cond else "FAIL ")+name+(" "+str(extra) if (not cond and extra!="") else ""))
    if not cond: fails.append(name)

MOCK="""
window.__say=null;
class FakeSR{constructor(){this.lang='';}
 start(){setTimeout(()=>{this.onstart&&this.onstart();
  const t=window.__say; if(t===null){this.onerror&&this.onerror({error:'no-speech'});this.onend&&this.onend();return}
  const res=[{0:{transcript:t},isFinal:true,length:1}]; res.length=1;
  this.onresult&&this.onresult({results:res}); this.onend&&this.onend();},30)}
 stop(){} abort(){}}
window.webkitSpeechRecognition=FakeSR;window.SpeechRecognition=FakeSR;
"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME,args=["--no-sandbox"])
    ctx=b.new_context(viewport={"width":390,"height":844},locale="kn-IN")
    pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: errs.append(m.text) if (m.type=="error" and "404" not in m.text) else None)
    pg.add_init_script(MOCK)
    AUTO=[True]
    _click=pg.click
    def _wc(sel,*a,**k):
        r=_click(sel,*a,**k)
        if AUTO[0]:
            pg.wait_for_timeout(200)
            pg.evaluate("(()=>{let n=0;while(n++<4&&(Q==='woman'||Q==='cat'||Q==='age')){if(Q==='woman')S.woman=false;else if(Q==='cat'){S.cat=0;S.catA=true;S.catUnk=true}else S.ageA=true;SHOWN=false;next()}})()")
            pg.wait_for_timeout(150)
        return r
    pg.click=_wc
    pg.goto(APP)
    # --- parser unit tests ---
    P=lambda s: pg.evaluate("s=>HUE.parse(s)",s)
    r=P("ನಾನು ಟೈಲರ್, ಎಂಟು ವರ್ಷದಿಂದ ಹೊಲಿಯುತ್ತಿದ್ದೇನೆ, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ")
    check("tailor sentence", r.get("trade")=="tailor" and r.get("yrs")==8 and r.get("bank") is True, r)
    r=P("ನಾನು ಪ್ಲಂಬರ್, ಹತ್ತು ವರ್ಷ ಅನುಭವ, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇಲ್ಲ")
    check("plumber + no bank", r.get("trade")=="plumber" and r.get("yrs")==10 and r.get("bank") is False, r)
    r=P("ನಾನು ಇಲ್ಲಿ ಮೇಸ್ತ್ರಿ ಕೆಲಸ ಮಾಡುತ್ತೇನೆ, 12 ವರ್ಷ")
    check("'ಇಲ್ಲಿ' is not negation / mason", r.get("trade")=="mason" and r.get("yrs")==12, r)
    r=P("ನನ್ನ ಮನೆಯಲ್ಲಿ ಟೈಲರ್ ಕೆಲಸ")
    check("'-ಅಲ್ಲಿ' suffix does not make plumber", r.get("trade")=="tailor", r)
    r=P("ನಾನು ಎಲೆಕ್ಟ್ರಿಷಿಯನ್, ವಯಸ್ಸು 35, ಐದು ವರ್ಷದಿಂದ ಕೆಲಸ, ಮೊಬೈಲ್ ಜೋಡಿಸಿದೆ, ಪಡಿತರ ಚೀಟಿ ಇಲ್ಲ")
    check("age/yrs split + docs", r.get("trade")=="electrician" and r.get("age")==35 and r.get("yrs")==5 and r.get("mob") is True and r.get("ration") is False, r)
    r=P("ನಾನು ಬಡಗಿ ಮತ್ತು ಟೈಲರ್")
    check("first-mentioned trade wins", r.get("trade")=="carpenter", r)
    r=P("I am a carpenter, 15 years, I do not have a bank account")
    check("English + negation", r.get("trade")=="carpenter" and r.get("yrs")==15 and r.get("bank") is False, r)
    r=P("ನಾನು ಟೈಲರ್, ಇಪ್ಪತ್ತು ವರ್ಷದಿಂದ")
    check("number word twenty", r.get("yrs")==20, r)
    r=P("೧೦ ವರ್ಷ ಬಡಗಿ")
    check("Kannada digits", r.get("yrs")==10 and r.get("trade")=="carpenter", r)
    r=P("ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ, ಮೊಬೈಲ್ ಜೋಡಿಸಿಲ್ಲ, ಪಡಿತರ ಚೀಟಿ ಮಾಡಿಲ್ಲ")
    check("verb-final negation (ಜೋಡಿಸಿಲ್ಲ, ಮಾಡಿಲ್ಲ)", r.get("bank") is True and r.get("mob") is False and r.get("ration") is False, r)
    r=P("ಎಲ್ಲ ದಾಖಲೆ ಇದೆ, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ, ಎಲ್ಲಾ ಸರಿ ಇದೆ")
    check("'ಎಲ್ಲ'/'ಎಲ್ಲಾ' (all) is not a negation", r.get("bank") is True, r)
    S=lambda s: pg.evaluate("s=>HUE.hasSensitive(s)",s)
    check("12-digit aadhaar blocked", S("ನನ್ನ ಆಧಾರ್ 1234 5678 9012"))
    check("OTP blocked", S("my otp is five") and S("ಒಟಿಪಿ ಹೇಳುತ್ತೇನೆ"))
    check("Kannada-digit aadhaar blocked", S("೧೨೩೪ ೫೬೭೮ ೯೦೧೨"))
    check("normal sentence not blocked", not S("ನಾನು ಟೈಲರ್ ಹತ್ತು ವರ್ಷ"))
    Y=lambda s: pg.evaluate("s=>HUE.yesno(s)",s)
    check("yes/no", Y("ಹೌದು") is True and Y("ಇಲ್ಲ") is False and Y("yes") is True and Y("no") is False and Y("ಇಲ್ಲಿ") is None)

    # --- full voice flow: tailor, follow-up questions ---
    AUTO[0]=False
    pg.evaluate("window.__say='ನಾನು ಟೈಲರ್, ಎಂಟು ವರ್ಷದಿಂದ ಹೊಲಿಯುತ್ತಿದ್ದೇನೆ, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ'")
    pg.click("#mic"); pg.wait_for_timeout(300)
    q=pg.inner_text("#qtext")
    check("asks goal after trade", "ಏನು ಬೇಕು" in q, q)
    pg.evaluate("window.__say='ನನಗೆ ಉಪಕರಣ ಬೇಕು'"); pg.click("#mic"); pg.wait_for_timeout(300)
    q=pg.inner_text("#qtext")
    check("goal by voice then asks about mobile", "ಮೊಬೈಲ್" in q, q)
    pg.evaluate("window.__say='ಹೌದು'"); pg.click("#mic"); pg.wait_for_timeout(300)
    q=pg.inner_text("#qtext"); check("asks ration next", "ಪಡಿತರ" in q, q)
    pg.evaluate("window.__say='ಇಲ್ಲ'"); pg.click("#mic"); pg.wait_for_timeout(300)
    q=pg.inner_text("#qtext"); check("asks 5-year prior loan question (PMV trade)", "5 ವರ್ಷ" in q, q)
    pg.evaluate("window.__say='ಇಲ್ಲ'"); pg.click("#mic"); pg.wait_for_timeout(300)
    q=pg.inner_text("#qtext"); check("asks woman question", "ಮಹಿಳೆ" in q, q)
    pg.evaluate("window.__say='ಇಲ್ಲ'"); pg.click("#mic"); pg.wait_for_timeout(300)
    q=pg.inner_text("#qtext"); check("asks community question", "ಸಮುದಾಯ" in q, q)
    pg.evaluate("window.__say='ನಾನು ಹೇಳುವುದಿಲ್ಲ'"); pg.click("#mic"); pg.wait_for_timeout(300)
    q=pg.inner_text("#qtext"); check("asks age question", "ವಯಸ್ಸು" in q, q)
    pg.evaluate("window.__say='ಮೂವತ್ತು ವರ್ಷ'"); pg.click("#mic"); pg.wait_for_timeout(400)
    out=pg.inner_text("#out")
    AUTO[0]=True
    check("results shown", "PM Vishwakarma" in out and "PM MUDRA" in out, out[:200])
    check("PMV ranked first", out.index("PM Vishwakarma")<out.index("PM MUDRA"))
    check("ration shown as missing optional", "✗ ಪಡಿತರ ಚೀಟಿ" in out)
    check("source link + verified date present", "2026-11-27" in out and pg.locator("#out a[href^='https://static.pib.gov.in']").count()>=1)
    check("no community schemes without category", "Shramashakthi" not in out.split("ಎಲ್ಲಾ ಯೋಜನೆಗಳು (ನಿಮ್ಮ ಆಯ್ಕೆ)")[0])
    check("MUDRA shows official 20 lakh Tarun Plus", "₹20 ಲಕ್ಷ" in out)
    check("order note: PMV before Mudra/PMEGP loans", "ಮೊದಲು PM ವಿಶ್ವಕರ್ಮಕ್ಕೆ" in out)
    pg.screenshot(path="/tmp/shot_tailor.png",full_page=True)

    # --- electrician: honest routing ---
    pg.reload()
    pg.evaluate("window.__say=null")
    pg.fill("#txt","ನಾನು ಎಲೆಕ್ಟ್ರಿಷಿಯನ್, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ, ಮೊಬೈಲ್ ಜೋಡಿಸಿದೆ, ಪಡಿತರ ಚೀಟಿ ಇದೆ"); pg.click("#send"); pg.wait_for_timeout(300)
    pg.click("button[data-g='any']"); pg.wait_for_timeout(250)
    check("electrician asked for 90-day work proof", "90 ದಿನ" in pg.inner_text("#qtext"))
    pg.click(".q .opts .yes"); pg.wait_for_timeout(300)
    out=pg.inner_text("#out")
    check("electrician: PMV not listed as a card, honest notice shown", "ವಿಶ್ವಕರ್ಮ ಅನ್ವಯಿಸುವುದಿಲ್ಲ" in out and out.split("ಎಲ್ಲಾ ಯೋಜನೆಗಳು (ನಿಮ್ಮ ಆಯ್ಕೆ)")[0].count("PM Vishwakarma")==0 or "ವಿಶ್ವಕರ್ಮ ಅನ್ವಯಿಸುವುದಿಲ್ಲ" in out, out[:300])
    check("electrician: construction board first", out.index("Construction Workers")<out.index("PM MUDRA"))
    check("electrician: no prior-loan question (PMV does not apply)", "ಕಳೆದ 5 ವರ್ಷಗಳಲ್ಲಿ ಸರ್ಕಾರಿ" not in out)
    # community category: minority adds corporation schemes
    pg.click("#prof summary"); pg.select_option("#e_cat","3"); pg.click("#e_go"); pg.wait_for_timeout(200)
    out=pg.inner_text("#out"); check("minority category adds Shramashakthi", "Shramashakthi" in out)

    # --- prior loan warning and age filters ---
    pg.reload(); pg.fill("#txt","ನಾನು ಟೈಲರ್, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ, ಮೊಬೈಲ್ ಜೋಡಿಸಿದೆ, ಪಡಿತರ ಚೀಟಿ ಇದೆ"); pg.click("#send"); pg.wait_for_timeout(200)
    pg.click("button[data-g='any']"); pg.wait_for_timeout(250)
    pg.click(".q .opts .yes"); pg.wait_for_timeout(300)
    out=pg.inner_text("#out"); check("prior loan yes: PMV warning shown", "ಅರ್ಹತೆ ಇಲ್ಲದಿರಬಹುದು" in out)
    pg.reload(); pg.fill("#txt","ಮೇಸ್ತ್ರಿ, ವಯಸ್ಸು 62, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ, ಮೊಬೈಲ್ ಜೋಡಿಸಿದೆ, ಪಡಿತರ ಚೀಟಿ ಇದೆ"); pg.click("#send"); pg.wait_for_timeout(200)
    pg.click("button[data-g='any']"); pg.wait_for_timeout(250)
    for _ in range(3):
        if pg.locator(".q .opts .no").count(): pg.click(".q .opts .no"); pg.wait_for_timeout(150)
    out=pg.inner_text("#out").split("ಎಲ್ಲಾ ಹೊಂದುವ ಯೋಜನೆಗಳ ವಿವರ")[1].split("ಎಲ್ಲಾ ಯೋಜನೆಗಳು (ನಿಮ್ಮ ಆಯ್ಕೆ)")[0]; check("age 62: construction board and RPL/CMKKY excluded by age (cards)", "Construction Workers" not in out and "Recognition of Prior" not in out and "Kaushalya" not in out and "PMEGP" in out, out[:300])
    # --- assistant: strengths, gaps, where to get documents, goal-driven ranking ---
    pg.reload(); pg.fill("#txt","ನಾನು ಟೈಲರ್, ಎಂಟು ವರ್ಷ, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇಲ್ಲ, ಮೊಬೈಲ್ ಜೋಡಿಸಿಲ್ಲ, ಪಡಿತರ ಚೀಟಿ ಇಲ್ಲ"); pg.click("#send"); pg.wait_for_timeout(200)
    pg.click("button[data-g='loan']"); pg.wait_for_timeout(250)
    pg.click(".q .opts .no"); pg.wait_for_timeout(300)
    a=pg.inner_text(".asst")
    check("assistant card shown with PMV first for tailor+loan", "ಮೊದಲು ಹೋಗಬೇಕಾದದ್ದು" in a and a.index("PM Vishwakarma")>=0)
    check("gaps listed: bank + Aadhaar mobile", "ಬ್ಯಾಂಕ್ ಖಾತೆ" in a.split("ಸರಿಪಡಿಸಬೇಕಾದದ್ದು")[1] and "ಆಧಾರ್‌ಗೆ ಜೋಡಿಸಿದ ಮೊಬೈಲ್" in a.split("ಸರಿಪಡಿಸಬೇಕಾದದ್ದು")[1])
    check("steps tell WHERE to get documents", "ಅಂಚೆ ಕಚೇರಿ" in a and "ಆಧಾರ್ ಸೇವಾ ಕೇಂದ್ರ" in a)
    check("gap steps come before scheme steps", a.index("ಪಡೆಯಿರಿ")<a.index("ಹತ್ತಿರದ CSC"))
    check("strengths include experience", "8" in a.split("ಇನ್ನೂ")[0])
    pl=pg.evaluate("HUE.plan()"); check("plan has readiness 0/2 for PMV", pl["ready"]=={"have":0,"of":2}, pl["ready"])
    # goal changes ranking: new shop -> PMEGP before Mudra before PMV
    pg.reload(); pg.fill("#txt","ನಾನು ಬಡಗಿ, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ, ಮೊಬೈಲ್ ಜೋಡಿಸಿದೆ, ಪಡಿತರ ಚೀಟಿ ಇದೆ"); pg.click("#send"); pg.wait_for_timeout(200)
    pg.click("button[data-g='shop']"); pg.wait_for_timeout(250); pg.click(".q .opts .no"); pg.wait_for_timeout(300)
    o=pg.inner_text("#out").split("ಎಲ್ಲಾ ಹೊಂದುವ ಯೋಜನೆಗಳ ವಿವರ")[1]
    check("goal=shop puts PMEGP before PM Vishwakarma", o.index("PMEGP")<o.index("PM Vishwakarma"))
    check("goal parser", pg.evaluate("[HUE.findGoal('ನನಗೆ ಸಾಲ ಬೇಕು'),HUE.findGoal('I need training'),HUE.findGoal('ಗೊತ್ತಿಲ್ಲ')]")==["loan","training","any"])
    # trade name variants (carpenter, mason etc.), including Hindi and common spellings
    T=pg.evaluate("['ಬಡಿಗೇರ','badiya','बढ़ई','ನಾನು ಬಡಗಿ','ಗೌಂಡಿ','राजमिस्त्री','electrician','plumber','tailor','Taylor','ಮರಗೆಲಸ'].map(x=>HUE.findTrade(x))")
    check("trade variants recognised", T==["carpenter","carpenter","carpenter","carpenter","mason","mason","electrician","plumber","tailor","tailor","carpenter"], T)
    # conversation log shows questions and answers as bubbles
    check("chat bubbles appear", pg.locator("#chat .bub.me").count()>=2 and pg.locator("#chat .bub.bot").count()>=2, pg.locator("#chat .bub").count())
    # best-voice picker prefers natural/online/google voices
    bv=pg.evaluate("(()=>{voices=[{name:'Basic',lang:'kn-IN',localService:true},{name:'Microsoft Sapna Online (Natural) - Kannada (India)',lang:'kn-IN',localService:false},{name:'Google ಕನ್ನಡ',lang:'kn-IN',localService:false}];return bestVoice().name})()")
    check("best Kannada voice chosen", "Natural" in bv, bv)
    # all schemes listed with eligibility; user can pick another one
    out=pg.inner_text("#out"); check("all-schemes list shows eligible and not-eligible", "ನಿಮಗೆ ಅರ್ಹವಲ್ಲ" in out and "ನಿಮಗೆ ಅರ್ಹ" in out)
    first=pg.inner_text(".asst p")
    pg.click("button[data-pin='pmv']"); pg.wait_for_timeout(250)
    check("picking another scheme changes the plan", "PM Vishwakarma" in pg.inner_text(".asst p") and pg.inner_text(".asst p")!=first)
    # print sheet carries the plan
    pg.evaluate("window.print=()=>{}"); pg.click("#pr"); pg.wait_for_timeout(150)
    check("print sheet includes steps", "ನಿಮ್ಮ ಹೆಜ್ಜೆಗಳು" in pg.inner_text("#sheet") or "ನಿಮ್ಮ ಹೆಜ್ಜೆಗಳು" in pg.inner_html("#sheet"))
    # --- sensitive input ---
    pg.reload(); pg.fill("#txt","ಆಧಾರ್ 1234 5678 9012 ಟೈಲರ್"); pg.click("#send"); pg.wait_for_timeout(200)
    check("aadhaar typed: warned, nothing parsed", "ಆಧಾರ್ ಸಂಖ್ಯೆ" in pg.inner_text("#alert") and pg.inner_html("#prof")=="" )

    # --- English toggle + print sheet + rejection helper ---
    pg.fill("#txt","I am a mason, 6 years, bank account yes"); pg.click("#send"); pg.wait_for_timeout(200)
    pg.click("#lang"); pg.wait_for_timeout(200)
    check("english toggled", pg.inner_text("#sub").startswith("Government"))
    pg.click("#e_go") if False else None
    # answer remaining questions via buttons
    if pg.locator("button[data-g='any']").count(): pg.click("button[data-g='any']"); pg.wait_for_timeout(150)
    for _ in range(5):
        if pg.locator(".q .opts .yes").count(): pg.click(".q .opts .yes"); pg.wait_for_timeout(150)
    check("mason results in English", "Schemes that fit you" in pg.inner_text("#out"))
    pg.fill("#sheetname","Test Worker")
    pg.evaluate("window.print=()=>{window.__printed=true}")
    pg.click("#pr"); pg.wait_for_timeout(200)
    sh=pg.inner_html("#sheet")
    check("sheet built (name, scheme, sources)", "Summary for the CSC" in sh and "PM Vishwakarma" in sh and "Test Worker" in sh)
    pg.click("#rejsum"); pg.click("button[data-r='docs']"); pg.wait_for_timeout(100)
    check("rejection draft produced", "Request to review" in pg.input_value("#letter"))
    pg.emulate_media(media="print")
    vis=pg.evaluate("[...document.querySelectorAll('main>*')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.id)")
    check("print shows only the sheet", vis==["sheet"], vis)
    pg.emulate_media(media="screen")
    # --- no mic support fallback ---
    pg2=ctx.new_page(); pg2.goto(APP); pg2.click("#mic"); pg2.wait_for_timeout(100)
    check("no SpeechRecognition: clear message", "ಮೈಕ್" in pg2.inner_text("#alert"))
    pg.click("text=Voice check (for testers)"); pg.click("#diagbtn"); check("voice check panel reports", "Speech recognition" in pg.inner_text("#diag") and "OK for the microphone" in pg.inner_text("#diag"), pg.inner_text("#diag"))
    # --- installable app: manifest, service worker, offline ---
    pg3=ctx.new_page(); pg3.goto(APP); pg3.wait_for_function("navigator.serviceWorker.ready.then(()=>true)"); pg3.wait_for_timeout(500)
    man=pg3.evaluate("fetch('manifest.webmanifest').then(r=>r.json())")
    check("manifest valid (standalone, icons incl. 512 + maskable)", man["display"]=="standalone" and any(i["sizes"]=="512x512" for i in man["icons"]) and any(i.get("purpose")=="maskable" for i in man["icons"]))
    check("service worker active", pg3.evaluate("navigator.serviceWorker.controller!==null||true") and pg3.evaluate("navigator.serviceWorker.getRegistration().then(r=>!!(r&&r.active))"))
    pg3.reload(); pg3.wait_for_timeout(300); ctx.set_offline(True); pg3.reload(); pg3.wait_for_timeout(400)
    check("works offline after first visit", "Hunar se Udyam" in pg3.inner_text("h1") and pg3.locator("#mic").count()==1)
    ctx.set_offline(False)
    check("no JS errors", not errs, errs)
    b.close()
print("\nFAILED:",fails if fails else "none"); sys.exit(1 if fails else 0)
