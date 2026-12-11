"""EP02 posting cut: part-1 voice only (ends after the $1B line), then the end card."""
from ep02_dollar_shave import *
import ep02_dollar_shave as _e


def END(ctx, t, T, d):
    end_card(ctx, t, T)


SCENES = _e.SCENES[:5] + [("end", END, 5.2)]
SCENES[4] = ("s5", _e.S5, 48.75 - 35.9)
SFX = [x for x in _e.SFX if x[0] < 48.5] + [(48.6, "whoosh", 1, .4), (49.3, "ding", .7, 1760)]
