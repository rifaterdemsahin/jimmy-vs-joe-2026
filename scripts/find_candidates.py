#!/usr/bin/env python3
"""Phase 3: Keyword scan over data/transcript/episode.txt (±45s merged windows)
plus structured curated candidate catalog written to data/candidates.json.
Usage:
  python3 scripts/find_candidates.py --scan   # print keyword hit windows
  python3 scripts/find_candidates.py          # run keyword scan + write data/candidates.json
"""
import argparse
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
EPISODE_TXT = ROOT / "data" / "transcript" / "episode.txt"
CANDIDATES_JSON = ROOT / "data" / "candidates.json"

TOPIC_PATTERNS = {
    "ai": re.compile(
        r"\b(ai|artificial intelligence|chatgpt|gpt|claude|gemini|grok|robot\w*|algorithm\w*|automation\w*|machine\w*|agi|superintelligence|deepfake\w*|tech\w*|jobs?|llm\w*|computer\w*)\b",
        re.IGNORECASE,
    ),
    "social_media": re.compile(
        r"\b(social media|instagram|tiktok|twitter|x|youtube|facebook|phones?|screens?|scroll\w*|likes|followers|feed|online|internet|cancel\w*|outrage|memes?|web|tablet\w*)\b",
        re.IGNORECASE,
    ),
    "addiction": re.compile(
        r"\b(addict\w*|sober|sobriety|drink\w*|alcohol\w*|drugs?|gambl\w*|porn|dopamine|habits?|vices?|compulsion\w*|rehab|aa|quit\w*|fentanyl|opioid\w*|meth|heroin|booze)\b",
        re.IGNORECASE,
    ),
    "passion": re.compile(
        r"\b(passion\w*|love what you do|purpose|meaning|work ethic|discipline\w*|craft|obsess\w*|calling|joy|gigs?|touring|practic\w*|writ\w* jokes?|happiness|curious|play\w*|attention|flow state)\b",
        re.IGNORECASE,
    ),
}


def sec_to_hms(sec: float) -> str:
    s_i = int(sec)
    return f"{s_i // 3600:02d}:{(s_i % 3600) // 60:02d}:{s_i % 60:02d}"


def hms_to_sec(hms: str) -> float:
    h, m, s = [int(x) for x in hms.split(":")]
    return float(h * 3600 + m * 60 + s)


def parse_episode_txt():
    lines = []
    for ln in EPISODE_TXT.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\[(\d{2}:\d{2}:\d{2})\]\s*(.*)$", ln)
        if m:
            lines.append((hms_to_sec(m.group(1)), m.group(1), m.group(2)))
    return lines


def keyword_windows(lines, pad=45.0):
    hits_by_topic = {k: [] for k in TOPIC_PATTERNS}
    for sec, hms, txt in lines:
        for topic, pat in TOPIC_PATTERNS.items():
            if pat.search(txt):
                hits_by_topic[topic].append((max(0.0, sec - pad), min(10235.0, sec + pad)))

    merged = {}
    for topic, spans in hits_by_topic.items():
        if not spans:
            merged[topic] = []
            continue
        spans.sort()
        cur_s, cur_e = spans[0]
        out = []
        for s, e in spans[1:]:
            if s <= cur_e:
                cur_e = max(cur_e, e)
            else:
                out.append((cur_s, cur_e))
                cur_s, cur_e = s, e
        out.append((cur_s, cur_e))
        merged[topic] = out
    return merged


