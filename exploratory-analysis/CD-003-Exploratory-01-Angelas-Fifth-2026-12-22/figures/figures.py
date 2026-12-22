"""Run here with Python, NumPy and Matplotlib. All plotted results are analytic."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
import numpy as np
mpl.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'svg.fonttype':'none','mathtext.fontset':'dejavusans','axes.unicode_minus':True})
ink='#15273F';teal='#00746B';purple='#713BA4';mut='#435875';grid='#D9E2EC'; pale='#F1F5F9'
pdf=PdfPages('Angelas-Fifth-Figures.pdf')
def tx(x,y,msg,size=13,col=ink,bold=False,ha='left',**kw):
    f.text(x,y,msg,fontsize=size,color=col,weight='bold' if bold else 'normal',ha=ha,va='center',**kw)
def line(x,X,y,c=grid,w=1):
    f.add_artist(Line2D([x,X],[y,y],transform=f.transFigure,color=c,lw=w))
def page(i,title,desc):
    global f
    f=plt.figure(figsize=(9,7.7),facecolor='white')
    tx(.055,.948,'CROSSING DYNAMICS    /    ANGELA’S FIFTH',11,teal,True)
    tx(.945,.948,'FIGURE  0'+str(i),11,mut,True,'right')
    line(.055,.945,.912)
    tx(.055,.852,title,23,ink,True)
    tx(.055,.783,desc,13,mut)
    line(.055,.945,.085)
    tx(.055,.044,'Angela South  ·  Casper Lightborne (ChatGPT)  ·  22 Dec 2026',10,mut)
    tx(.945,.044,'Exploratory analysis    •    External review pending',10,mut,False,'right')
def finish(name):
    pdf.savefig(f)
    for fmt in ['svg','pdf','png']:
        f.savefig(name+'.'+fmt,dpi=300)
    plt.close(f)
page(1,'Where the third derivative vanishes','At a 120° kick, each side has one zero. The sign of the lag selects the side.')
a=f.add_axes([.138,.31,.795,.365])
x=np.linspace(-1,1,1001)
t=1/np.sqrt(3)
for sign,c,style,label in [(-1,purple,'-','Left − baseline'),(1,teal,'--','Right − baseline')]:
    a.plot(x,-(np.sqrt(3)*x+sign)**2/4,style,lw=3,color=c,label=label)
    z=-sign*t
    a.vlines(z,-2,0,color=c,lw=1,ls=':')
    a.plot(z,0,'o' if sign==-1 else 's',ms=9,color=c,clip_on=False)
a.set(ylim=(-2,.07),xlim=(-1,1))
a.set_xticks([-1,-t,0,t,1],['−1','−1/√3','0','+1/√3','1'])
a.set_yticks([-2,-1.5,-1,-.5,0])
a.tick_params(labelsize=12,colors=mut,length=0,pad=7)
a.set_axisbelow(True);a.grid(axis='y',color=grid)
for s in a.spines.values():s.set_visible(False)
a.legend(loc='lower center',ncol=2,frameon=False,fontsize=12,bbox_to_anchor=(.5,-.01))
a.set_xlabel('Lag parameter λ',fontsize=13,color=ink,labelpad=6)
a.set_ylabel(r'$D^{(3)}(0)\,/\,[\sqrt{3}(1-\kappa)]$',fontsize=14,color=ink,labelpad=9)
tx(.055,.172,'Each curve compares the unwrapped phase gap with the opposite-edge baseline.',12)
tx(.055,.123,'N = 12, m = 1. At λ = +1/√3 the left contrast first appears at fifth order.',12,mut)
finish('01-lag')
page(2,'Two cancellations add two orders','Each row shows the first nonzero derivative of the left gap contrast at t = 0.')
for X,title in [(.055,'Cancellation'),(.345,'Kick a'),(.485,'Lag λ'),(.737,'Derivative order')]:
    tx(X,.691,title,12,mut,True,'left' if X==.055 else 'center')
line(.055,.945,.652)
for j,(lab,ang,lag,order) in enumerate([('Neither','90°','2',3),('Source only','90°','1',4),('Slope only','90°','0',4),('Both','120°','1/√3',5)]):
    y=.59-.099*j
    tx(.055,y,lab,14,ink,True);tx(.345,y,ang,14,ha='center');tx(.485,y,lag,14,ha='center')
    line(.615,.875,y,grid,2)
    for n in range(3,6):
        X=.615+.13*(n-3)
        on=n==order
        f.add_artist(Line2D([X],[y],transform=f.transFigure,marker='o',ms=26 if on else 5,color=purple if on else '#B1C1D3',zorder=2))
        if on: tx(X,y,str(n),14,'white',True,'center',zorder=3)
    line(.055,.945,y-.05)
tx(.055,.195,'Source cancellation sets f(−a) = 0. Slope cancellation sets f′(a) = 0.',12)
tx(.055,.133,'Paired kick (−a, +a). N = 12, m = 1. Reference edge opposite the kick.',12,mut)
finish('02-cancellations')
page(3,'Distance shifts both orders together','At the tuned kick, moving the weak edge one step farther adds two orders.')
a=f.add_axes([.17,.32,.754,.39])
for m in [1,2,3]:
    y=4-m
    a.plot([2*m+1,2*m+3],[y,y],lw=3,color='#BCCADB')
    for n,c,marker,side in [(2*m+1,teal,'s','R'),(2*m+3,purple,'o','L')]:
        a.plot(n,y,marker,ms=13,color=c)
        a.text(n,y+.21,side+'  '+str(n),ha='center',fontsize=12,color=c,weight='bold')
a.set_xticks(range(3,10));a.set_yticks([3,2,1],['m = 1','m = 2','m = 3'])
a.set(xlim=(2.4,9.6),ylim=(.6,3.68))
a.set_axisbelow(True);a.grid(axis='x',color=grid)
a.tick_params(length=0,pad=7,labelsize=13,colors=mut)
for s in a.spines.values():s.set_visible(False)
a.set_xlabel('First nonzero derivative order relative to baseline',fontsize=13,labelpad=9,color=ink)
tx(.055,.175,'R = right. L = left. Distance m counts strong edges from the kick to the weak edge.',12)
tx(.055,.123,'Checked at N = 12, 16, 20 with a = 120° and λ = 1/√3. General proof under review.',12,mut)
finish('03-distance')
pdf.close()
