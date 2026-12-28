# Le « 9 » est coupé au bord du volet sur la vraie photo : on lui rend son arrondi (à lancer une fois après horloges.py)
convert h29.png \( -size 560x620 xc:none -fill '#F6F0DC' -draw "path 'M 425,133 C 492,140 521,192 512,240 L 482,346 L 455,336 L 470,200 Z'" -draw "path 'M 478,356 L 455,440 C 444,480 420,500 385,506 L 425,430 L 450,347 Z'" -blur 0x1 \) -geometry +1080+850 -composite h29r.png
