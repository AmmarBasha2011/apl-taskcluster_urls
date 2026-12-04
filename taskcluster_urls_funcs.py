"""مولّد تلقائياً — مكتبة taskcluster_urls لـ APL.

مكتبة taskcluster_urls للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية taskcluster_urls، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TASKCLUSTER_URLS_FUNCS = {
    "تاسكلوستير_ورلس_ابي": "taskcluster_urls.api",
    "تاسكلوستير_ورلس_ابي_ريفيرينك": "taskcluster_urls.api_reference",
    "تاسكلوستير_ورلس_ابي_ريفيرينك_ستشيما": "taskcluster_urls.api_reference_schema",
    "تاسكلوستير_ورلس_ابي_مانيفيست": "taskcluster_urls.api_manifest",
    "تاسكلوستير_ورلس_ابي_مانيفيست_ستشيما": "taskcluster_urls.api_manifest_schema",
    "تاسكلوستير_ورلس_تيست_روت_ورل": "taskcluster_urls.test_root_url",
    "تاسكلوستير_ورلس_دوكس": "taskcluster_urls.docs",
    "تاسكلوستير_ورلس_ستشيما": "taskcluster_urls.schema",
    "تاسكلوستير_ورلس_ميتاداتا_ميتاستشيما": "taskcluster_urls.metadata_metaschema",
    "تاسكلوستير_ورلس_نورماليز_روت_ورل": "taskcluster_urls.normalize_root_url",
    "تاسكلوستير_ورلس_وي": "taskcluster_urls.ui",
    "تاسكلوستير_ورلس_يكستشانج_ريفيرينك": "taskcluster_urls.exchange_reference",
    "تاسكلوستير_ورلس_يكستشانجيس_ريفيرينك_ستشيما": "taskcluster_urls.exchanges_reference_schema",
}

TASKCLUSTER_URLS_CONSTS = {
}

IMPORT_MODULES = ['taskcluster_urls']
IMPORT_CHECK = r"(?<![\w.])(?:taskcluster_urls)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TASKCLUSTER_URLS_HELP = [
    "# taskcluster_urls - مكتبة taskcluster_urls للغة APL",
]

_TASKCLUSTER_URLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _taskcluster_urls_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TASKCLUSTER_URLS_CONSTS:
        return TASKCLUSTER_URLS_CONSTS[word]
    if word in TASKCLUSTER_URLS_FUNCS:
        return TASKCLUSTER_URLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TASKCLUSTER_URLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TASKCLUSTER_URLS_TOKEN.sub(_taskcluster_urls_replace, text)
