from pathlib import Path
import subprocess
from PIL import Image
P=Path(__file__).resolve().parent/'sources/pass3'
for f in sorted(P.glob('Narada_source_pdfpage*.pdf')):
 n=int(f.stem.split('pdfpage')[1]);out=P/'scan_checks'/f'Narada_pdf{n}';crop=P/'scan_checks'/f'Narada_pdf{n}_crop.png'
 if crop.exists():continue
 if not out.with_suffix('.png').exists():subprocess.run(['pdftoppm','-png','-scale-to','2000','-singlefile',str(f),str(out)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 im=Image.open(out.with_suffix('.png'));w,h=im.size;box=(0,0,int(w*.64),int(h*.68)) if n%2 else (int(w*.38),0,w,int(h*.68));im.crop(box).save(crop);print('rendered',n,flush=True)
