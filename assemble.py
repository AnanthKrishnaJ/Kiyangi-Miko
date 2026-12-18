from pathlib import Path
import hashlib,zipfile
for row in Path('checksums.txt').read_text().splitlines():
 digest,name=row.split()
 h=hashlib.sha256()
 with open(name,'wb') as out:
  for part in sorted(Path('.').glob(name+'.part*')):
   b=part.read_bytes()
   h.update(b)
   out.write(b)
 if h.hexdigest()!=digest:raise ValueError(name)
 with zipfile.ZipFile(name) as z:
  if z.testzip():raise ValueError(name)
with zipfile.ZipFile('Kiyangi-Miko-Android-1.4.zip','w') as z:
 z.write('Kiyangi-Miko-1.4.apk')
