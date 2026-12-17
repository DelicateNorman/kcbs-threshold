"""Generate a PDF from the proof sections."""
from pathlib import Path
import subprocess
import re
parts=['question','boundary','family','six','certificate']
s=[]
for key in parts:
    p=Path(key+'.md').read_text()
    p=re.sub(r'\[([^\]]+\.py)\]\([a-z]+\.py\)',r'**\1**',p)
    for k in parts:p=p.replace(']('+k+'.md)','](#'+k+')')
    title,rest=p.split('\n',1)
    if key=='question':
        rest,sources=rest.replace('### ','## ').split('## Sources\n',1)
    if key=='six':rest=rest.replace('## Sign test','\\clearpage\n\n## Sign test')
    if key=='certificate':rest+='\n\n## Sources\n'+sources
    s.append(title+' {#'+key+'}\n'+rest)
subprocess.run(['pandoc','-f','markdown','-o','proof.pdf','-H','layout.tex',
 '-V','geometry:margin=21mm','-V','papersize:a4','-V','fontsize=10pt',
 '-V','colorlinks=true','-V','fontfamily:newtxtext'],input='\n\n\\clearpage\n\n'.join(s),text=True,check=True)
