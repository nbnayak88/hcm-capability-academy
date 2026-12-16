#!/bin/sh
# Builds the deck (pptx, pdf, slide images) into the case deck folder. Run from the repo root.
set -e
C=HR06-ALM6-Architecting-Continuous-Learning-Mobility/10-HR06-UT-utilities/05-Ultimate/bootcamp/omnigrid-talent-intelligence
A=/tmp/deckassets; W=/tmp/deckwork; rm -rf $W; mkdir -p $A $W $C/deck/slides
cp /root/.claude/skills/synced/*/sla-brand/assets/sla-logo-512.png $A/
python3 - <<'P'
from PIL import Image
import numpy as np
for name,c1,c2 in (('bg_content.jpg',(14,41,15),(43,90,20)),('bg_divider.jpg',(11,31,12),(79,154,30)),('bg_cover.jpg',(8,24,10),(43,90,20))):
    w,h=1600,900; x=np.linspace(0,1,w)[None,:]; y=np.linspace(0,1,h)[:,None]; t=(x*0.6+y*0.4)
    a=np.array(c1,float)[None,None,:]*(1-t[...,None])+np.array(c2,float)[None,None,:]*t[...,None]
    Image.fromarray(a.astype('uint8')).save('/tmp/deckassets/'+name,quality=92)
import json,sys; sys.path.insert(0,'scripts/hr06-ti')
import deck_content_ti as d
json.dump({'title':'OmniGrid Talent Intelligence Topic Deck','footer':d.FOOT,'slides':d.S},open('/tmp/deckwork/deck.json','w'))
P
NODE_PATH=$(npm root -g) node scripts/hr06-ti/build_deck.js $W/deck.json $C/deck/omnigrid-ti-case-deck.pptx $A
soffice --headless --convert-to pdf --outdir $W "$PWD/$C/deck/omnigrid-ti-case-deck.pptx" >/dev/null 2>&1
cp $W/omnigrid-ti-case-deck.pdf $C/deck/
rm -f $C/deck/slides/*.jpg
pdftoppm -r 80 -jpeg -jpegopt quality=72 $W/omnigrid-ti-case-deck.pdf $W/s
for f in $W/s-*.jpg; do b=$(basename $f .jpg); cp $f $C/deck/slides/s${b#s-}.jpg; done
