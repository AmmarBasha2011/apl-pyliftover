"""مولّد تلقائياً — مكتبة pyliftover لـ APL.

مكتبة pyliftover للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyliftover، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLIFTOVER_FUNCS = {
    "بيليفتوفير_تشينفيل_افتح_ليفتوفير_سلسلة_ملف": "pyliftover.chainfile.open_liftover_chain_file",
    "بيليفتوفير_تشينفيل_ليفت_وفير_سلسلة": "pyliftover.chainfile.LiftOverChain",
    "بيليفتوفير_تشينفيل_ليفت_وفير_سلسلة_ملف": "pyliftover.chainfile.LiftOverChainFile",
    "بيليفتوفير_تشينفيل_ليفت_وفير_سلسلة_ملف_كويري": "pyliftover.chainfile.LiftOverChainFile.query",
    "بيليفتوفير_ليفتوفير_ليفت_وفير": "pyliftover.liftover.LiftOver",
    "بيليفتوفير_ليفتوفير_ليفت_وفير_كونفيرت_كوردينات": "pyliftover.liftover.LiftOver.convert_coordinate",
    "بيليفتوفير_ينتيرفالتري_ينتيرفال_تري": "pyliftover.intervaltree.IntervalTree",
    "بيليفتوفير_ينتيرفالتري_ينتيرفال_تري_أضف_ينتيرفال": "pyliftover.intervaltree.IntervalTree.add_interval",
    "بيليفتوفير_ينتيرفالتري_ينتيرفال_تري_رتّب": "pyliftover.intervaltree.IntervalTree.sort",
    "بيليفتوفير_ينتيرفالتري_ينتيرفال_تري_كويري": "pyliftover.intervaltree.IntervalTree.query",
}

PYLIFTOVER_CONSTS = {
}

IMPORT_MODULES = ['pyliftover', 'pyliftover.chainfile', 'pyliftover.intervaltree', 'pyliftover.liftover']
IMPORT_CHECK = r"(?<![\w.])(?:pyliftover)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLIFTOVER_HELP = [
    "# pyliftover - مكتبة pyliftover للغة APL",
]

_PYLIFTOVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyliftover_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLIFTOVER_CONSTS:
        return PYLIFTOVER_CONSTS[word]
    if word in PYLIFTOVER_FUNCS:
        return PYLIFTOVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLIFTOVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLIFTOVER_TOKEN.sub(_pyliftover_replace, text)
