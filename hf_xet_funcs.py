"""مولّد تلقائياً — مكتبة hf_xet لـ APL.

مكتبة hf_xet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hf_xet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HF_XET_FUNCS = {
    "هف_كسيت_كسيت_اوثينتيكاتيون_خطأ": "hf_xet.XetAuthenticationError",
    "هف_كسيت_كسيت_وبجيكت_نوت_فاوند_خطأ": "hf_xet.XetObjectNotFoundError",
    "هف_كسيت_هف_كسيت_دونلود_فيليس": "hf_xet.hf_xet.download_files",
    "هف_كسيت_هف_كسيت_فورك_سيجينت_شوتدون": "hf_xet.hf_xet.force_sigint_shutdown",
    "هف_كسيت_هف_كسيت_هاش_فيليس": "hf_xet.hf_xet.hash_files",
    "هف_كسيت_هف_كسيت_وبلود_بايتات": "hf_xet.hf_xet.upload_bytes",
    "هف_كسيت_هف_كسيت_وبلود_فيليس": "hf_xet.hf_xet.upload_files",
}

HF_XET_CONSTS = {
}

IMPORT_MODULES = ['hf_xet', 'hf_xet.hf_xet']
IMPORT_CHECK = r"(?<![\w.])(?:hf_xet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HF_XET_HELP = [
    "# hf_xet - مكتبة hf_xet للغة APL",
]

_HF_XET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hf_xet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HF_XET_CONSTS:
        return HF_XET_CONSTS[word]
    if word in HF_XET_FUNCS:
        return HF_XET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HF_XET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HF_XET_TOKEN.sub(_hf_xet_replace, text)
