"""مولّد تلقائياً — مكتبة paramiko_expect لـ APL.

مكتبة paramiko_expect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paramiko_expect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARAMIKO_EXPECT_FUNCS = {
    "باراميكو_يكسبيكت_SSH_كلينت_ينتيراكتيون": "paramiko_expect.SSHClientInteraction",
    "باراميكو_يكسبيكت_SSH_كلينت_ينتيراكتيون_أغلق": "paramiko_expect.SSHClientInteraction.close",
    "باراميكو_يكسبيكت_SSH_كلينت_ينتيراكتيون_خذ_كونترول": "paramiko_expect.SSHClientInteraction.take_control",
    "باراميكو_يكسبيكت_SSH_كلينت_ينتيراكتيون_ذيل": "paramiko_expect.SSHClientInteraction.tail",
    "باراميكو_يكسبيكت_SSH_كلينت_ينتيراكتيون_سيند": "paramiko_expect.SSHClientInteraction.send",
    "باراميكو_يكسبيكت_SSH_كلينت_ينتيراكتيون_يكسبيكت": "paramiko_expect.SSHClientInteraction.expect",
    "باراميكو_يكسبيكت_افتراضي_اوتبوت_فونك": "paramiko_expect.default_output_func",
    "باراميكو_يكسبيكت_ستريب_انسي_كوديس": "paramiko_expect.strip_ansi_codes",
}

PARAMIKO_EXPECT_CONSTS = {
    "باراميكو_يكسبيكت_MAX_مهلة": "paramiko_expect.MAX_TIMEOUT",
}

IMPORT_MODULES = ['paramiko_expect']
IMPORT_CHECK = r"(?<![\w.])(?:paramiko_expect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARAMIKO_EXPECT_HELP = [
    "# paramiko_expect - مكتبة paramiko_expect للغة APL",
]

_PARAMIKO_EXPECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paramiko_expect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARAMIKO_EXPECT_CONSTS:
        return PARAMIKO_EXPECT_CONSTS[word]
    if word in PARAMIKO_EXPECT_FUNCS:
        return PARAMIKO_EXPECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARAMIKO_EXPECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARAMIKO_EXPECT_TOKEN.sub(_paramiko_expect_replace, text)
