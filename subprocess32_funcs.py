"""مولّد تلقائياً — مكتبة subprocess32 لـ APL.

مكتبة subprocess32 — مكتبة subprocess32 للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية subprocess، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUBPROCESS32_FUNCS = {
    "سوبروسيس_32_استدعاء": "subprocess.call",
    "سوبروسيس_32_بوبين": "subprocess.Popen",
    "سوبروسيس_32_بوبين_انتظار": "subprocess.Popen.wait",
    "سوبروسيس_32_بوبين_بول": "subprocess.Popen.poll",
    "سوبروسيس_32_بوبين_تيرمينات": "subprocess.Popen.terminate",
    "سوبروسيس_32_بوبين_سيند_سيجنال": "subprocess.Popen.send_signal",
    "سوبروسيس_32_بوبين_كومونيكات": "subprocess.Popen.communicate",
    "سوبروسيس_32_بوبين_كيل": "subprocess.Popen.kill",
    "سوبروسيس_32_تشيك_استدعاء": "subprocess.check_call",
    "سوبروسيس_32_تشيك_اوتبوت": "subprocess.check_output",
    "سوبروسيس_32_جيتاوتبوت": "subprocess.getoutput",
    "سوبروسيس_32_جيتستاتوساوتبوت": "subprocess.getstatusoutput",
    "سوبروسيس_32_سوبروسيس_خطأ": "subprocess.SubprocessError",
    "سوبروسيس_32_شغّل": "subprocess.run",
    "سوبروسيس_32_قائمة_2_كمدلين": "subprocess.list2cmdline",
    "سوبروسيس_32_كاليد_بروسيس_خطأ": "subprocess.CalledProcessError",
    "سوبروسيس_32_كومبليتيد_بروسيس": "subprocess.CompletedProcess",
    "سوبروسيس_32_كومبليتيد_بروسيس_تشيك_ريتورنكود": "subprocess.CompletedProcess.check_returncode",
    "سوبروسيس_32_مهلة_منتهي": "subprocess.TimeoutExpired",
}

SUBPROCESS32_CONSTS = {
    "سوبروسيس_32_PIPE": "subprocess.PIPE",
    "سوبروسيس_32_ديفنول": "subprocess.DEVNULL",
    "سوبروسيس_32_ستداوت": "subprocess.STDOUT",
}

IMPORT_MODULES = ['subprocess']
IMPORT_CHECK = r"(?<![\w.])(?:subprocess)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUBPROCESS32_HELP = [
    "# subprocess32 - مكتبة subprocess32 — مكتبة subprocess32 للغة APL للغة APL",
]

_SUBPROCESS32_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _subprocess32_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUBPROCESS32_CONSTS:
        return SUBPROCESS32_CONSTS[word]
    if word in SUBPROCESS32_FUNCS:
        return SUBPROCESS32_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUBPROCESS32_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUBPROCESS32_TOKEN.sub(_subprocess32_replace, text)
