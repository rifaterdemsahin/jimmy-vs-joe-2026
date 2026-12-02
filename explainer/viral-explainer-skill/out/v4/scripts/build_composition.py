"""Build v4 index.html (HyperFrames hybrid composition with clip transitions & cue-timed B-roll)."""
import json, pathlib, re, subprocess as _sp2, sys

root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "scripts"))
from scenes import S  # noqa: E402

vo = {s["id"]: s for s in json.load(open(root / "scripts/vo.json"))}
dur = json.load(open(root / "assets/vo.durations.json"))

VO_LEAD = 0.55
GAP = 1.15
OVERLAP = 1.0
END_HOLD = 2.5
VO_VOL = 0.68

RULES = ["SKILLS", "ATTENTION", "SILENCE", "PLAY"]


def tracker(rule):
    if not rule:
        return ""
    pills = "".join(
        f'<span class="pill{" on" if rule == 5 or i + 1 == rule else (" done" if i + 1 < rule else "")}">'
        f'{i + 1} {n}</span>'
        for i, n in enumerate(RULES)
    )
    return f'<div class="tracker">{pills}</div>'


T, N, D = {}, {}, {}
t = 0.0
for i, s in enumerate(S):
    sid = s["id"]
    T[sid] = round(t, 2)
    last = i == len(S) - 1
    if s.get("clip_video"):
        cd = s["clip_dur"]
        N[sid] = cd
        D[sid] = round(cd + OVERLAP, 2)
        t += cd
    else:
        n = dur[sid]
        N[sid] = n
        D[sid] = round(VO_LEAD + n + GAP + (END_HOLD if last else OVERLAP), 2)
        t += VO_LEAD + n + GAP

total = round(T[S[-1]["id"]] + D[S[-1]["id"]], 2)


def _norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def cue_time(sid, c):
    if isinstance(c, str) and c.startswith("w:"):
        target, _, nth = c[2:].partition("#")
        nth = int(nth or 1)
        toks = vo[sid]["text"].split()
        idx = [k for k, w in enumerate(toks) if _norm(w) == _norm(target)]
        if len(idx) >= nth:
            return round(VO_LEAD + idx[nth - 1] / max(len(toks), 1) * N[sid], 2)
        print(f"  ! cue word '{target}' not found in {sid}; using 0.5", flush=True)
        c = 0.5
    return round(VO_LEAD + float(c) * N[sid], 2)


WIPE_VIDEOS = []


def media_elems(s, i):
    sid = s["id"]
    if s.get("clip_video"):
        src = s["clip_video"]
        cd = s["clip_dur"]
        if i > 0:
            WIPE_VIDEOS.append((f"#v{sid}", T[sid]))
        return f'<video id="v{sid}" class="clip media" src="{src}" data-start="{T[sid]}" data-duration="{cd}" data-track-index="{40 + i % 2}" data-has-audio="true" playsinline></video>'
    m = s.get("media")
    if not m:
        return ""
    mp4 = root / (m.get("src") or f"assets/media/{sid}.mp4")
    if not mp4.exists():
        return ""
    last = mp4.with_suffix(".last.jpg")
    if not last.exists():
        _sp2.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", str(mp4), "-frames:v", "1", "-q:v", "3", str(last)], check=True)
    vlen = round(
        float(_sp2.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                       capture_output=True, text=True, check=True).stdout) - 0.1,
        2,
    )
    rel_mp4 = mp4.relative_to(root).as_posix()
    rel_last = last.relative_to(root).as_posix()
    if m["kind"] == "frame":
        x, y, w, h = m["rect"]
        clip = f"clip-path:inset({y}px {1920 - x - w}px {1080 - y - h}px {x}px round 28px)"
        offset = cue_time(sid, m["start_at"]) if m.get("start_at") else 0.5
        t0 = round(T[sid] + offset, 2)
        end = T[sid] + D[sid]
        vd = min(vlen, max(round(end - t0, 2), 0.5))
        out = f'<video id="v{sid}" class="clip media" src="{rel_mp4}" data-start="{t0}" data-duration="{vd}" data-track-index="{40 + i % 2}" muted playsinline style="{clip}"></video>'
        if end - (t0 + vd) > 0.05:
            out += f'\n<div id="h{sid}" class="clip mediahold" data-start="{round(t0 + vd, 2)}" data-duration="{round(end - t0 - vd, 2)}" data-track-index="{42 + i % 2}" style="background-image:url({rel_last});{clip}"></div>'
        return out
    t0 = T[sid]
    end = T[sid] + D[sid]
    vd = min(vlen, round(D[sid], 2))
    out = f'<video id="v{sid}" class="clip media" src="{rel_mp4}" data-start="{t0}" data-duration="{vd}" data-track-index="{40 + i % 2}" muted playsinline></video>'
    if end - (t0 + vd) > 0.05:
        out += f'\n<div id="h{sid}" class="clip mediahold" data-start="{round(t0 + vd, 2)}" data-duration="{round(end - t0 - vd, 2)}" data-track-index="{42 + i % 2}" style="background-image:url({rel_last})"></div>'
    return out


