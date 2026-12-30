
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,story_cart as M
from ink import cairo,W,H
o=[]
for t in sys.argv[2:]:
    z=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(z); M.THUMB(c) if t=="thumb" else M.frame(c,float(t)); z.flush(); a=np.frombuffer(bytes(z.get_data()),np.uint8).reshape(H,W,4)[...,:3]
    if len(sys.argv)==3: cv2.imwrite(sys.argv[1],a,[1,94]); sys.exit()
    o.append(cv2.resize(a,(360,640),interpolation=cv2.INTER_AREA))
while len(o)%6: o.append(np.zeros((640,360,3),np.uint8))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+6]) for i in range(0,len(o),6)]))