# Curated candidates extracted from reading all keyword windows + full 10-minute transcript chunks
RAW_CANDIDATES = [
    # --- AI ---
    {
        "id": "ai_01",
        "topics": ["ai"],
        "speaker": "jimmy",
        "quote": "It's all powerful, all knowing, it can create miracles and it lives in a cloud. Now am I talking about God or AI?",
        "start_s": 578.0,
        "end_s": 595.0,
        "context": "Comparing humanity creating God in our image to building AI in the cloud.",
        "auto_caption_text": "I'm going to describe something to you. It's all powerful, all knowing, it can create miracles and it lives in a cloud. [laughter] Now am I talking about God or AI?",
        "include": True,
    },
    {
        "id": "ai_02",
        "topics": ["ai"],
        "speaker": "jimmy",
        "quote": "The search for AGI strikes me as a similar kind of thing, right? You're searching for the last invention, the last thing that you'll ever need.",
        "start_s": 1560.0,
        "end_s": 1578.0,
        "context": "Comparing the race for AGI to gain-of-function research as a knife-edge risk.",
        "auto_caption_text": "the search for AGI strikes me as a similar kind of thing, right? The, the, the, you're searching for the, the last invention, the last thing that you'll ever need.",
        "include": True,
    },
    {
        "id": "ai_03",
        "topics": ["ai", "passion"],
        "speaker": "jimmy",
        "quote": "There's no such thing as the greatest of all time in comedy because it's about being yourself, being authentic. It's the opposite of what artificial intelligence is.",
        "start_s": 3622.0,
        "end_s": 3640.0,
        "context": "Explaining why authentic human comedy is the opposite of artificial intelligence.",
        "auto_caption_text": "There's no such thing as the greatest of all time in comedy because it's about being yourself, being authentic. It's the opposite of what artificial intelligence is, right?",
        "include": True,
    },
    {
        "id": "ai_04",
        "topics": ["ai"],
        "speaker": "jimmy",
        "quote": "AI is basically a covers band, right? The Beatles aren't worried about the Bootleg Beatles.",
        "start_s": 7326.0,
        "end_s": 7350.0,
        "context": "Describing how AI scrapes existing human creations rather than originating art.",
        "auto_caption_text": "AI is basically a covers band right? So AI is can take scrape stuff that's already been created by humans and it can give you back a a kind of a version of it right? So that's like a covers band like the Beatles aren't worried about the bootleg Beatles.",
        "include": True,
    },
    {
        "id": "ai_05",
        "topics": ["ai"],
        "speaker": "jimmy",
        "quote": "If you have a cookie cutter job that can be replaced by AI, that's terrible. What you want to be is non-fungible.",
        "start_s": 7408.0,
        "end_s": 7428.0,
        "context": "Contrasting left-brain routine tasks with right-brain human art and originality.",
        "auto_caption_text": "Like if you have a cookie cutter job that can be replaced by AI, that's terrible. What you want to be is non-fungible. You want to be like sui generis. You want to be a human being",
        "include": True,
    },
    {
        "id": "ai_06",
        "topics": ["ai"],
        "speaker": "jimmy",
        "quote": "A computer beating you at chess is easy, because chess is 4,000 years old. But to fold your shirts? No, because physical movement is 40 million years old.",
        "start_s": 7831.0,
        "end_s": 7860.0,
        "context": "Moravec's paradox: why hard intellectual tasks are easy for computers while basic physical tasks are hard.",
        "auto_caption_text": "the difficult stuff is easy and the easy stuff is difficult. Okay, so a computer beating you at chess is easy, right? Because chess is 4,000 years old. But to fold your shirts? No, because walking and physical movement and spatial is 40 million years old.",
        "include": True,
    },
    {
        "id": "ai_07",
        "topics": ["ai"],
        "speaker": "jimmy",
        "quote": "People are worried about losing their jobs. But the cost of operating an authoritarian regime like the Stasi has come down by five orders of magnitude.",
        "start_s": 7902.0,
        "end_s": 7926.0,
        "context": "Warning about AI lowering the cost of mass state surveillance.",
        "auto_caption_text": "People are worried about losing their jobs. Now, that's very serious. Don't get me wrong. But the cost of operating an authoritarian regime like the Stasi has come down by five orders of magnitude.",
        "include": True,
    },
    {
        "id": "ai_08",
        "topics": ["ai"],
        "speaker": "jimmy",
        "quote": "I don't mind AI for admin kind of stuff. But don't outsource any skill you're not comfortable losing.",
        "start_s": 8572.0,
        "end_s": 8586.0,
        "context": "Responding to Joe Rogan on humans integrating with electronics and AI.",
        "auto_caption_text": "I don't mind AI for admin kind of stuff. But like, don't outsource any skill you're not comfortable losing.",
        "include": True,
    },

    # --- SOCIAL MEDIA ---
    {
        "id": "social_01",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "Not giving a fuck what other people think about you is a superpower.",
        "start_s": 166.0,
        "end_s": 180.0,
        "context": "Discussing media criticism, online commentary, and audience capture.",
        "auto_caption_text": "Not giving a [ __ ] what other people think about you is a superpower.",
        "include": True,
    },
    {
        "id": "social_02",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "You laugh with other people. You don't really laugh on your own. You don't laugh looking at stuff on your phone.",
        "start_s": 3934.0,
        "end_s": 3950.0,
        "context": "Explaining why live comedy audiences beat solitary screen scrolling.",
        "auto_caption_text": "because you laugh with other people. You don't really laugh on your own. You don't laugh looking at stuff on your phone. You laugh when it's like when it when you're in the room with other people.",
        "include": True,
    },
    {
        "id": "social_03",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "The phone now is religion. The church used to ask for one hour a week. The phone is asking for four, five hours a day.",
        "start_s": 4840.0,
        "end_s": 4858.0,
        "context": "Comparing smartphone devotion to traditional church attendance.",
        "auto_caption_text": "the phone now is the is religion, right? And it the church used to ask for one hour a week. The phone is asking for four, five hours a day.",
        "include": True,
    },
    {
        "id": "social_04",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "If you post something, you're making an offering and then you see whether you get likes. And the like is the digital amen.",
        "start_s": 4855.0,
        "end_s": 4872.0,
        "context": "Describing social media posts and likes in religious terms.",
        "auto_caption_text": "If you if you post something, you're making a um an offering and then you see whether you get likes. And the like is the digital amen.",
        "include": True,
    },
    {
        "id": "social_05",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "Being famous on Instagram is like being rich in Monopoly. You want the real thing.",
        "start_s": 4875.0,
        "end_s": 4892.0,
        "context": "Comparing online clout to real-life human relationships.",
        "auto_caption_text": "Like being having friends online being being famous on Instagram is like being rich in Monopoly, right? You want the real thing. The the IRL.",
        "include": True,
    },
    {
        "id": "social_06",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "What are nets and webs? They're things that capture you.",
        "start_s": 7656.0,
        "end_s": 7672.0,
        "context": "Pointing out the literal metaphor inside 'the internet' and 'the world wide web'.",
        "auto_caption_text": "it's the nets and webs, right? That's what we're talking about, the internet, the world wide web. Well, what are nets and webs? They're things that capture you, right?",
        "include": True,
    },
    {
        "id": "social_07",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "A photo isn't going to steal your soul. But I think maybe a thousand a day of yourself constantly on social media might just steal your soul.",
        "start_s": 7680.0,
        "end_s": 7696.0,
        "context": "Reflecting on the old superstition about photographs stealing your soul versus modern selfie culture.",
        "auto_caption_text": "A photo isn't going to steal your soul. But I think maybe a thousand a day of yourself uh constantly on social media might just steal your soul.",
        "include": True,
    },
    {
        "id": "social_08",
        "topics": ["social_media", "addiction"],
        "speaker": "jimmy",
        "quote": "Aldous Huxley was right. We will give away our power in order to have convenience and pleasure. He thought it was going to be a tablet called Soma. It is a tablet, but it's made by Apple.",
        "start_s": 7745.0,
        "end_s": 7774.0,
        "context": "Connecting Neil Postman and Brave New World's Soma tablet to iPads/smartphones.",
        "auto_caption_text": "Aldous Huxley was right. We will give away our power in order to have convenience and pleasure. And he was even right about the fact that it's tablets. He thought it was going to be a tablet called Soma. >> Oh. >> it is a tablet, but it's made by Apple.",
        "include": True,
    },
    {
        "id": "social_09",
        "topics": ["social_media"],
        "speaker": "jimmy",
        "quote": "You're in a car, someone cuts you off, and there's a pane of glass between you and them. Imagine that times a billion online.",
        "start_s": 9486.0,
        "end_s": 9510.0,
        "context": "Comparing online hostility behind phone screens to road rage behind windshields.",
        "auto_caption_text": "So you're in a car, someone cuts you off and you're [ __ ] you, [ __ ] you. And like there's a and there's a there's a pane of glass between you and them, okay? Imagine that times a billion online.",
        "include": True,
    },

    # --- ADDICTION ---
    {
        "id": "addiction_01",
        "topics": ["addiction"],
        "speaker": "jimmy",
        "quote": "They're feeling everything. So then they're numbing themselves. The drugs are the medication to just: I need to not feel this.",
        "start_s": 412.0,
        "end_s": 434.0,
        "context": "Explaining his theory of the 27 Club and why hyper-sensitive artists turn to drugs.",
        "auto_caption_text": "they're feeling everything. That and to be that good, so then they're numbing themselves. The drugs are the medication to just I just I need to not feel this.",
        "include": True,
    },
    {
        "id": "addiction_02",
        "topics": ["addiction"],
        "speaker": "jimmy",
        "quote": "It's a horror show out there. It's like an interactive Walking Dead experience, just people bent double on this drug.",
        "start_s": 2068.0,
        "end_s": 2088.0,
        "context": "Describing the fentanyl crisis visible on North American city streets while touring.",
        "auto_caption_text": "Yeah, it's it's a horror show. I mean, it's like like it's a horror show out there... It's like an interactive Walking Dead experience. It's like just people bent double on this drug",
        "include": True,
    },
    {
        "id": "addiction_03",
        "topics": ["addiction", "passion"],
        "speaker": "jimmy",
        "quote": "If you take a big gamble in life, then you don't need those little gambles. There's good ways to get dopamine and bad ways to get it.",
        "start_s": 2258.0,
        "end_s": 2284.0,
        "context": "Contrasting cheap sports-betting dopamine hits with betting on yourself in a creative career.",
        "auto_caption_text": "not gambling on something to give you a cheap little dopamine hit whenever you need it... The idea of like the big gamble in life. If you take a big gamble, then you don't need those little gambles, right? ... we get the dopamine. There's good ways to get it and bad ways to get it.",
        "include": True,
    },
    {
        "id": "addiction_04",
        "topics": ["addiction"],
        "speaker": "joe",
        "quote": "This is a dopamine roller coaster. And you're going to be here if I come back 30 years from now, and you won't have moved.",
        "start_s": 2480.0,
        "end_s": 2495.0,
        "context": "Joe Rogan explaining why he avoided gambling addiction in pool halls (recorded for context, excluded).",
        "auto_caption_text": "This is a dopamine roller coaster. And you're going to be here if I come back 30 years from now, and you won't have moved.",
        "include": False,
    },
    {
        "id": "addiction_05",
        "topics": ["addiction"],
        "speaker": "jimmy",
        "quote": "Alcohol is borrowing happiness from tomorrow.",
        "start_s": 4532.0,
        "end_s": 4546.0,
        "context": "Explaining why he didn't drink for his first 12 years in stand-up comedy.",
        "auto_caption_text": "You know that thing of like alcohol is borrowing happiness from tomorrow.",
        "include": True,
    },
    {
        "id": "addiction_06",
        "topics": ["addiction", "passion"],
        "speaker": "jimmy",
        "quote": "You'll look back on your life and whether it's with regret or nostalgia depends what you do today.",
        "start_s": 4548.0,
        "end_s": 4564.0,
        "context": "Following his sobriety point with giving a gift to your future self.",
        "auto_caption_text": "Like giving a gift to your future self. Like that thing of you'll look back on your life and whether it's with regret or nostalgia depends what you do today.",
        "include": True,
    },
    {
        "id": "addiction_07",
        "topics": ["addiction", "social_media"],
        "speaker": "jimmy",
        "quote": "Boredom is unappreciated serenity. We're massively overstimulated, and the answers you're looking for are in the silence you're avoiding.",
        "start_s": 9570.0,
        "end_s": 9604.0,
        "context": "Discussing overstimulation, constant dopamine distraction, and sitting alone with your thoughts.",
        "auto_caption_text": "boredom is unappreciated serenity... We're massively overstimulated and the answers you're looking for are in the silence you're avoiding.",
        "include": True,
    },

    # --- PASSION ---
    {
        "id": "passion_01",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "Anxiety is thought without control, and a flow state is control without thought.",
        "start_s": 500.0,
        "end_s": 514.0,
        "context": "Describing stage flow state and channelling nervous energy into joke writing.",
        "auto_caption_text": "anxiety is thought without control and a flow state is control without thought.",
        "include": True,
    },
    {
        "id": "passion_02",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "Discipline is you force yourself to do the thing. Motivation is I want to do this thing. And then there's obsession: I can't not do this thing.",
        "start_s": 2690.0,
        "end_s": 2716.0,
        "context": "Sharing the distinction between discipline, motivation, and true obsession in comedy.",
        "auto_caption_text": "Like the idea like discipline is you you force yourself to do the thing. But and that that will get you two weeks into January doing sit-ups and no further. And then there's motivation. I want to do this thing. I want to do it. And then there's obsession. I can't not do this thing.",
        "include": True,
    },
    {
        "id": "passion_03",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "We're very lucky in life that we found obsessions — things that if there's no money in it, it doesn't matter. I'm just into it.",
        "start_s": 2708.0,
        "end_s": 2724.0,
        "context": "Explaining loving the craft of comedy regardless of money.",
        "auto_caption_text": "And we're very lucky in life that we found obsessions. Things that it doesn't you know we're just like I would do it if there's no money in it it doesn't matter. I'm just I'm into it.",
        "include": True,
    },
    {
        "id": "passion_04",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "The opposite of being a spectator is not being a professional. The opposite of being a spectator is being a participant.",
        "start_s": 3060.0,
        "end_s": 3076.0,
        "context": "Encouraging everyday people to participate in comedy and creative crafts.",
        "auto_caption_text": "the opposite of being a spectator is not being a professional. The opposite of being a spectator is being a participant.",
        "include": True,
    },
    {
        "id": "passion_05",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "Just do it. Don't worry about making money. Even if you just do it as a hobby, it's going to increase your enjoyment of this thing for the rest of your life.",
        "start_s": 3528.0,
        "end_s": 3550.0,
        "context": "Advice to young musicians and comedians asking how to make a living.",
        "auto_caption_text": "You go no no just do it. Just do it. Don't worry about making money. If you get good then then maybe, but the 10,000 hours will apply. You will have to work so hard at this to get good. But even if you just do it as a hobby it's going to increase your enjoyment of this thing for the rest of your life.",
        "include": True,
    },
    {
        "id": "passion_06",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "We don't stop playing because we grow old. We grow old because we stop playing.",
        "start_s": 4050.0,
        "end_s": 4065.0,
        "context": "Discussing how stand-up comedy, sports, and everything humans care about is play.",
        "auto_caption_text": "Everything people are interested in is play. We don't We don't stop playing because we grow old. We grow old because we stop playing.",
        "include": True,
    },
    {
        "id": "passion_07",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "Everyone wants what you got. No one is jealous of what you had to do to get it.",
        "start_s": 4600.0,
        "end_s": 4614.0,
        "context": "Talking about unseen work ethic and delayed gratification.",
        "auto_caption_text": "Everyone wants what you got. No one is jealous of what you had to do to get it. The work that you had to do",
        "include": True,
    },
    {
        "id": "passion_08",
        "topics": ["passion"],
        "speaker": "jimmy",
        "quote": "Every subject in school is the same subject. It's about attention — being able to give something your attention.",
        "start_s": 8860.0,
        "end_s": 8882.0,
        "context": "Explaining why attention and strategic ignorance matter in an age of infinite information.",
        "auto_caption_text": "Why learn any subject? Well, every subject in school is the same subject. It's about attention, being able to give something your attention.",
        "include": True,
    },
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scan", action="store_true", help="Print merged ±45s keyword hit windows")
    args = ap.parse_args()

    lines = parse_episode_txt()
    windows = keyword_windows(lines, pad=45.0)

    if args.scan:
        for topic, spans in windows.items():
            print(f"=== TOPIC: {topic} ({len(spans)} windows) ===")
            for s, e in spans:
                print(f"  {sec_to_hms(s)} -> {sec_to_hms(e)} ({int(s)}s..{int(e)}s)")
        return

    out = []
    for c in RAW_CANDIDATES:
        start_s = float(c["start_s"])
        end_s = float(c["end_s"])
        ts = sec_to_hms(start_s)
        out.append({
            "id": c["id"],
            "topics": c["topics"],
            "speaker": c["speaker"],
            "quote": c["quote"],
            "start_s": start_s,
            "end_s": end_s,
            "timestamp": ts,
            "youtube_url": f"https://www.youtube.com/watch?v=WdWVlQgkVe4&t={int(start_s)}s",
            "context": c["context"],
            "auto_caption_text": c["auto_caption_text"],
            "wording_verified": False,
            "speaker_verified": False,
            "include": c["include"],
        })

    CANDIDATES_JSON.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    counts = {t: sum(1 for x in out if t in x["topics"] and x["speaker"] == "jimmy") for t in TOPIC_PATTERNS}
    print(f"Wrote {len(out)} candidates to {CANDIDATES_JSON} | Jimmy per topic: {counts}")


if __name__ == "__main__":
    main()
