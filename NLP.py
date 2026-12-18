"""
Fliptop battle linguistic analysis.

The core analysis uses only the Python standard library. The generated report
is a standalone HTML dashboard and needs no external packages.
"""

from collections import Counter
from pathlib import Path
import html
import math
import re


Sinio = [
 "Sino bang tangang gustong maging pangalawa?",
    "Baka nakakalimot ka",
    "Nandito ka sa mundong walang may pake",
    "Pagdi ikaw ang pinaka-king ina ka",
    "Numbers don't lie",
    "So what you gonna do?",
    "Anong second most viewed?",
    "Who the fuck are you?",
    "Ireremind lang kita kung wala kang clue",
    "na ang rule number one",
    "never be number two.",
    "And that is true.",
    "Walang ibang makakagawa",
    "ng mga nagawa ko.",
    "Champion mo, mukha mo.",
    "Corona kong suot ay para lang sa aking ulo.",
    "Walang magbabago.",
    "Taon mang di bumatel,",
    "mananatili ito sa trono.",
    "Kasi di lang basta top one,",
    "kundi tough one.",
    "Kaya di niyo mauga-uga sa pwesto.",
    "Eto,",
    "champion,",
    "eyy",
    "feel na feel mo rin",
    "ulol ito'y parte ng",
    "aking plano, kung di mo napansin",
    "mala Sheyee yung",
    "senaryo na ating gagawin",
    "pagkat pinagchamp ko muna",
    "bago ko tuluyang paslangin",
    "patay kamen",
    "mas masakit ang gante",
    "kung di mo nalalaman",
    "kaya pilano namin to ng dahan-dahan",
    "tipsy dun sa zayt",
    "Sinio naman kay Shernan",
    "Parang Chito Francis Glock",
    "Isa-isa kayong magbabagsakan",
    "Aminado naman",
    "Bunga ng aming kapabayaan",
    "Sibak kami nung DPD",
    "Di ko kinakailayan",
    "Pero ano itong nababalitaan",
    "LQ daw kayo nung Christian",
    "Rumupok na yung pagkakaibigan",
    "Yung ugat at punot dulo ng hidwaan",
    "Huwag na natin pag-usapan",
    "Dating solidong dos por dos",
    "Ngayon biglang nagtatablahan",
    "Kaya tanong ng karamihan, magtatagal ba to?",
    "Sure na dead ball nako",
    "Ngayong wala ang iyong kaduo, kanino ka patatakbo",
    "Baka nalilimutan mo na hindi to batang Quiapo",
    "Kaya walang magtatanggol sa'yo",
    "Kung nandito lang si Zayt, may pag-asa sana to",
    "Kaso na tsyempo hanggang mag-isa",
    "So ikaw ang solong sasalo",
    "Nang bawat bara kung iba ba to",
    "O ito, SS ni Hayabusa at Jaggernaut",
    "Mas dama kasi sinolo mo",
    "Speaking of solo",
    "Alam niyo bang wala na sa 3GS tong si Taba?",
    "Wala nang nakakabigla",
    "Paano pabaya?",
    "Pag sinilip niyo yung sitwasyon ng grupo",
    "Sobrang grabe na at malala",
    "Huwag mong ikakaila",
    "Si Jonas mismo nakakita yung problema",
    "Kabi-kabila",
    "Si Poison nagmala ninja",
    "Gustong itumba yung master nila",
    "Talagang madadama yung pain na dinadala",
    "Makikita sa mata, ingat ka",
    "Nagato versus jiraya",
    "Kasi yung papatay sa'yo",
    "Yung minsan mong naging pamilya",
    "Pero teka",
    "Ikaw ba si",
    "Shernen?",
    "Gai te?",
    "Gai na te pa?",
    "Di ka siya re pa?",
    "Pwes eto rekta",
    "Ang kapal ng mukha mo",
    "Para yung sarili mo sa akin ikumpara",
    "Lumugar ka",
    "Kesa may pera at successful din daw siya",
    "Tangi na. Ang tanong, lumibel ba?",
    "Pag ako naubusan ng pasensya, pasensya.",
    "Pistol here, wag mo kong i-trigger. Talagang tutuluyan kita.",
    "Lalo na ganito yung range ang dali mong maasinta.",
    "Isang pagkakamali mo lang talagang magiging mind-blowing yung eksena.",
    "Pansin niyo ba?",
    "Pamilyar yung mga ginamit kong pangalan at linya.",
    "Well, salamat sa mga dating kapatid at bayaw mong pumunta",
    "kasi ngayong gabi yung 3GS",
    "ikaw naman yung pinatutumba.",
    "O bahala, huwag ka ma-down.",
    "Yung mastermind malalaman natin",
    "bago matapos itong round.",
    "Di ko na para pangalanan.",
    "There's only one name that you can found." ,
]

