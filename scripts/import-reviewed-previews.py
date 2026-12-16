from pathlib import Path
import hashlib, json, shutil, zipfile
from PIL import Image

archive=Path("reviewed-portfolio.zip")
assert hashlib.sha256(archive.read_bytes()).hexdigest()=="9750e5dfdd801890d2c89dd099cd527680c5c5967afa9ab295351152b10b293c"
names="agent-skills b2w-crypto-tg-bot bothive corvid_crm dn-s-Deli drafter fruktovy harvest mobius noema qa-arsenal qualix raven shroud ssrjkk.github.io tippy-on-base tt_bot twinby-swipe-bot verso volley wake watix-demo".split()
aliases={"agent-skills":"skills","ssrjkk.github.io":"hub","tippy-on-base":"tippy","twinby-swipe-bot":"heart3"}
with zipfile.ZipFile(archive) as z:
    report=json.loads(z.read("report.json"))
    assert report["catalogueCommit"]=="f358eef0488c42ec0233f1df96903ba6afdcec56"
    assert set(x["name"] for x in report["projects"])==set(names)
    assert all(x["result"]=="http-ok" for x in report["links"])
    assert all(len(x["captures"])==2 and all(c["result"]=="captured" for c in x["captures"]) for x in report["projects"])
    from io import BytesIO
    for name in names:
        for device,dimensions in [("desktop",(1440,900)),("mobile",(390,844))]:
            payload=z.read(f"{device}/{name}.jpg")
            im=Image.open(BytesIO(payload)); im.load()
            assert im.size==dimensions and im.format=="JPEG"
            if True:
                dest=Path("assets/shots" if device=="desktop" else "assets/shots/mobile")/(name+".jpg")
                dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(payload)
            else:
                stem=aliases.get(name,name)
                if device=="desktop":
                    dest=Path("assets")/(stem+".jpg"); assert dest.exists()
                    dest.write_bytes(payload)
                    for width in (480,720,1440):
                        dest=Path("assets")/f"{stem}-{width}.webp"
                        assert dest.exists()
                        im.resize((width,round(900*width/1440)),Image.Resampling.LANCZOS).save(dest,"WEBP",quality=85)
                else:
                    dest=Path("assets/mobile")/(stem+".jpg")
                    dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(payload)
    out=Path("assets/shots/preview-report.json")
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("Imported 22 desktop and 22 mobile screenshots from the reviewed audit.")
