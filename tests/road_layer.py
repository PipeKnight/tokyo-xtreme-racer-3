"""Replay comparison for the indexed road layer. See README for the capture recipe."""
from argparse import ArgumentParser
from pathlib import Path
from statistics import mean

BOXES = {'far':(160,265,267,300), 'road':(20,343,138,414),
         'line':(156,308,265,364), 'sign':(387,156,433,217),
         'car':(293,267,349,328), 'map':(147,98,207,195), 'hud':(167,386,230,422)}


def read(folder, n):
    """Integrate one native pixel with its center on the integer sample."""
    width, height = 640*n, 448*n
    weights = [(0,1)] if n == 1 else [(i,1 if abs(i)==3 else 2) for i in range(-3,4)]
    if n not in (1,6):
        raise ValueError('Expected native or 6x')
    kernel = [(3*(y*width+x),a*b) for x,a in weights for y,b in weights]
    total = sum(v for _,v in kernel)
    result = {k:[] for k in BOXES}
    for frame in range(12502,12509):
        path = folder / f'frame_{frame:05}.ppm'
        magic, size, cap, data = path.read_bytes().split(b'\n',3)
        if (magic,size,cap,len(data)) != (b'P6', f'{width} {height}'.encode(), b'255', width*height*3):
            raise ValueError(f'Unexpected image format or scale at {path}')
        for k,(x0,y0,x1,y1) in BOXES.items():
            samples = []
            for y in range(y0,y1):
                for x in range(x0,x1):
                    pos = (width*y+x)*n*3+1
                    acc = sum(data[pos+i]*v for i,v in kernel)
                    samples.append((acc+total//2)//total)
            result[k].append(samples)
    return result


def error(reference, clip):
    delta = [[b-a for a,b in zip(u,v,strict=True)] for u,v in zip(reference,clip,strict=True)]
    spatial = mean(x*x for row in delta for x in row)**0.5
    temporal = mean(abs(x-y) for a,b in zip(delta,delta[1:]) for x,y in zip(a,b))
    return spatial,temporal


def check(reference, before, after):
    for k in ('road','line','far'):
        a,b = [error(reference[k],clip[k]) for clip in (before,after)]
        print(k,'rms %.3f -> %.3f, temporal MAE %.3f -> %.3f'%(a[0],b[0],a[1],b[1]))
        if not (b[0]<a[0] and b[1]<a[1]):
            raise ValueError(f'No improvement in {k}')
    for k in ('sign','map','car'):
        if before[k]!=after[k]:
            raise ValueError(f'Control crop changed in {k}')
    # Asphalt is visible through this overlay. Compare bright labels only.
    labels = [(a,b) for u,v in zip(before['hud'],after['hud'],strict=True)
              for a,b in zip(u,v,strict=True) if max(a,b)>=120]
    if not labels or any(a!=b for a,b in labels):
        raise ValueError('Missing or changed HUD labels')
    print(len(labels),'bright overlay samples unchanged')


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    for name in ('reference6','before1','after1'):
        cli.add_argument(name,type=Path)
    opt = cli.parse_args()
    check(read(opt.reference6,6), read(opt.before1,1), read(opt.after1,1))