Shernan= [
    "Hindi ko kailangan si Tanggol.",
    "Sabog ka ba?",
    "Pagkatapos kumbugbugin si Santino",
    "isusunod ko siya!",
    "Pasensya na, pumiyok.",
    "Pero sa battle rap",
    "masasabing yung dakila.",
    "Pinagchampion lang daw",
    "tapos papatayin.",
    "Ganyan ang reason ng mahihina",
    "Pinapatumba ko ng 3GS",
    "Bitawan mo ko Nanginielam ka pa",
    "kung pinatumba ako nila kaya kong tumayo mag isa",
    "nung laban naming ni choke Maestro",
    "Meron akong inulit na na linya",
    "Mula sa laban namin ni Sinio sa Taiwan",
    "Successful ka",
    "Successful din ako",
    "Mahusay ka",
    "Mahusay din ako",
    "May tsura ka",
    "Tapos bigla akong natigilan",
    "Sinadya kong ulitin yun",
    "Alam kong makukuha ko atensyon mo",
    "Para lumaban",
    "Well, I got you",
    "Senaryong paulit-ulit",
    "Tinalo kita sa 2 for 2",
    "Tinalo kita sa Taiwan",
    "Natatalunin ulit kita ngayon",
    "Ito ay deja vu",
    "Handang-handa ako sa battle na to",
    "Yung gigil ko sa battle rap",
    "Ikaw lang ang pinaglaanan",
    "Sa sobrang focus ko",
    "Kaya kong mag-jabol",
    "Kahit may problemang",
    "Pinagdadaanan",
    "Parehas tayong umasenso",
    "Dahil sa FlipTop",
    "Pero masosyal ako sayo pare",
    "Actually",
    "I can go to Jollibee",
    "Para lang tumae",
    "Eh ikaw",
    "Mang aagaw ng moment",
    "Nung nanalo kami",
    "Sa dos por dos",
    "Nag-propose si Tarantado",
    "Kahit wala naman sa plano",
    "Biglang naglabas ng ring",
    "porket sa amin napunta yung ring",
    "ng kampiyonato.",
    "Fast forward.",
    "Habang naglalakad si V",
    "papunta sa altar,",
    "umiiyak si Sinio",
    "sa sobrang dami yung luha lahar na.",
    "Alam niyo kung bakit siya umiiyak?",
    "Hindi niya kasi napakasalan",
    "yung babaeng mahal niya.",
    "Yung organizer sa Cavite.",
    "Yung sinama mong babae",
    "sa event natin dati",
    "sa Banay-Banay.",
    "Yung sa Taiwan,",
    "ayaw mo ng foreigner,",
    "gusto mo Pinay.",
    "Eh di, ito wala mo ng bars to ha.",
    "Putang ina, lahat ng rapper dito, kahit yung mga clothing owner na yan,",
    "pag pumupunta sa ibang lugar, bumebembang yan.",
    "Umami na ako sa asawa ko.",
    "Umami na!",
    "Nag-sorry na ako, hawak niya na account ko.",
    "Gantong itsura ng bababae, ganto pa kaya?",
    "Pero tapos na yun!",
    "Ang mahalaga, pinakasalanan ni Sinio si Vy, palakbakan natin.",
    "Pero tanong ko lang, dahil pinakasalan mo na si Vy,",
    "isa ka nang mabuti.",
    "Eh hindi mo naman gagawin yan kung hindi ka nahuli.",
    "Paulit-ulit ka ng babae, yan ba ang mabuting halige?",
    "Tapos nung nahuli ka, bigla ka na lamang nagsisi.",
    "Lumuhod, humingi ng tawad.",
    "Pero si B, nagawa mong bubohin.",
    "Para patunay ang mahal niyaya ng kasal at gusto agad suluhin.",
    "Kalimutan na natin yung B.",
    "Magpakasal na tayo, mahal na mahal kita.",
    "Lahat ng responsibilidad, handa akong akuin.",
    "Ulul, pakasalan mo o hindi kung mahal mo talaga, hindi mo lolokohin.",
    "Huwag mong gamitin ang simbahan para pagtakpan ang iyong napiling gawin.",
    "Ang pakikiapid at pangangalun niya ay malaking kasalanan, Joseph.",
    "Nasa Biblia ka pa man din.",
    "Hinding-hindi kita gagayahin.",
    "Kapag kami naman ang nasa simbahan,",
    "kahit sumigaw ka pa ng itigil ang kasal,",
    "hindi mo mapipigil ang binyagan.",
    "Hindi ko balak magpatawa.",
    "Pero alam kong matatawa kayo kahit anong gawin ko.",
    "Putang inakasing mukha to.",
    "At least alam niyo na kung saan lang lamang si Sinio.",
    "Ikaw na mas mayaman, mas sikat, mas pogi.",
    "Ako na magpapaubaya",
    "Sa'yo na lahat niyang hayop",
    "Kabasa sa akin si Bini Sheila at Bini Aya",
    "Nangyari",
    "Nangyari na to nung dos por dos",
    "Pero walang katambal na M Zhayt",
    "Masasabi nung iba ko magseryoso",
    "Parang love at first sight",
    "Kalaban ko",
    "Nananalo lang",
    "Pag mandadamay at malalaet",
    "Ang problema mo",
    "Malaki lang tiyan ang kalaban mo",
    "Pero di naman ganong kapangit",
]

