"""مولّد تلقائياً — مكتبة atomicwrites_homeassistant لـ APL.

مكتبة atomicwrites للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atomicwrites، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATOMICWRITES_HOMEASSISTANT_FUNCS = {
    "اتوميكوريتيس_اتوميك_اكتب": "atomicwrites.atomic_write",
    "اتوميكوريتيس_اتوميك_وريتير": "atomicwrites.AtomicWriter",
    "اتوميكوريتيس_اتوميك_وريتير_افتح": "atomicwrites.AtomicWriter.open",
    "اتوميكوريتيس_اتوميك_وريتير_تزامن": "atomicwrites.AtomicWriter.sync",
    "اتوميكوريتيس_اتوميك_وريتير_جلب_فيليوبجيكت": "atomicwrites.AtomicWriter.get_fileobject",
    "اتوميكوريتيس_اتوميك_وريتير_رولباك": "atomicwrites.AtomicWriter.rollback",
    "اتوميكوريتيس_اتوميك_وريتير_كوميت": "atomicwrites.AtomicWriter.commit",
    "اتوميكوريتيس_ريبلاك_اتوميك": "atomicwrites.replace_atomic",
    "اتوميكوريتيس_موف_اتوميك": "atomicwrites.move_atomic",
}

ATOMICWRITES_HOMEASSISTANT_CONSTS = {
    "اتوميكوريتيس_PY2": "atomicwrites.PY2",
    "اتوميكوريتيس_افتراضي_MODE": "atomicwrites.DEFAULT_MODE",
}

IMPORT_MODULES = ['atomicwrites']
IMPORT_CHECK = r"(?<![\w.])(?:atomicwrites)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATOMICWRITES_HOMEASSISTANT_HELP = [
    "# atomicwrites_homeassistant - مكتبة atomicwrites للغة APL",
]

_ATOMICWRITES_HOMEASSISTANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atomicwrites_homeassistant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATOMICWRITES_HOMEASSISTANT_CONSTS:
        return ATOMICWRITES_HOMEASSISTANT_CONSTS[word]
    if word in ATOMICWRITES_HOMEASSISTANT_FUNCS:
        return ATOMICWRITES_HOMEASSISTANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATOMICWRITES_HOMEASSISTANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATOMICWRITES_HOMEASSISTANT_TOKEN.sub(_atomicwrites_homeassistant_replace, text)
