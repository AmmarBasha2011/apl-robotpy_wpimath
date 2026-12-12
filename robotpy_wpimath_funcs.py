"""مولّد تلقائياً — مكتبة robotpy_wpimath لـ APL.

مكتبة robotpy_wpimath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wpimath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTPY_WPIMATH_FUNCS = {
    "وبيماث_ونيتس_ثوانٍ_إلى_ميليسيكوندس": "wpimath.units.secondsToMilliseconds",
    "وبيماث_ونيتس_ديجريس_إلى_روتاتيونس": "wpimath.units.degreesToRotations",
    "وبيماث_ونيتس_راديانس_إلى_روتاتيونس": "wpimath.units.radiansToRotations",
    "وبيماث_ونيتس_راديانس_بير_ثانية_إلى_روتاتيونس_بير_دقيقة": "wpimath.units.radiansPerSecondToRotationsPerMinute",
    "وبيماث_ونيتس_روتاتيونس_إلى_ديجريس": "wpimath.units.rotationsToDegrees",
    "وبيماث_ونيتس_روتاتيونس_إلى_راديانس": "wpimath.units.rotationsToRadians",
    "وبيماث_ونيتس_روتاتيونس_بير_دقيقة_إلى_راديانس_بير_ثانية": "wpimath.units.rotationsPerMinuteToRadiansPerSecond",
    "وبيماث_ونيتس_فيت_إلى_ميتيرس": "wpimath.units.feetToMeters",
    "وبيماث_ونيتس_كيلوجرامس_إلى_لبس": "wpimath.units.kilogramsToLbs",
    "وبيماث_ونيتس_لبس_إلى_كيلوجرامس": "wpimath.units.lbsToKilograms",
    "وبيماث_ونيتس_ميتيرس_إلى_فيت": "wpimath.units.metersToFeet",
    "وبيماث_ونيتس_ميتيرس_إلى_ينتشيس": "wpimath.units.metersToInches",
    "وبيماث_ونيتس_ميليسيكوندس_إلى_ثوانٍ": "wpimath.units.millisecondsToSeconds",
    "وبيماث_ونيتس_ينتشيس_إلى_ميتيرس": "wpimath.units.inchesToMeters",
}

ROBOTPY_WPIMATH_CONSTS = {
}

IMPORT_MODULES = ['wpimath', 'wpimath.units']
IMPORT_CHECK = r"(?<![\w.])(?:wpimath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTPY_WPIMATH_HELP = [
    "# robotpy_wpimath - مكتبة robotpy_wpimath للغة APL",
]

_ROBOTPY_WPIMATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotpy_wpimath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTPY_WPIMATH_CONSTS:
        return ROBOTPY_WPIMATH_CONSTS[word]
    if word in ROBOTPY_WPIMATH_FUNCS:
        return ROBOTPY_WPIMATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTPY_WPIMATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTPY_WPIMATH_TOKEN.sub(_robotpy_wpimath_replace, text)
