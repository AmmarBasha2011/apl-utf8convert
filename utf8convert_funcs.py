"""مولّد تلقائياً — مكتبة utf8convert لـ APL.

مكتبة utf8convert للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية utf8convert، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UTF8CONVERT_FUNCS = {
    "وتف_8_كونفيرت_كلي_بروسيس_ديريكتوري": "utf8convert.cli.process_directory",
    "وتف_8_كونفيرت_كلي_برينت_سوماري": "utf8convert.cli.print_summary",
    "وتف_8_كونفيرت_كلي_ديتيكت_ينكودينج": "utf8convert.cli.detect_encoding",
    "وتف_8_كونفيرت_كلي_سوماري": "utf8convert.cli.Summary",
    "وتف_8_كونفيرت_كلي_سوماري_إلى_قاموس": "utf8convert.cli.Summary.to_dict",
    "وتف_8_كونفيرت_كلي_كونفيرت": "utf8convert.cli.convert",
    "وتف_8_كونفيرت_كلي_كونفيرت_إلى_وتف_8": "utf8convert.cli.convert_to_utf8",
    "وتف_8_كونفيرت_كلي_مين": "utf8convert.cli.main",
    "وتف_8_كونفيرت_كلي_هل_يكسكلوديد_دير": "utf8convert.cli.is_excluded_dir",
}

UTF8CONVERT_CONSTS = {
}

IMPORT_MODULES = ['utf8convert', 'utf8convert.cli']
IMPORT_CHECK = r"(?<![\w.])(?:utf8convert)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UTF8CONVERT_HELP = [
    "# utf8convert - مكتبة utf8convert للغة APL",
]

_UTF8CONVERT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _utf8convert_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UTF8CONVERT_CONSTS:
        return UTF8CONVERT_CONSTS[word]
    if word in UTF8CONVERT_FUNCS:
        return UTF8CONVERT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UTF8CONVERT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UTF8CONVERT_TOKEN.sub(_utf8convert_replace, text)
