exec(open('reportreview.py').read().split('v=cq.importers')[0])
u=cq.importers.importStep(str(out/'DD15 - captive front cover.step')).val()
out=root/'outputs/DownDraft16'
v=cq.importers.importStep(str(out/'DD16 - wave cover.step')).val()
m=mk(37)
fig=plt.figure(figsize=(11.2,7.25),facecolor='#f2f5f8')
def label(x,y,t,size=12,col='#182e42',weight='bold',ha='left'):
 fig.text(x,y,t,weight=weight,fontsize=size,va='center',ha=ha,color=col)
label(.04,.942,'DownDraft 4010    /    V16 rear view',21)
label(.04,.889,'Both lower screw seats now blend into the cover. The opening outside each seat fits around the duct.',11,weight='normal')
a=fig.add_axes([.04,.485,.92,.37])
a.imshow(Image.open('final16Rear.png'));a.set_ylim(790,187);a.set_axis_off()
for i in [0,1,2]:
 x=.04+.312*i
 label(x,.446,['V15   /   Original seat','V16   /   Rounded support','V16   /   With duct fitted'][i],11.5)
 ax=fig.add_axes([x,.112,.293,.309],facecolor='#ffffff')
 ax.set(xlim=(22.15,9.2),ylim=(14,22.85),aspect='equal',xticks=[],yticks=[])
 for f in ax.spines.values():f.set_visible(False)
 cadsect([u,v,v][i],-19.3,ax,'#fc854e','#963f26')
 if i==2:meshsect(m,-19.3,ax,'#415b74','#142943')
label(.04,.072,'Sections through the left mount as viewed from behind. Orange is the cover. Blue is the existing 4010 duct.',10.4,weight='normal')
label(.04,.036,'Main wall thickness  1.05 → 1.20 mm      /      Minimum wall at the tapered end  0.90 → 1.02 mm      /      Bore  Ø3.30 mm',9.4)
fig.savefig(out/'V16 mounting detail.png',dpi=180);fig.savefig('review16.png',dpi=90)
