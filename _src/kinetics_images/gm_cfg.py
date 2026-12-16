"""Shared config builder for the generic-medicine explainers (cover + key-takeaways picture, EN + BN)."""
from kchart import *
from photo_common import L, EB, TOP, lab_css

def recipe(head, kw_bg, kw_col, kick_col, line_col, badge_bg, byline_bg, edge):
    r = f""".title{{color:{head}}} .title i{{color:{kw_col};background:{kw_bg};padding:0 .12em;border-radius:.14em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.kick{{color:{kick_col}}} .kick:before{{background:{line_col}}} .badge{{background:{badge_bg};color:#fff;border-radius:50%}} .li{{--lc:{edge}}}
.byline{{background:{byline_bg};border-left:6px solid {edge}}} body.bn .byline{{font-family:HS;font-weight:700}}"""
    return r + lab_css(edge)

def build(cover, take, bg, a=24):
    cfg = {"cover": dict(kind="photo", bg=bg, a=a, pw=560, byline=True, foot=False, ts=(80, 84), **cover),
           "takeaways": dict(kind="photo", bg="on-takeaways", a=34, pw=640, ts=(62, 62), **take)}
    return cfg
