"""مولّد تلقائياً — مكتبة oslotest لـ APL.

مكتبة oslotest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslotest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLOTEST_FUNCS = {
    "وسلوتيست_أساس_أساس_تيست_كاس": "oslotest.base.BaseTestCase",
    "وسلوتيست_أساس_أساس_تيست_كاس_أضف_كلينوب": "oslotest.base.BaseTestCase.addCleanup",
    "وسلوتيست_أساس_أساس_تيست_كاس_إنشاء_تيمبفيليس": "oslotest.base.BaseTestCase.create_tempfiles",
    "وسلوتيست_أساس_أساس_تيست_كاس_ضبط_وب": "oslotest.base.BaseTestCase.setUp",
    "وسلوتيست_اوتبوت_كابتور_اوتبوت": "oslotest.output.CaptureOutput",
    "وسلوتيست_اوتبوت_كابتور_اوتبوت_ضبط_وب": "oslotest.output.CaptureOutput.setUp",
    "وسلوتيست_تولس_إعداد_بارس_ارجومينتس": "oslotest.tools.config.parse_arguments",
    "وسلوتيست_تولس_إعداد_جلب_إعداد_بارسير": "oslotest.tools.config.get_config_parser",
    "وسلوتيست_سجل_كونفيجور_تسجيل": "oslotest.log.ConfigureLogging",
    "وسلوتيست_سجل_كونفيجور_تسجيل_ضبط_وب": "oslotest.log.ConfigureLogging.setUp",
    "وسلوتيست_كريتيفيل_إنشاء_ملف_ويث_كونتينت": "oslotest.createfile.CreateFileWithContent",
    "وسلوتيست_كريتيفيل_إنشاء_ملف_ويث_كونتينت_ضبط_وب": "oslotest.createfile.CreateFileWithContent.setUp",
    "وسلوتيست_مهلة_مهلة": "oslotest.timeout.Timeout",
    "وسلوتيست_مهلة_مهلة_ضبط_وب": "oslotest.timeout.Timeout.setUp",
    "وسلوتيست_مودوليس_ديسابل_مودول_فيكستور": "oslotest.modules.DisableModuleFixture",
    "وسلوتيست_مودوليس_ديسابل_مودول_فيكستور_ضبط_وب": "oslotest.modules.DisableModuleFixture.setUp",
    "وسلوتيست_موك_فيكستور_أساس": "oslotest.mock_fixture.Base",
    "وسلوتيست_موك_فيكستور_باتش_موك_مودول": "oslotest.mock_fixture.patch_mock_module",
    "وسلوتيست_موك_فيكستور_موك_اوتوسبيك_فيكستور": "oslotest.mock_fixture.MockAutospecFixture",
    "وسلوتيست_موك_فيكستور_موك_اوتوسبيك_فيكستور_ضبط_وب": "oslotest.mock_fixture.MockAutospecFixture.setUp",
}

OSLOTEST_CONSTS = {
    "وسلوتيست_أساس_أساس_تيست_كاس_افتراضي_مهلة": "oslotest.base.BaseTestCase.DEFAULT_TIMEOUT",
    "وسلوتيست_أساس_أساس_تيست_كاس_مهلة_سكالينج_عامل": "oslotest.base.BaseTestCase.TIMEOUT_SCALING_FACTOR",
    "وسلوتيست_سجل_كونفيجور_تسجيل_افتراضي_فورمات": "oslotest.log.ConfigureLogging.DEFAULT_FORMAT",
    "وسلوتيست_موك_فيكستور_TYPE_تشيكينج": "oslotest.mock_fixture.TYPE_CHECKING",
}

IMPORT_MODULES = ['oslotest', 'oslotest.base', 'oslotest.createfile', 'oslotest.log', 'oslotest.mock_fixture', 'oslotest.modules', 'oslotest.output', 'oslotest.timeout', 'oslotest.tools.config']
IMPORT_CHECK = r"(?<![\w.])(?:oslotest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLOTEST_HELP = [
    "# oslotest - مكتبة oslotest للغة APL",
]

_OSLOTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslotest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLOTEST_CONSTS:
        return OSLOTEST_CONSTS[word]
    if word in OSLOTEST_FUNCS:
        return OSLOTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLOTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLOTEST_TOKEN.sub(_oslotest_replace, text)