sections, audios = [], []
for i, s in enumerate(S):
    sid = s["id"]
    is_bg_video = bool(s.get("clip_video")) or (s.get("media", {}).get("kind") == "bg")
    cls = "scene clip dark" if s["dark"] else "scene clip"
    extra_style = ' style="background:transparent"' if is_bg_video else ""
    kick_html = f'<div class="kick">{s["kick"]}</div>' if s["kick"] else ""
    sections.append(
        f'<section id="{sid}" class="{cls}"{extra_style} data-start="{T[sid]}" data-duration="{D[sid]}" data-track-index="{i % 2}" data-track-kind="graphics" data-hold="true">\n'
        f'{kick_html}{s["html"].strip()}{tracker(s.get("rule", 0))}\n</section>'
    )
    if not s.get("clip_video"):
        audios.append(
            f'<audio id="vo{sid[1:]}" class="clip" src="assets/vo-{sid[1:]}.wav" data-start="{round(T[sid] + VO_LEAD, 2)}" '
            f'data-duration="{N[sid]}" data-track-index="{20 + i % 2}" data-volume="{VO_VOL}"></audio>'
        )

_ordered = []
for i, s in enumerate(S):
    m = media_elems(s, i)
    if m and (s.get("clip_video") or s.get("media", {}).get("kind") == "bg"):
        _ordered.append(m)
        _ordered.append(sections[i])
    elif m:
        _ordered.append(sections[i])
        _ordered.append(m)
    else:
        _ordered.append(sections[i])
sections = _ordered

js = []
for s in S:
    sid = s["id"]
    js.append(f"tl=SC.{sid};")
    for sel, kind, frac, extra in s["anims"]:
        at = cue_time(sid, frac)
        full = f"#{sid} {sel}"
        if kind == "fade" and extra:
            js.append(f"fade({json.dumps(full)},{at},{extra});")
        elif kind == "to":
            js.append(f"tl.to(q({json.dumps(full)}),{json.dumps(extra)},{at});")
        else:
            js.append(f"{kind}({json.dumps(full)},{at});")

wipe_js = "\n".join(
    f'master.fromTo({json.dumps(sel)},{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.1,ease:"power2.inOut"}},{wt});'
    for sel, wt in WIPE_VIDEOS
)

# Build full-length ducked music bed if assets/media/music_bed.wav exists
bgm_src = root / "assets/media/music_bed.wav"
bgm_full = root / "assets/media/music_bed_full.wav"
if bgm_src.exists():
    clip_wins = [(T[s["id"]], T[s["id"]] + s["clip_dur"]) for s in S if s.get("clip_video")]
    vol_expr = "*".join([f"if(between(t,{a:.2f},{b:.2f}),0,1)" for a, b in clip_wins]) if clip_wins else "1"
    _sp2.run(
        ["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", str(bgm_src),
         "-t", str(total), "-af", f"volume='{vol_expr}':eval=frame,afade=t=in:st=0:d=1.5,afade=t=out:st={max(total-2.0,0):.2f}:d=2.0",
         str(bgm_full)],
        check=True,
    )
    audios.append(
        f'<audio id="bgm" class="clip" src="assets/media/music_bed_full.wav" data-start="0" data-duration="{total}" data-track-index="30" data-volume="0.16"></audio>'
    )

(root / "assets/vo.starts.json").write_text(
    json.dumps({s["id"]: round(T[s["id"]] + VO_LEAD, 2) for s in S if not s.get("clip_video")})
)
CSS = open(root / "scripts/composition.css").read()

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1920, height=1080">
<!-- GENERATED by scripts/build_composition.py -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
{chr(10).join(sections)}
{chr(10).join(audios)}
</div>
<script>
window.__timelines=window.__timelines||{{}};
const master=gsap.timeline({{paused:true}});
let tl=master;
const q=s=>Array.from(document.querySelectorAll(s));
const T={json.dumps(T)};
const N={json.dumps(N)};
const D={json.dumps(D)};
const ids=Object.keys(T);
const SC={{}};
ids.forEach(id=>{{SC[id]=gsap.timeline()}});
const rise=(s,at)=>tl.from(q(s),{{opacity:0,y:50,duration:.8,ease:"power3.out"}},at);
const riseX=(s,at)=>tl.from(q(s),{{opacity:0,x:80,duration:.8,ease:"power3.out"}},at);
const fade=(s,at,d)=>tl.from(q(s),{{opacity:0,duration:d||1,ease:"power2.out"}},at);
const pop=(s,at)=>tl.from(q(s),{{scale:0,transformOrigin:"50% 50%",duration:.6,ease:"back.out(2)"}},at);
const grow=(s,at)=>tl.from(q(s),{{scaleY:0,transformOrigin:"50% 100%",duration:1.2,ease:"power3.out"}},at);
ids.forEach((id,i)=>{{
  const t=T[id];
  if(i>0) master.fromTo("#"+id,{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.1,ease:"power2.inOut"}},t);
}});
{wipe_js}
{chr(10).join(js)}
ids.forEach(id=>{{master.add(SC[id],T[id])}});
window.__timelines["main"]=master;
</script>
</body>
</html>
"""
(root / "index.html").write_text(html)
scenes = [
    {"id": s["id"], "start": T[s["id"]], "label": f'{i+1:02d} · {vo[s["id"]]["label"] if s["id"] in vo else s["id"].upper() + " (Podcast Clip)"}'}
    for i, s in enumerate(S)
]
(root / "scenes.json").write_text(json.dumps({"total": total, "scenes": scenes}, indent=1))
print("total", total, "s")
