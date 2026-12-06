"""مولّد تلقائياً — مكتبة python_lcms2 لـ APL.

مكتبة lcms2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lcms2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_LCMS2_FUNCS = {
    "لكمس_2_جلب_فيرسيون": "lcms2.get_version",
    "لكمس_2_كجاتس_CGATS": "lcms2.cgats.CGATS",
    "لكمس_2_كجاتس_CGATS_أضف_تابل": "lcms2.cgats.CGATS.add_table",
    "لكمس_2_كجاتس_CGATS_إلى_بايتات": "lcms2.cgats.CGATS.to_bytes",
    "لكمس_2_كجاتس_CGATS_إلى_قاموس": "lcms2.cgats.CGATS.to_dict",
    "لكمس_2_كجاتس_CGATS_جلب": "lcms2.cgats.CGATS.get",
    "لكمس_2_كجاتس_CGATS_حمّل": "lcms2.cgats.CGATS.load",
    "لكمس_2_كجاتس_CGATS_ديفين_تابل": "lcms2.cgats.CGATS.define_table",
    "لكمس_2_كجاتس_CGATS_ساف": "lcms2.cgats.CGATS.save",
    "لكمس_2_كجاتس_CGATS_سيليكت": "lcms2.cgats.CGATS.select",
    "لكمس_2_كجاتس_CGATS_ضبط": "lcms2.cgats.CGATS.set",
    "لكمس_2_كجاتس_CGATS_فروم_بايتات": "lcms2.cgats.CGATS.from_bytes",
    "لكمس_2_كجاتس_CGATS_فروم_كولومنس": "lcms2.cgats.CGATS.from_columns",
    "لكمس_2_كجاتس_CGATS_كولومن": "lcms2.cgats.CGATS.column",
}

PYTHON_LCMS2_CONSTS = {
}

IMPORT_MODULES = ['lcms2', 'lcms2.cgats']
IMPORT_CHECK = r"(?<![\w.])(?:lcms2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_LCMS2_HELP = [
    "# python_lcms2 - مكتبة lcms2 للغة APL",
]

_PYTHON_LCMS2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_lcms2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_LCMS2_CONSTS:
        return PYTHON_LCMS2_CONSTS[word]
    if word in PYTHON_LCMS2_FUNCS:
        return PYTHON_LCMS2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_LCMS2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_LCMS2_TOKEN.sub(_python_lcms2_replace, text)
