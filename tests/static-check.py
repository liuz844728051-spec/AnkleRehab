import base64,io,json,re,sys,zipfile,subprocess
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
try:
 from PIL import Image
except ImportError:
 Image=None
class Parser(HTMLParser):
 def __init__(self): super().__init__();self.tags=[]
 def handle_starttag(self,t,a): self.tags.append((t,dict(a)))
root=Path(sys.argv[1] if len(sys.argv)>1 else '.');results=[]
for p in sorted(root.rglob('*.html')):
 s=p.read_text();doc=Parser();doc.feed(s);tags=doc.tags;ids=[a['id'] for t,a in tags if 'id' in a];errs=[];nimages=0;ndownloads=0
 if any(x>1 for x in Counter(ids).values()):errs.append('duplicate id')
 if not any(t=='meta' and a.get('name')=='viewport' for t,a in tags):errs.append('no viewport meta')
 for t,a in tags:
  if t=='a':
   href=a.get('href','')
   if href.startswith('#') and len(href)>1 and href[1:] not in ids:errs.append('missing anchor '+href)
   if a.get('target')=='_blank' and not ('noopener' in a.get('rel','') or 'noreferrer' in a.get('rel','')):errs.append('missing noopener on external link')
   if href.startswith('data:') and 'download' in a:
    try:
     b=base64.b64decode(href.split(',',1)[1],validate=True)
     if a['download'].endswith('.docx'):
      with zipfile.ZipFile(io.BytesIO(b)) as z:
       assert z.testzip() is None and 'word/document.xml' in z.namelist()
     if a['download'].endswith('.vcf'):assert b'BEGIN:VCARD' in b and b'END:VCARD' in b
     ndownloads+=1
    except Exception:errs.append('invalid embedded download')
  if t=='img' and a.get('src','').startswith('data:image/'):
   try:
    src=a['src'];b=base64.b64decode(src.split(',',1)[1],validate=True)
    if Image:
     with Image.open(io.BytesIO(b)) as im:im.verify()
    nimages+=1
   except Exception:errs.append('invalid embedded image')
 for js in re.findall(r'<script>(.*?)</script>',s,re.S):
  r=subprocess.run(['node','--check'],input=js,text=True,capture_output=True)
  if r.returncode:errs.append('JavaScript syntax error')
 results.append({'path':str(p.relative_to(root)),'status':'FAIL' if errs else 'PASS','embedded_images_checked':nimages,'embedded_downloads_checked':ndownloads,'errors':errs})
print(json.dumps(results,ensure_ascii=False,indent=2))
sys.exit(any(x['status']=='FAIL' for x in results))