# Backward-compatible names used by the analysis and HTML report.
SHERNAN_LINES = Shernan
SINIO_LINES = Sinio

TAGALOG_STOPWORDS = {
    "sa", "ng", "ang", "mga", "at", "ngayong", "lang", "puro", "pero",
    "mo", "ko", "ka", "na", "pa", "para", "si", "ito", "iyong", "lahat",
    "aking", "ay", "akong", "ako", "ikaw", "kasi", "namang", "nang",
    "least",
}


def escape(value):
    return html.escape(str(value))


def tokenize(text):
    return re.findall(r"[^\W\d_]+", text.lower(), flags=re.UNICODE)


def process_text(lines):
    words = tokenize(" ".join(lines))
    return [word for word in words if word not in TAGALOG_STOPWORDS]


def top_words(lines, limit=20):
    return Counter(process_text(lines)).most_common(limit)


def ngrams(words, size):
    return Counter(tuple(words[index:index + size]) for index in range(len(words) - size + 1))


def rhyme_key(word):
    cleaned = re.sub(r"[^\w]", "", word.lower())
    return cleaned[-3:] if len(cleaned) >= 3 else cleaned


def scheme_label(index):
    label = ""
    while index >= 0:
        label = chr(ord("A") + index % 26) + label
        index = index // 26 - 1
    return label


def line_end_words(lines):
    return [tokenize(line)[-1] if tokenize(line) else "" for line in lines]


def rhyme_scheme(lines):
    keys = [rhyme_key(word) for word in line_end_words(lines)]
    labels = {}
    scheme = []
    for key in keys:
        if key not in labels:
            labels[key] = scheme_label(len(labels))
        scheme.append(labels[key])
    return " ".join(scheme)


def longest_matching_streak(lines):
    keys = [rhyme_key(word) for word in line_end_words(lines)]
    longest = streak = 0
    previous = None
    for key in keys:
        if previous is not None and key == previous:
            streak += 1
        else:
            streak = 1
        longest = max(longest, streak)
        previous = key
    return longest


def internal_rhymes(lines):
    pairs = []
    seen = set()
    for line in lines:
        words = [word for word in tokenize(line) if word not in TAGALOG_STOPWORDS]
        for left_index, left in enumerate(words):
            for right in words[left_index + 1:]:
                if len(left) >= 3 and len(right) >= 3 and rhyme_key(left) == rhyme_key(right):
                    pair = tuple(sorted((left, right)))
                    if pair not in seen:
                        seen.add(pair)
                        pairs.append(pair)
    return pairs[:12]


