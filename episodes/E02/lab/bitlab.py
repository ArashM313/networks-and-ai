"""E02 • standard library only. Creates a new private workspace on every run."""
import tempfile, csv, sys
from pathlib import Path
from html import escape
from decimal import Decimal

def run(size=12500000):
    if size<1 or size>50000000:
        raise ValueError('Use a file size of 1 to 50000000 bytes.')
    out=Path(tempfile.mkdtemp(prefix='E02-',dir='.'))
    f=out/'sample.bin'
    with f.open('xb') as target:
        target.write(b'A'*size)
    count=f.stat().st_size
    with f.open('rb') as src:
        first=src.read(1)[0]
    changed=first ^ 2
    def show(x):
        return f'{chr(x)}  {x:08b}  {x}'
    print('Read:   ',show(first))
    print('Flipped:',show(changed))
    print(f'File: {count} bytes = {count*8} bits')
    print('Ideal links (calculation only)')
    rows=[]
    for rate in (5,20,100):
        seconds=Decimal(count*8)/Decimal(rate*1000000)
        print(f'{rate} Mbps -> {seconds} s')
        rows.append((count,count*8,rate,seconds))
    with (out/'times.csv').open('x',newline='',encoding='utf-8') as file:
        tab=csv.writer(file)
        tab.writerow(['bytes','bits','Mbps','ideal_seconds'])
        tab.writerows(rows)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="455" viewBox="0 0 1000 455">','<rect width="1000" height="455" fill="#060c16"/>','<g fill="#ebf9f9" font-family="monospace" font-size="28">',f'<text x="50" y="65">Ideal transfer time | {count:,} bytes</text>']
    for j,(_,_,rate,seconds) in enumerate(rows):
        y=109+91*j; width=float(570*seconds/rows[0][3])
        svg.extend([f'<text x="48" y="{y+33}">{rate} Mbps</text>',f'<rect x="230" y="{y}" rx="5" width="{width}" height="48" fill="#2ce3f4"/>',f'<text x="{247+width}" y="{y+33}" fill="#ffa43a">{seconds} s</text>'])
    svg+=['<text x="48" y="415" font-size="20">Same file | No overhead, losses or compression | Not a benchmark</text></g></svg>']
    (out/'chart.svg').write_text('\n'.join(svg),encoding='utf-8')
    print('Folder:',out)
    return out

if __name__=='__main__':
    run(int(sys.argv[1]) if len(sys.argv)>1 else 12500000)
