"""Matches script phrases to the voice. usage: align.py <folder>  (folder holds raw.wav and lines.txt: one script paragraph per line, every word in Sinhala letters, phrases ending in . , or ?). Writes ph.json = start time of each phrase per line."""
import sys
D=sys.argv[1]
import re,json,subprocess
P=[tuple(map(float,m)) for m in re.findall(r'speech\s+([\d.]+) -\s+([\d.]+)',subprocess.run(['python3','engine/build.py','pauses',D+'/raw.wav'],capture_output=True,text=True).stdout)]
ph=[];le=[]
for i,l in enumerate(open(D+'/lines.txt')):
    q=re.findall(r'[^.,?]+[.,?]',l.strip())
    for k,t in enumerate(q): ph.append((i,t.strip(),k==len(q)-1))
def syl(t):
    t=t.replace('\u200d',''); n=0
    for j,ch in enumerate(t):
        o=ord(ch)
        if 0xD85<=o<=0xD96: n+=1
        if 0xD9A<=o<=0xDC6: n+=not(j+1<len(t) and ord(t[j+1])==0xDCA)
    return n*.88+.6
S=[syl(p[1]) for p in ph]; tot=sum(b-a for a,b in P); r=tot/sum(S); n=len(ph); m=len(P); INF=1e9
print('rate',r,n,m)
C=[[INF]*(m+1) for _ in range(n+1)]; B={}; C[0][0]=0
for i in range(n):
    for j in range(m):
        if C[i][j]>=INF: continue
        for di in range(1,5):
            if i+di>n: break
            e=r*sum(S[i:i+di]); cr=sum(ph[i+k][2] for k in range(di-1))
            for dj in range(1,9):
                if j+dj>m: break
                d=sum(P[j+k][1]-P[j+k][0] for k in range(dj)); gin=[P[j+k+1][0]-P[j+k][1] for k in range(dj-1)]
                gap=P[j+dj][0]-P[j+dj-1][1] if j+dj<m else 1
                c=C[i][j]+(d-e)**2/(.10*e+.05)+.35*(di-1)+6*cr+sum(max(0,g-.18)*5 for g in gin)-(min(gap,.7)*(3 if ph[i+di-1][2] else 1))
                if c<C[i+di][j+dj]: C[i+di][j+dj]=c; B[i+di,j+dj]=(i,j)
i,j=n,m; R=[]
while i: a,b=B[i,j]; R.append((a,i,b,j)); i,j=a,b
R=R[::-1]; st=[0]*n
for a,b,x,y in R:
    s0,s1=P[x][0],P[y-1][1]; e=r*sum(S[a:b]); u=s0
    for k in range(a,b): st[k]=round(u,2); u+=(s1-s0)*S[k]/sum(S[a:b])
    print(f"L{ph[a][0]:2d} ch{x}-{y-1} {s0:.2f}-{s1:.2f} d={s1-s0:.2f} exp={e:.2f}", ' | '.join(p[1] for p in ph[a:b]))
Ls=[[] for _ in range(1+max(p[0] for p in ph))]
for k,p in enumerate(ph): Ls[p[0]].append(st[k])
json.dump(Ls,open(D+'/ph.json','w'))
