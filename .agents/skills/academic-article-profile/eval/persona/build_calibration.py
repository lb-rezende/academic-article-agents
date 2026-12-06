"""Builds four synthetic 'published papers' for the persona's calibration set (IMRaD, separate
Results and Discussion, APA author-date citations, en-US). Text is invented filler shaped like
nursing-education papers; only lengths, paragraphs and citations matter to calibrate.py."""
import random
import sys
from pathlib import Path

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

SURNAMES = ["Abara", "Brandt", "Castillo", "Dunmore", "Eriksen", "Farouk", "Gallo", "Hoshino",
            "Ilunga", "Jansen", "Kowal", "Lindahl", "Mbeki", "Novak", "Oyelaran", "Park", "Quist",
            "Rahman", "Sato", "Tembo", "Ueda", "Varga", "Wolde", "Xu", "Yilmaz", "Zuniga"]
SENT = [
    "Clinical teaching in undergraduate nursing depends on the preceptor who supervises each placement",
    "Students report that feedback during simulation shapes how they judge their own readiness for practice",
    "Preceptors balance patient care with the time needed to observe and coach a student",
    "Programs differ in how they prepare preceptors for this role and in how they measure its effects",
    "The ward environment limits how often a student can rehearse a complex skill before assessment",
    "Faculty members rarely see the placement directly and rely on the preceptor's written evaluation",
    "Several studies describe structured debriefing as a way to make clinical reasoning visible",
    "Evidence on how debriefing quality relates to later performance in practice remains limited",
    "Nursing schools have expanded simulation hours to compensate for scarce clinical placements",
    "The quality of preceptor feedback varies with workload, experience and the support they receive",
]
METHOD = [
    "We conducted a convergent mixed-methods study in three teaching hospitals",
    "A total of 214 students and 38 preceptors completed the survey after their final placement",
    "Interviews lasted between 35 and 60 minutes and were audio recorded and transcribed verbatim",
    "Two researchers coded the transcripts independently and resolved differences by discussion",
    "The ethics committee of the university approved the study and all participants gave written consent",
]
RESULT = [
    "Students who received structured debriefing reported higher readiness scores than those who did not",
    "Preceptors with formal preparation gave feedback that students rated as more specific",
    "Workload was the most frequent barrier to feedback mentioned by preceptors",
    "The association between debriefing quality and readiness held after adjusting for prior placements",
]


def cite(rng, year, n=1):
    parts = []
    for _ in range(n):
        a = rng.choice(SURNAMES)
        y = year - rng.choice([1, 2, 3, 4, 5, 6, 8, 10, 12])
        parts.append(f"{a} et al., {y}" if rng.random() < 0.5 else f"{a}, {y}")
    return "(" + "; ".join(parts) + ")"


def para(rng, pool, n_sent, year, cite_rate):
    out = []
    for _ in range(n_sent):
        s = rng.choice(pool)
        if rng.random() < cite_rate:
            s += " " + cite(rng, year, rng.choice([1, 1, 2]))
        out.append(s + ".")
    return " ".join(out)


def section(rng, pool, n_paras, n_sent, year, cite_rate):
    return "\n\n".join(para(rng, pool, n_sent, year, cite_rate) for _ in range(n_paras))


SPECS = [
    # (file, source, year, seed, intro paras, background paras, method paras, results, discussion, conclusion paras, title)
    ("p1.md", "Abara, Novak and Sato 2024, Journal of Clinical Teaching in Nursing (synthetic)", 2024, 1, 4, 6, 6, 7, 6, 2,
     "Preceptor preparation and the feedback nursing students receive on clinical placement: A multi-site survey"),
    ("p2.md", "Castillo and Rahman 2023, Journal of Clinical Teaching in Nursing (synthetic)", 2023, 2, 3, 5, 7, 6, 5, 2,
     "Simulation debriefing and clinical judgment in undergraduate nursing: A qualitative descriptive study"),
    ("p3.md", "Eriksen, Park and Tembo 2025, Nursing Learning Review (synthetic)", 2025, 3, 4, 5, 6, 8, 6, 3,
     "Readiness for practice among newly graduated nurses in their first year: A longitudinal cohort study"),
    ("p4.md", "Hoshino and Mbeki 2024, Journal of Clinical Teaching in Nursing (synthetic)", 2024, 4, 5, 6, 6, 6, 7, 2,
     "Peer feedback during simulation in a bachelor of nursing program: A convergent mixed-methods evaluation"),
]
for fname, source, year, seed, ni, nb, nm, nr, nd, nc, title in SPECS:
    rng = random.Random(seed)
    body = [
        "---", f"source: {source}", f"year: {year}", "---",
        f"# {title}", "",
        "## Abstract", "", "Background: " + para(rng, SENT, 2, year, 0) + " Methods: " + para(rng, METHOD, 2, year, 0)
        + " Results: " + para(rng, RESULT, 2, year, 0) + " Conclusions: " + para(rng, SENT, 1, year, 0), "",
        "## 1. Introduction", "", section(rng, SENT, ni, 6, year, 0.6), "",
        "## 2. Background", "", "### 2.1 Preceptorship", "", section(rng, SENT, nb, 6, year, 0.7), "",
        "## 3. Methods", "", "### 3.1 Design and setting", "", section(rng, METHOD, nm, 6, year, 0.2), "",
        "## 4. Results", "", section(rng, RESULT, nr, 6, year, 0.0), "",
        "## 5. Discussion", "", section(rng, SENT + RESULT, nd, 6, year, 0.5), "",
        "## 6. Conclusion", "", section(rng, RESULT + SENT, nc, 5, year, 0.0), "",
        "## Acknowledgements", "", "We thank the participating students and preceptors.", "",
        "## References", "", "Abara, A. (2020). A synthetic reference. Journal of Examples, 1(1), 1-10.", "",
    ]
    (out / fname).write_bytes(("\n".join(body)).encode("utf-8"))
    print("wrote", out / fname)
