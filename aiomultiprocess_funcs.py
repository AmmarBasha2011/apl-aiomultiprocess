"""مولّد تلقائياً — مكتبة aiomultiprocess لـ APL.

مكتبة aiomultiprocess للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiomultiprocess، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOMULTIPROCESS_FUNCS = {
    "يومولتيبروسيس_أنواع_بروكسي_استثناء": "aiomultiprocess.types.ProxyException",
    "يومولتيبروسيس_أنواع_ونيت": "aiomultiprocess.types.Unit",
    "يومولتيبروسيس_بول_بول": "aiomultiprocess.pool.Pool",
    "يومولتيبروسيس_بول_بول_أغلق": "aiomultiprocess.pool.Pool.close",
    "يومولتيبروسيس_بول_بول_إنشاء_وركير": "aiomultiprocess.pool.Pool.create_worker",
    "يومولتيبروسيس_بول_بول_ابلي": "aiomultiprocess.pool.Pool.apply",
    "يومولتيبروسيس_بول_بول_اربط": "aiomultiprocess.pool.Pool.join",
    "يومولتيبروسيس_بول_بول_تيرمينات": "aiomultiprocess.pool.Pool.terminate",
    "يومولتيبروسيس_بول_بول_ريسولتس": "aiomultiprocess.pool.Pool.results",
    "يومولتيبروسيس_بول_بول_ستارماب": "aiomultiprocess.pool.Pool.starmap",
    "يومولتيبروسيس_بول_بول_طبّق": "aiomultiprocess.pool.Pool.map",
    "يومولتيبروسيس_بول_بول_فينيش_ورك": "aiomultiprocess.pool.Pool.finish_work",
    "يومولتيبروسيس_بول_بول_كويوي_ورك": "aiomultiprocess.pool.Pool.queue_work",
    "يومولتيبروسيس_بول_بول_لوب": "aiomultiprocess.pool.Pool.loop",
    "يومولتيبروسيس_بول_بول_نتيجة": "aiomultiprocess.pool.PoolResult",
    "يومولتيبروسيس_بول_بول_نتيجة_ريسولتس": "aiomultiprocess.pool.PoolResult.results",
    "يومولتيبروسيس_بول_بول_نتيجة_ريسولتس_جينيراتور": "aiomultiprocess.pool.PoolResult.results_generator",
    "يومولتيبروسيس_بول_بول_وركير": "aiomultiprocess.pool.PoolWorker",
    "يومولتيبروسيس_بول_بول_وركير_شغّل": "aiomultiprocess.pool.PoolWorker.run",
    "يومولتيبروسيس_بول_بول_ينيت": "aiomultiprocess.pool.Pool.init",
    "يومولتيبروسيس_ستشيدولير_راوند_روبين": "aiomultiprocess.scheduler.RoundRobin",
    "يومولتيبروسيس_ستشيدولير_راوند_روبين_ريجيستير_بروسيس": "aiomultiprocess.scheduler.RoundRobin.register_process",
    "يومولتيبروسيس_ستشيدولير_راوند_روبين_ريجيستير_كويوي": "aiomultiprocess.scheduler.RoundRobin.register_queue",
    "يومولتيبروسيس_ستشيدولير_راوند_روبين_ستشيدول_تاسك": "aiomultiprocess.scheduler.RoundRobin.schedule_task",
    "يومولتيبروسيس_ستشيدولير_راوند_روبين_كومبليت_تاسك": "aiomultiprocess.scheduler.RoundRobin.complete_task",
    "يومولتيبروسيس_ستشيدولير_ستشيدولير": "aiomultiprocess.scheduler.Scheduler",
    "يومولتيبروسيس_ستشيدولير_ستشيدولير_ريجيستير_بروسيس": "aiomultiprocess.scheduler.Scheduler.register_process",
    "يومولتيبروسيس_ستشيدولير_ستشيدولير_ريجيستير_كويوي": "aiomultiprocess.scheduler.Scheduler.register_queue",
    "يومولتيبروسيس_ستشيدولير_ستشيدولير_ستشيدول_تاسك": "aiomultiprocess.scheduler.Scheduler.schedule_task",
    "يومولتيبروسيس_ستشيدولير_ستشيدولير_كومبليت_تاسك": "aiomultiprocess.scheduler.Scheduler.complete_task",
    "يومولتيبروسيس_كور_بروسيس": "aiomultiprocess.core.Process",
    "يومولتيبروسيس_كور_بروسيس_أغلق": "aiomultiprocess.core.Process.close",
    "يومولتيبروسيس_كور_بروسيس_اربط": "aiomultiprocess.core.Process.join",
    "يومولتيبروسيس_كور_بروسيس_بدء": "aiomultiprocess.core.Process.start",
    "يومولتيبروسيس_كور_بروسيس_تيرمينات": "aiomultiprocess.core.Process.terminate",
    "يومولتيبروسيس_كور_بروسيس_شغّل_اسينك": "aiomultiprocess.core.Process.run_async",
    "يومولتيبروسيس_كور_بروسيس_كيل": "aiomultiprocess.core.Process.kill",
    "يومولتيبروسيس_كور_بروسيس_هل_اليف": "aiomultiprocess.core.Process.is_alive",
    "يومولتيبروسيس_كور_جلب_كونتيكست": "aiomultiprocess.core.get_context",
    "يومولتيبروسيس_كور_جلب_ماناجير": "aiomultiprocess.core.get_manager",
    "يومولتيبروسيس_كور_ضبط_بدء_ميثود": "aiomultiprocess.core.set_start_method",
    "يومولتيبروسيس_كور_ضبط_كونتيكست": "aiomultiprocess.core.set_context",
    "يومولتيبروسيس_كور_نوت_يمبليمينتيد": "aiomultiprocess.core.not_implemented",
    "يومولتيبروسيس_كور_وركير": "aiomultiprocess.core.Worker",
    "يومولتيبروسيس_كور_وركير_اربط": "aiomultiprocess.core.Worker.join",
    "يومولتيبروسيس_كور_وركير_شغّل_اسينك": "aiomultiprocess.core.Worker.run_async",
}

AIOMULTIPROCESS_CONSTS = {
    "يومولتيبروسيس_بول_CHILD_كونكورينسي": "aiomultiprocess.pool.CHILD_CONCURRENCY",
    "يومولتيبروسيس_بول_MAX_TASKS_PER_CHILD": "aiomultiprocess.pool.MAX_TASKS_PER_CHILD",
    "يومولتيبروسيس_كور_افتراضي_START_ميثود": "aiomultiprocess.core.DEFAULT_START_METHOD",
}

IMPORT_MODULES = ['aiomultiprocess', 'aiomultiprocess.core', 'aiomultiprocess.pool', 'aiomultiprocess.scheduler', 'aiomultiprocess.types']
IMPORT_CHECK = r"(?<![\w.])(?:aiomultiprocess)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOMULTIPROCESS_HELP = [
    "# aiomultiprocess - مكتبة aiomultiprocess للغة APL",
]

_AIOMULTIPROCESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiomultiprocess_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOMULTIPROCESS_CONSTS:
        return AIOMULTIPROCESS_CONSTS[word]
    if word in AIOMULTIPROCESS_FUNCS:
        return AIOMULTIPROCESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOMULTIPROCESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOMULTIPROCESS_TOKEN.sub(_aiomultiprocess_replace, text)