def rhyme_density(lines):
    ends = [rhyme_key(word) for word in line_end_words(lines)]
    counts = Counter(ends)
    matched = sum(count for count in counts.values() if count > 1)
    return round(matched / len(ends) * 100, 1) if ends else 0


def tfidf_cosine(left_lines, right_lines):
    left = " ".join(left_lines)
    right = " ".join(right_lines)
    left_words = set(process_text([left]))
    right_words = set(process_text([right]))
    documents = [process_text([left]), process_text([right])]
    df = Counter(word for document in documents for word in set(document))
    vectors = []
    for document in documents:
        counts = Counter(document)
        vector = {}
        for word, count in counts.items():
            vector[word] = (1 + math.log(count)) * (1 + math.log((len(documents) + 1) / (df[word] + 1)))
        vectors.append(vector)
    common = set(vectors[0]) & set(vectors[1])
    numerator = sum(vectors[0][word] * vectors[1][word] for word in common)
    left_norm = math.sqrt(sum(value * value for value in vectors[0].values()))
    right_norm = math.sqrt(sum(value * value for value in vectors[1].values()))
    similarity = numerator / (left_norm * right_norm) if left_norm and right_norm else 0
    return similarity, sorted(left_words & right_words)


def render_bars(counts, color):
    maximum = max((count for _, count in counts), default=1)
    return "".join(
        '<div class="bar-row"><span>{}</span><div class="bar-track"><div class="bar" '
        'style="width:{:.1f}%;background:{}"></div></div><b>{}</b></div>'.format(
            escape(word), count / maximum * 100, color, count
        )
        for word, count in counts
    )


def metric_cards(shernan, sinio, sh_counts, si_counts):
    sh_words = process_text(SHERNAN_LINES)
    si_words = process_text(SINIO_LINES)
    sh_unique = len(set(sh_words))
    si_unique = len(set(si_words))
    shared = set(sh_words) & set(si_words)
    sh_exclusive = set(sh_words) - set(si_words)
    si_exclusive = set(si_words) - set(sh_words)
    return """
      <article class="metric-card"><span>Shernan words</span><strong>{}</strong><small>{} unique</small></article>
      <article class="metric-card"><span>Sinio words</span><strong>{}</strong><small>{} unique</small></article>
      <article class="metric-card"><span>Lexical diversity</span><strong>{:.1f}%</strong><small>unique / total</small></article>
      <article class="metric-card"><span>Vocabulary overlap</span><strong>{}</strong><small>{} shared terms</small></article>
    """.format(
        len(sh_words), sh_unique, len(si_words), si_unique,
        (sh_unique + si_unique) / (len(sh_words) + len(si_words)) * 100,
        len(shared), len(shared),
    )


def chip_list(items):
    return "".join('<span class="chip">{}</span>'.format(escape(item)) for item in items) or '<span class="muted">None detected</span>'


def render_source_lines(lines):
    return "".join(
        '<li><span>{}</span>{}</li>'.format(index, escape(line))
        for index, line in enumerate(lines, start=1)
    )


def ngram_rows(counter):
    return "".join(
        "<tr><td>{}</td><td>{}</td></tr>".format(escape(" ".join(ngram)), count)
        for ngram, count in counter.most_common(8)
    )


def write_html_report(output_path):
    sh_words = process_text(SHERNAN_LINES)
    si_words = process_text(SINIO_LINES)
    sh_counts = top_words(SHERNAN_LINES)
    si_counts = top_words(SINIO_LINES)
    sh_bigrams = ngrams(sh_words, 2)
    si_bigrams = ngrams(si_words, 2)
    sh_trigrams = ngrams(sh_words, 3)
    si_trigrams = ngrams(si_words, 3)
    sh_set = set(sh_words)
    si_set = set(si_words)
    shared = sh_set & si_set
    sh_exclusive = sh_set - si_set
    si_exclusive = si_set - sh_set
    similarity, tfidf_shared = tfidf_cosine(SHERNAN_LINES, SINIO_LINES)

    sh_internal = internal_rhymes(SHERNAN_LINES)
    si_internal = internal_rhymes(SINIO_LINES)
    sh_internal_text = chip_list(["{} / {}".format(a, b) for a, b in sh_internal])
    si_internal_text = chip_list(["{} / {}".format(a, b) for a, b in si_internal])

    template = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fliptop Linguistic Analysis</title>
