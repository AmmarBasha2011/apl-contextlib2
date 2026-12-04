"""مولّد تلقائياً — مكتبة contextlib2 لـ APL.

مكتبة contextlib2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية contextlib2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTEXTLIB2_FUNCS = {
    "كونتيكستليب_2_اسينك_كونتيكست_مزخرف": "contextlib2.AsyncContextDecorator",
    "كونتيكستليب_2_اسينك_يكسيت_ستاك": "contextlib2.AsyncExitStack",
    "كونتيكستليب_2_اسينك_يكسيت_ستاك_اكلوس": "contextlib2.AsyncExitStack.aclose",
    "كونتيكستليب_2_اسينك_يكسيت_ستاك_بوش_اسينك_رد_نداء": "contextlib2.AsyncExitStack.push_async_callback",
    "كونتيكستليب_2_اسينك_يكسيت_ستاك_بوش_اسينك_يكسيت": "contextlib2.AsyncExitStack.push_async_exit",
    "كونتيكستليب_2_اسينك_يكسيت_ستاك_ينتير_اسينك_كونتيكست": "contextlib2.AsyncExitStack.enter_async_context",
    "كونتيكستليب_2_اسينكونتيكستماناجير": "contextlib2.asynccontextmanager",
    "كونتيكستليب_2_اكلوسينج": "contextlib2.aclosing",
    "كونتيكستليب_2_ريديريكت_ستداوت": "contextlib2.redirect_stdout",
    "كونتيكستليب_2_ريديريكت_ستدير": "contextlib2.redirect_stderr",
    "كونتيكستليب_2_سوبريس": "contextlib2.suppress",
    "كونتيكستليب_2_كلوسينج": "contextlib2.closing",
    "كونتيكستليب_2_كونتيكست_ستاك": "contextlib2.ContextStack",
    "كونتيكستليب_2_كونتيكست_ستاك_بريسيرف": "contextlib2.ContextStack.preserve",
    "كونتيكستليب_2_كونتيكست_ستاك_ريجيستير": "contextlib2.ContextStack.register",
    "كونتيكستليب_2_كونتيكست_ستاك_ريجيستير_يكسيت": "contextlib2.ContextStack.register_exit",
    "كونتيكستليب_2_كونتيكست_مزخرف": "contextlib2.ContextDecorator",
    "كونتيكستليب_2_كونتيكست_مزخرف_ريفريش_كم": "contextlib2.ContextDecorator.refresh_cm",
    "كونتيكستليب_2_كونتيكستماناجير": "contextlib2.contextmanager",
    "كونتيكستليب_2_مجرد_اسينك_كونتيكست_ماناجير": "contextlib2.AbstractAsyncContextManager",
    "كونتيكستليب_2_مجرد_كونتيكست_ماناجير": "contextlib2.AbstractContextManager",
    "كونتيكستليب_2_نولكونتيكست": "contextlib2.nullcontext",
    "كونتيكستليب_2_يكسيت_ستاك": "contextlib2.ExitStack",
    "كونتيكستليب_2_يكسيت_ستاك_أغلق": "contextlib2.ExitStack.close",
}

CONTEXTLIB2_CONSTS = {
}

IMPORT_MODULES = ['contextlib2']
IMPORT_CHECK = r"(?<![\w.])(?:contextlib2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTEXTLIB2_HELP = [
    "# contextlib2 - مكتبة contextlib2 للغة APL",
]

_CONTEXTLIB2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _contextlib2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTEXTLIB2_CONSTS:
        return CONTEXTLIB2_CONSTS[word]
    if word in CONTEXTLIB2_FUNCS:
        return CONTEXTLIB2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTEXTLIB2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTEXTLIB2_TOKEN.sub(_contextlib2_replace, text)
