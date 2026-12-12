import re,glob
for f in glob.glob("*.html"):
    s=open(f,encoding="utf-8").read()
    found=re.findall(r'[A-Za-z]:\\[^\s"<]*', s)
    if found:
        print(f)
        for m in set(found): print("   ", m)
