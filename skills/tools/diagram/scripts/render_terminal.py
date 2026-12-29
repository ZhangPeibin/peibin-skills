"""Read a JSON flow or sequence from stdin, or check plain text with --check."""
import argparse
import json
import sys
import unicodedata as u

def width(text):
    if any(u.category(c) in ('Cc','Cf','Cs') for c in text):
        raise ValueError('Remove control characters and joined emoji')
    return sum(0 if u.category(c) in ('Mn','Me') else
               2 if u.east_asian_width(c) in 'WF' else 1 for c in text)

def pad(s, n):
    return s + ' ' * (n - width(s))

def render(data, limit):
    kind, rows = data['type'], data['items']
    if not isinstance(rows, list) or not rows:
        raise ValueError('Expected a non-empty items array')
    def label(s):
        return isinstance(s,str) and s.strip()
    if kind == 'flow' and all(map(label, rows)):
        n = max(map(width, rows))
        for i, s in enumerate(rows):
            if i:
                yield ' ' * ((n+4)//2) + '↓'
            yield '┌' + '─'*(n+2) + '┐'
            yield '│ ' + pad(s,n) + ' │'
            yield '└' + '─'*(n+2) + '┘'
    elif kind == 'sequence' and all(isinstance(r,list) and len(r)==3 and all(map(label,r)) for r in rows):
        left, right = [max(width(r[j]) for r in rows) for j in (0,1)]
        for a,b,msg in rows:
            line = pad(a,left) + ' ──→ ' + pad(b,right) + '  ' + msg
            if width(line) > limit:
                yield a + ' → ' + b
                yield '  ' + msg
            else:
                yield line
    else:
        raise ValueError('Expected flow labels or sequence triples')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--width', type=int, default=80)
    p.add_argument('--check', action='store_true')
    args = p.parse_args()
    try:
        lines = sys.stdin.read().splitlines() if args.check else list(render(json.load(sys.stdin),args.width))
        if not lines:
            raise ValueError('Empty diagram')
        for i,line in enumerate(lines,1):
            if width(line)>args.width:
                raise ValueError(f'Line {i} exceeds {args.width} columns. Shorten labels or split diagram.')
        if not args.check:
            print('\n'.join(lines))
    except (KeyError,TypeError,ValueError) as exc:
        p.error(str(exc))

if __name__ == '__main__':
    main()
