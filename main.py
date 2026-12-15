#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe (<=1000 chars)."""
import os

ENTRY = """MAYA:ONE FORMULA,SAME FACE
FACE LOCK:Maya32 oval,soft jaw,high cheeks;almond brown eyes gap=1eye;straight thick brows;narrow nose round tip;small mouth full lower lip;warm-olive skin pores mole L-cheek;black wavy shoulder hair centre-part low hairline
STYLE+LIGHT LOCK:photoreal editorial 85mm;teal/amber/cream only;fine grain matte skin;key45L soft rimR low-contrast shadow 4200K warm
TEMPLATE:FACE+STYLE+[POSE:stand relaxed]+[WARDROBE:cream knit no-logo]+[CAMERA:eye-level med-close]+[SCENE:warm wall] swap slots only;new person=rewrite FACE only
S1 cafe:Maya same-face teal/amber/cream keyL/rimR4200K seated+cup smile
S2 street:Maya same-face teal/amber/cream keyL/rimR4200K walking cream coat 3/4
S3 studio:Maya same-face teal/amber/cream keyL/rimR4200K arms-crossed close-up
CHECK pass:no likeness drift;eyes shape/gap,mole/brow/nose/mouth same;hands 5 fingers;light L;no hue creep;grain even no plastic.Fail=regen 1 slot
NEG:new face,filter,extra fingers,flash,neon,cartoon,text
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
