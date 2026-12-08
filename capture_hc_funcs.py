"""مولّد تلقائياً — مكتبة capture_hc لـ APL.

مكتبة capture_hc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية capture_hc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAPTURE_HC_FUNCS = {
    "كابتور_هك_هونيكومب_كلينت_كسول_تيميد": "capture_hc.honeycomb_client.lazy_timed",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت": "capture_hc.honeycomb_client.HoneycombClient",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت_أغلق": "capture_hc.honeycomb_client.HoneycombClient.close",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت_استدعاء_ويث_تيمينج": "capture_hc.honeycomb_client.HoneycombClient.call_with_timing",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت_تيميد": "capture_hc.honeycomb_client.HoneycombClient.timed",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت_سيند_يفينت": "capture_hc.honeycomb_client.HoneycombClient.send_event",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت_شغّل_ويث_تيمينج": "capture_hc.honeycomb_client.HoneycombClient.run_with_timing",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت_فلوش": "capture_hc.honeycomb_client.HoneycombClient.flush",
    "كابتور_هك_هونيكومب_كلينت_هونيكومب_كلينت_كسول_تيميد": "capture_hc.honeycomb_client.HoneycombClient.lazy_timed",
}

CAPTURE_HC_CONSTS = {
}

IMPORT_MODULES = ['capture_hc', 'capture_hc.honeycomb_client']
IMPORT_CHECK = r"(?<![\w.])(?:capture_hc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAPTURE_HC_HELP = [
    "# capture_hc - مكتبة capture_hc للغة APL",
]

_CAPTURE_HC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _capture_hc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAPTURE_HC_CONSTS:
        return CAPTURE_HC_CONSTS[word]
    if word in CAPTURE_HC_FUNCS:
        return CAPTURE_HC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAPTURE_HC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAPTURE_HC_TOKEN.sub(_capture_hc_replace, text)
