# photos (Wikimedia Commons, licences libres) -> images 1920x1080. usage : python3 prep.py <dossier des originaux>
import re,sys
src=open('../S02_labas/prep.py').read(); exec(src[:src.index("CO=")])
L=[
 (scene,'ebba.jpg','p_ebba',dict(x=.3,h=1.75,y=.12)),
 (scene,'ebba.jpg','p_ebba2',dict(x=.7,h=1.0,y=0)),
 (cadre,'brux.jpg','p_brux',dict(x=.5,h=.86)),
 (plein,'brux.jpg','p_brux2',dict(c=(.5,.12))),
 (scene,'roissy.jpg','p_roissy',dict(x=.68,h=1.25,y=.2)),
 (cadre,'foret.jpg','p_foret',dict(x=.66,h=.82,crop=(.12,.12,.78,.95))),
 (plein,'sala1.jpg','p_sala1',dict(c=(.5,.45))),
 (plein,'rungis1.jpg','p_rungis1',dict(c=(.5,.4))),
 (plein,'rungis3.jpg','p_rungis3',{}),
 (plein,'bir1.jpg','p_bir1',{}),(plein,'bir2.jpg','p_bir2',{}),(plein,'bir3.jpg','p_bir3',{}),(plein,'bir4.jpg','p_bir4',{}),
 (scene,'strom.jpg','p_strom',dict(x=.7,h=1.3,y=.1)),
 (cadre,'brit.jpg','p_brit',dict(x=.68,crop=(0,0,1,.72))),
 (cadre,'youss.jpg','p_youss',dict(x=.62)),(cadre,'sopr.jpg','p_sopr',dict(x=.62)),

]
for f,s,o,k in L:
    try: f(s,o,**k)
    except Exception as e: print('✗',s,str(e)[:80])
Image.open('../S02_labas/assets/p_celine.jpg').save('assets/p_celine.jpg',quality=92)
# p_aya : photo envoyée par le créateur (droits réservés, absente du dépôt) : cadre('aya.jpg','p_aya',x=.72,h=.84,crop=(.22,.13,.76,.71))