<style>
*{box-sizing:border-box} :root{--ink:#172033;--muted:#69728a;--blue:#3157d5;--orange:#ef7d32;--bg:#f4f6fb;--card:#fff}
body{margin:0;background-color:var(--bg);background-image:linear-gradient(rgba(244,246,251,.82),rgba(244,246,251,.82)),url("nlp-word-collage.png");background-size:100% 100%,520px auto;background-position:center top,top center;background-repeat:no-repeat,repeat;color:var(--ink);font-family:Inter,"Segoe UI",Arial,sans-serif}
.hero{position:relative;isolation:isolate;overflow:hidden;background:linear-gradient(125deg,rgba(17,25,52,.94) 0%,rgba(39,59,120,.88) 58%,rgba(49,87,213,.82) 100%);color:white;padding:48px 28px 72px}
.hero:before{content:"";position:absolute;z-index:0;inset:0;background:url("Pasted Image.png") center right/contain no-repeat;opacity:.38}
.hero:after{content:"";position:absolute;z-index:0;inset:0;background:url("battle-text-art.png") center/contain no-repeat;opacity:.48}
.hero-inner{position:relative;z-index:1}
.hero-inner,.content{max-width:1180px;margin:auto}.eyebrow{text-transform:uppercase;letter-spacing:.18em;font-size:.72rem;font-weight:800;opacity:.72}
h1{font-size:clamp(2rem,5vw,4.2rem);line-height:.95;margin:.35em 0 .25em;letter-spacing:-.045em}
.hero p{max-width:690px;color:#dbe4ff;line-height:1.65}
.hero-top{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:24px;align-items:center}
.battle-link{display:block;border:1px solid #ffffff55;border-radius:16px;overflow:hidden;background:#111934;text-decoration:none;color:white;box-shadow:0 18px 45px #090d2766;transition:.2s ease}
.battle-link:hover{transform:translateY(-3px);box-shadow:0 22px 55px #090d27aa}
.battle-link-image{position:relative;height:145px;background:linear-gradient(135deg,#ff385c,#3157d5)}
.battle-link-image:before{content:"FLIPTOP";position:absolute;left:12px;top:12px;font-size:.7rem;font-weight:900;letter-spacing:.18em;color:white}
.battle-link-image img{position:relative;width:100%;height:100%;object-fit:cover;display:block}
.battle-link-image:after{content:"▶";position:absolute;z-index:2;left:50%;top:50%;transform:translate(-50%,-50%);width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:#ff0033;color:white;font-size:18px;padding-left:3px;box-shadow:0 5px 18px #0008}
.battle-link-label{padding:10px 12px;background:#111934}.battle-link-label strong,.battle-link-label span{display:block}.battle-link-label strong{font-size:.78rem;letter-spacing:.08em;text-transform:uppercase}.battle-link-label span{color:#bdc8f5;font-size:.72rem;margin-top:3px}
.source-lines{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:28px}
.source-card{border:1px solid #ffffff52;border-radius:16px;background:#ffffff12;padding:18px;backdrop-filter:blur(8px)}
.source-card.shernan-lines{border-left:5px solid #7290ff}.source-card.sinio-lines{border-left:5px solid #ffad73}
.source-card h2{font-size:1.05rem;margin:0 0 12px}.source-card ol{list-style:none;margin:0;padding:0;max-height:330px;overflow:auto}
.source-card li{display:grid;grid-template-columns:28px 1fr;gap:8px;padding:8px 0;border-top:1px solid #ffffff20;color:#edf2ff;font-size:.86rem;line-height:1.45}
.source-card li span{color:#aebcff;font-weight:800}
.content{margin-top:-38px;padding-bottom:70px}.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.metric-card{background:white;border-radius:16px;padding:18px 20px;box-shadow:0 16px 45px #1b25521c}
.metric-card span,.metric-card small{display:block;color:var(--muted)}.metric-card strong{display:block;font-size:2rem;margin:5px 0}
.section{background:white;border-radius:20px;padding:24px;margin-top:18px;box-shadow:0 10px 35px #1b255212}
.section-head{display:flex;justify-content:space-between;align-items:flex-start;gap:20px;border-bottom:1px solid #edf0f7;padding-bottom:16px;margin-bottom:20px}
.section h2{margin:0;font-size:1.35rem}.section-head p{margin:5px 0 0;color:var(--muted);max-width:650px}
.tag{background:#edf1ff;color:#3157d5;padding:7px 10px;border-radius:999px;font-size:.75rem;font-weight:800;white-space:nowrap}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}.battle-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.panel{border:1px solid #edf0f7;border-radius:14px;padding:18px}.panel h3{margin-top:0}.panel.shernan{border-top:4px solid var(--blue)}.panel.sinio{border-top:4px solid var(--orange)}
.bar-row{display:grid;grid-template-columns:105px 1fr 28px;gap:10px;align-items:center;margin:9px 0}.bar-track{height:9px;background:#edf0f7;border-radius:99px;overflow:hidden}.bar{height:100%;border-radius:99px}
.stat-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.stat{background:#f7f8fc;border-radius:12px;padding:14px}.stat span{display:block;color:var(--muted);font-size:.78rem}.stat strong{display:block;font-size:1.35rem;margin-top:5px}
.chip{display:inline-block;background:#eef2ff;color:#3157d5;border-radius:99px;padding:7px 10px;margin:4px 4px 4px 0;font-size:.82rem}.chip.orange{background:#fff0e6;color:#b84d12}
.muted{color:var(--muted)}table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:10px;border-bottom:1px solid #edf0f7}th{color:var(--muted);font-size:.78rem;text-transform:uppercase}
.criteria{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}.criterion{border:1px solid #edf0f7;border-radius:12px;padding:13px}.criterion b{display:block;margin-bottom:5px}.criterion span{color:var(--muted);font-size:.9rem}
.scheme{font-size:1.35rem;font-weight:800;line-height:1.8;letter-spacing:.08em;color:var(--blue);overflow-wrap:anywhere;word-break:normal}.similarity{font-size:3.2rem;font-weight:850;color:#3157d5}
@media(max-width:800px){.metrics{grid-template-columns:1fr 1fr}.grid,.battle-grid{grid-template-columns:1fr}.stat-grid{grid-template-columns:1fr 1fr}.criteria{grid-template-columns:1fr}.hero{padding-top:38px}}
@media(max-width:800px){.hero-top{grid-template-columns:1fr}.battle-link{max-width:340px}}
@media(max-width:800px){.source-lines{grid-template-columns:1fr}}
@media(max-width:480px){.metrics{grid-template-columns:1fr}.stat-grid{grid-template-columns:1fr}.hero{padding:32px 18px 65px}.content{padding-left:10px;padding-right:10px}.section{padding:18px 14px}.section-head{display:block}.tag{display:inline-block;margin-top:12px}}
</style>
</head>
<body>
<header class="hero"><div class="hero-inner"><div class="hero-top"><div><div class="eyebrow">Corpus report / Fliptop battle</div><h1>Words in the ring.</h1><p>A comparative linguistic analysis of Shernan and Sinio, covering preprocessing, vocabulary, rhyme structure, n-grams, and rebuttal similarity.</p></div>
<a class="battle-link" href="https://www.youtube.com/watch?v=70a_EIa6AnQ" target="_blank" rel="noopener noreferrer" aria-label="Watch FlipTop - Sinio vs Shernan on YouTube">
  <div class="battle-link-image"><img src="https://i.ytimg.com/vi/70a_EIa6AnQ/hqdefault.jpg" alt="FlipTop battle thumbnail for Sinio vs Shernan" onerror="this.style.display='none'"></div>
  <div class="battle-link-label"><strong>FlipTop · Sinio vs Shernan</strong><span>Watch battle on YouTube</span></div>
</a>
</div>
<div class="source-lines">
<section class="source-card shernan-lines"><h2>Shernan Lines</h2><ol>__SH_LINES__</ol></section>
<section class="source-card sinio-lines"><h2>Sinio Lines</h2><ol>__SI_LINES__</ol></section>
</div>
</div></header>
<main class="content">
__METRIC_CARDS__
<section class="section" id="overview"><div class="section-head"><div><h2>Analysis criteria</h2><p>The measurements generated for this dashboard.</p></div><span class="tag">11 criteria</span></div>
<div class="criteria">
<div class="criterion"><b>Text preprocessing</b><span>Normalization, tokenization and stop-word removal</span></div>
<div class="criterion"><b>Vocabulary analysis</b><span>Total words, unique words and repeated occurrences</span></div>
<div class="criterion"><b>Word frequency</b><span>Most frequently used words by each rapper</span></div>
<div class="criterion"><b>Lexical diversity</b><span>Percentage of unique vocabulary</span></div>
<div class="criterion"><b>Rhyme scheme</b><span>End-rhyme patterns and ending words</span></div>
<div class="criterion"><b>Rhyme density</b><span>Percentage of bars in detected rhyme groups</span></div>
<div class="criterion"><b>Internal rhyme detection</b><span>Potential rhyming words within individual bars</span></div>
<div class="criterion"><b>Rhyme streak</b><span>Longest consecutive matching rhyme pattern</span></div>
<div class="criterion"><b>Vocabulary overlap</b><span>Shared and exclusive vocabulary</span></div>
<div class="criterion"><b>N-gram analysis</b><span>Most frequent bigrams and trigrams</span></div>
<div class="criterion"><b>Rebuttal detection</b><span>TF-IDF cosine similarity for potential rebuttal language</span></div>
</div></section>
<section class="section"><div class="section-head"><div><h2>Word frequency</h2><p>Top 10 terms after normalization and stop-word removal.</p></div><span class="tag">Frequency</span></div><div class="battle-grid">
<div class="panel shernan"><h3>Shernan</h3>__SH_BARS__</div>
<div class="panel sinio"><h3>Sinio</h3>__SI_BARS__</div></div></section>
<section class="section"><div class="section-head"><div><h2>Vocabulary & lexical diversity</h2><p>Corpus size, unique terms and expressive range.</p></div><span class="tag">Vocabulary</span></div>
<div class="stat-grid">
<div class="stat"><span>Shernan</span><strong>__SH_TOTAL__ words</strong><small>__SH_UNIQUE__ unique · __SH_DIVERSITY__% diverse</small></div>
<div class="stat"><span>Sinio</span><strong>__SI_TOTAL__ words</strong><small>__SI_UNIQUE__ unique · __SI_DIVERSITY__% diverse</small></div>
<div class="stat"><span>Combined</span><strong>__COMBINED_UNIQUE__ terms</strong><small>__SHARED_COUNT__ shared terms</small></div>
</div></section>
<section class="section"><div class="section-head"><div><h2>Rhyme analysis</h2><p>Suffix-based end-rhyme detection using the final three letters.</p></div><span class="tag">Rhyme</span></div>
<div class="battle-grid"><div class="panel shernan"><h3>Shernan scheme</h3><div class="scheme">__SH_SCHEME__</div><p>Density <b>__SH_DENSITY__%</b> · streak <b>__SH_STREAK__</b></p><h4>Internal rhyme candidates</h4>__SH_INTERNAL__</div>
<div class="panel sinio"><h3>Sinio scheme</h3><div class="scheme">__SI_SCHEME__</div><p>Density <b>__SI_DENSITY__%</b> · streak <b>__SI_STREAK__</b></p><h4>Internal rhyme candidates</h4>__SI_INTERNAL__</div></div></section>
<section class="section"><div class="section-head"><div><h2>Vocabulary overlap</h2><p>Words shared across both rappers and terms used exclusively by each.</p></div><span class="tag">Overlap</span></div>
<div class="grid"><div class="panel"><h3>Shared (__SHARED_COUNT__) </h3>__SHARED__</div><div class="panel"><h3>Exclusive</h3><b>Shernan</b><div>__SH_EXCLUSIVE__</div><br><b>Sinio</b><div>__SI_EXCLUSIVE__</div></div></div></section>
<section class="section"><div class="section-head"><div><h2>N-gram analysis</h2><p>Most frequent repeated word sequences.</p></div><span class="tag">Bigrams / trigrams</span></div>
<div class="grid"><div class="panel"><h3>Shernan</h3><table><thead><tr><th>Bigram</th><th>Count</th></tr></thead><tbody>__SH_BIGRAMS__</tbody></table><table style="margin-top:18px"><thead><tr><th>Trigram</th><th>Count</th></tr></thead><tbody>__SH_TRIGRAMS__</tbody></table></div>
<div class="panel"><h3>Sinio</h3><table><thead><tr><th>Bigram</th><th>Count</th></tr></thead><tbody>__SI_BIGRAMS__</tbody></table><table style="margin-top:18px"><thead><tr><th>Trigram</th><th>Count</th></tr></thead><tbody>__SI_TRIGRAMS__</tbody></table></div></div></section>
<section class="section"><div class="section-head"><div><h2>Potential rebuttal detection</h2><p>TF-IDF cosine similarity compares each rapper's filtered vocabulary.</p></div><span class="tag">TF-IDF</span></div>
<div class="grid"><div class="panel"><div class="similarity">__SIMILARITY__%</div><p>Corpus cosine similarity</p></div><div class="panel"><h3>Highest overlap terms</h3>__TFIDF_SHARED__</div></div></section>
</main>
</body>
</html>
"""
    replacements = {
        "__METRIC_CARDS__": metric_cards(SHERNAN_LINES, SINIO_LINES, sh_counts, si_counts),
        "__SH_LINES__": render_source_lines(SHERNAN_LINES),
        "__SI_LINES__": render_source_lines(SINIO_LINES),
        "__SH_BARS__": render_bars(sh_counts, "#3157d5"),
        "__SI_BARS__": render_bars(si_counts, "#ef7d32"),
        "__SH_TOTAL__": len(sh_words), "__SH_UNIQUE__": len(sh_set),
        "__SI_TOTAL__": len(si_words), "__SI_UNIQUE__": len(si_set),
        "__SH_DIVERSITY__": round(len(sh_set) / len(sh_words) * 100, 1) if sh_words else 0,
        "__SI_DIVERSITY__": round(len(si_set) / len(si_words) * 100, 1) if si_words else 0,
        "__COMBINED_UNIQUE__": len(sh_set | si_set), "__SHARED_COUNT__": len(shared),
        "__SH_SCHEME__": rhyme_scheme(SHERNAN_LINES), "__SI_SCHEME__": rhyme_scheme(SINIO_LINES),
        "__SH_DENSITY__": rhyme_density(SHERNAN_LINES), "__SI_DENSITY__": rhyme_density(SINIO_LINES),
        "__SH_STREAK__": longest_matching_streak(SHERNAN_LINES), "__SI_STREAK__": longest_matching_streak(SINIO_LINES),
        "__SH_INTERNAL__": sh_internal_text, "__SI_INTERNAL__": si_internal_text,
        "__SHARED__": chip_list(sorted(shared)),
        "__SH_EXCLUSIVE__": chip_list(sorted(sh_exclusive)),
        "__SI_EXCLUSIVE__": chip_list(sorted(si_exclusive)),
        "__SH_BIGRAMS__": ngram_rows(sh_bigrams), "__SI_BIGRAMS__": ngram_rows(si_bigrams),
        "__SH_TRIGRAMS__": ngram_rows(sh_trigrams), "__SI_TRIGRAMS__": ngram_rows(si_trigrams),
        "__SIMILARITY__": round(similarity * 100, 1),
        "__TFIDF_SHARED__": chip_list(tfidf_shared),
    }
    for key, value in replacements.items():
        template = template.replace(key, str(value))
    output_path.write_text(template, encoding="utf-8")


def print_counts(title, counts):
    print(title)
    for word, count in counts:
        print("{:<20} {}".format(word, count))


def main():
    shernan_counts = top_words(SHERNAN_LINES)
    sinio_counts = top_words(SINIO_LINES)
    print_counts("=== SHERNAN'S TOP WORDS ===", shernan_counts)
    print()
    print_counts("=== SINIO'S TOP WORDS ===", sinio_counts)
    output_path = Path(__file__).resolve().with_name("NLP_output.html")
    write_html_report(output_path)
    print("\nHTML report: {}".format(output_path))


if __name__ == "__main__":
    main()
