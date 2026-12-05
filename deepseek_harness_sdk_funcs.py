"""مولّد تلقائياً — مكتبة deepseek_harness_sdk لـ APL.

مكتبة deepseek_harness للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deepseek_harness، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEEPSEEK_HARNESS_SDK_FUNCS = {
    "ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس": "deepseek_harness.api.DeepSeekHarness",
    "ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_أغلق": "deepseek_harness.api.DeepSeekHarness.close",
    "ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_إعداد": "deepseek_harness.api.DeepSeekHarnessConfig",
    "ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_بدء": "deepseek_harness.api.DeepSeekHarness.start",
    "ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_بدء_سيسيون": "deepseek_harness.api.DeepSeekHarness.start_session",
    "ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_ريسوم_سيسيون": "deepseek_harness.api.DeepSeekHarness.resume_session",
    "ديبسيك_هارنيس_ابي_ديب_ابحث_هارنيس_شغّل": "deepseek_harness.api.DeepSeekHarness.run",
    "ديبسيك_هارنيس_ابي_سيسيون": "deepseek_harness.api.Session",
    "ديبسيك_هارنيس_ابي_سيسيون_جلب_وركينج_ديريكتوري": "deepseek_harness.api.Session.get_working_directory",
    "ديبسيك_هارنيس_ابي_سيسيون_شغّل": "deepseek_harness.api.Session.run",
    "ديبسيك_هارنيس_ابي_سيسيون_ضبط_وركينج_ديريكتوري": "deepseek_harness.api.Session.set_working_directory",
    "ديبسيك_هارنيس_ابي_شغّل_نتيجة": "deepseek_harness.api.RunResult",
    "ديبسيك_هارنيس_ابي_فينال_ريسبونس": "deepseek_harness.api.final_response",
    "ديبسيك_هارنيس_ابي_فينيش_ريسون": "deepseek_harness.api.finish_reason",
    "ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون": "deepseek_harness.client.NotificationSubscription",
    "ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون_أغلق": "deepseek_harness.client.NotificationSubscription.close",
    "ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون_التالي": "deepseek_harness.client.NotificationSubscription.next",
    "ديبسيك_هارنيس_كلينت_نوتيفيكاتيون_سوبسكريبتيون_درين": "deepseek_harness.client.NotificationSubscription.drain",
    "ديبسيك_هارنيس_كلينت_هارنيس_إعداد": "deepseek_harness.client.HarnessConfig",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت": "deepseek_harness.client.HarnessClient",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_أغلق": "deepseek_harness.client.HarnessClient.close",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_التالي_ريكويست": "deepseek_harness.client.HarnessClient.next_request",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_التالي_نوتيفيكاتيون": "deepseek_harness.client.HarnessClient.next_notification",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_بدء": "deepseek_harness.client.HarnessClient.start",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_جلب_وركينج_ديريكتوري": "deepseek_harness.client.HarnessClient.get_working_directory",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريسبوند": "deepseek_harness.client.HarnessClient.respond",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريسبوند_خطأ": "deepseek_harness.client.HarnessClient.respond_error",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريسوم_سيسيون": "deepseek_harness.client.HarnessClient.resume_session",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ريكويست": "deepseek_harness.client.HarnessClient.request",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_سوبسكريب_سيسيون_نوتيفيكاتيونس": "deepseek_harness.client.HarnessClient.subscribe_session_notifications",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_سوبسكريب_نوتيفيكاتيونس": "deepseek_harness.client.HarnessClient.subscribe_notifications",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_سيسيون_برومبت": "deepseek_harness.client.HarnessClient.session_prompt",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ضبط_وركينج_ديريكتوري": "deepseek_harness.client.HarnessClient.set_working_directory",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_نوتيفي": "deepseek_harness.client.HarnessClient.notify",
    "ديبسيك_هارنيس_كلينت_هارنيس_كلينت_ينيتياليز": "deepseek_harness.client.HarnessClient.initialize",
    "ديبسيك_هارنيس_موديلس_ابروفال_ريكويست_بارامس": "deepseek_harness.models.ApprovalRequestParams",
    "ديبسيك_هارنيس_موديلس_ابروفال_ريكويست_نتيجة": "deepseek_harness.models.ApprovalRequestResult",
    "ديبسيك_هارنيس_موديلس_ريسوم_سيسيون_خيارات": "deepseek_harness.models.ResumeSessionOptions",
    "ديبسيك_هارنيس_موديلس_سيرفير_معلومات": "deepseek_harness.models.ServerInfo",
    "ديبسيك_هارنيس_موديلس_كوماند_خطأ_نتيجة": "deepseek_harness.models.CommandErrorResult",
    "ديبسيك_هارنيس_موديلس_كوماند_سوكسيس_نتيجة": "deepseek_harness.models.CommandSuccessResult",
    "ديبسيك_هارنيس_موديلس_كوماند_يكسيكوتيون": "deepseek_harness.models.CommandExecution",
    "ديبسيك_هارنيس_موديلس_نوتيفيكاتيون": "deepseek_harness.models.Notification",
    "ديبسيك_هارنيس_موديلس_وسير_كويستيون_انسوير": "deepseek_harness.models.UserQuestionAnswer",
    "ديبسيك_هارنيس_موديلس_وسير_كويستيون_انسوير_عنصر": "deepseek_harness.models.UserQuestionAnswerItem",
    "ديبسيك_هارنيس_موديلس_وسير_كويستيون_ريكويست": "deepseek_harness.models.UserQuestionRequest",
    "ديبسيك_هارنيس_موديلس_ينكومينج_ريكويست": "deepseek_harness.models.IncomingRequest",
    "ديبسيك_هارنيس_موديلس_ينيتياليز_ريسبونس": "deepseek_harness.models.InitializeResponse",
    "ديبسيك_هارنيس_وفيك_ريكالكولات": "deepseek_harness.office.recalculate",
    "ديبسيك_هارنيس_وفيك_ريندير_يماجيس": "deepseek_harness.office.render_images",
    "ديبسيك_هارنيس_وفيك_ريندير_يماجيس_نتيجة": "deepseek_harness.office.RenderImagesResult",
    "ديبسيك_هارنيس_وفيك_رينديريد_يماج": "deepseek_harness.office.RenderedImage",
    "ديبسيك_هارنيس_وفيك_كونفيرت": "deepseek_harness.office.convert",
    "ديبسيك_هارنيس_وفيك_كونفيرسيون_نتيجة": "deepseek_harness.office.ConversionResult",
    "ديبسيك_هارنيس_وفيك_وفيك_خطأ": "deepseek_harness.office.OfficeError",
    "ديبسيك_هارنيس_وفيك_وفيك_خيارات": "deepseek_harness.office.OfficeOptions",
    "ديبسيك_هارنيس_وفيك_يماج_ريكتانجل": "deepseek_harness.office.ImageRectangle",
    "ديبسيك_هارنيس_يرورس_ترانسبورت_كلوسيد_خطأ": "deepseek_harness.errors.TransportClosedError",
    "ديبسيك_هارنيس_يرورس_جسون_ربك_خطأ": "deepseek_harness.errors.JsonRpcError",
    "ديبسيك_هارنيس_يرورس_سدك_بروتوكول_خطأ": "deepseek_harness.errors.SdkProtocolError",
    "ديبسيك_هارنيس_يرورس_هارنيس_خطأ": "deepseek_harness.errors.HarnessError",
}

DEEPSEEK_HARNESS_SDK_CONSTS = {
}

IMPORT_MODULES = ['deepseek_harness', 'deepseek_harness.api', 'deepseek_harness.client', 'deepseek_harness.errors', 'deepseek_harness.models', 'deepseek_harness.office']
IMPORT_CHECK = r"(?<![\w.])(?:deepseek_harness)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEEPSEEK_HARNESS_SDK_HELP = [
    "# deepseek_harness_sdk - مكتبة deepseek_harness للغة APL",
]

_DEEPSEEK_HARNESS_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deepseek_harness_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEEPSEEK_HARNESS_SDK_CONSTS:
        return DEEPSEEK_HARNESS_SDK_CONSTS[word]
    if word in DEEPSEEK_HARNESS_SDK_FUNCS:
        return DEEPSEEK_HARNESS_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEEPSEEK_HARNESS_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEEPSEEK_HARNESS_SDK_TOKEN.sub(_deepseek_harness_sdk_replace, text)
