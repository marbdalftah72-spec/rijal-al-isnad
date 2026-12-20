import re, sys, html as ihtml
def extract(path):
    h = open(path, encoding='utf-8').read()
    # drop scripts/styles
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S)
    h = re.sub(r'<style.*?</style>', ' ', h, flags=re.S)
    t = re.sub(r'<[^>]+>', '\n', h)
    t = ihtml.unescape(t)
    lines = [ln.strip() for ln in t.split('\n')]
    lines = [ln for ln in lines if ln]
    return lines
if __name__ == '__main__':
    lines = extract(sys.argv[1])
    for i, ln in enumerate(lines):
        print(i, ln)
