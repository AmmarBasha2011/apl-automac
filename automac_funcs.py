"""مولّد تلقائياً — مكتبة automac لـ APL.

مكتبة automac للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية automac، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOMAC_FUNCS = {
    "اوتوماك_اناليسير_أساس_اناليسير": "automac.analyser.BaseAnalyser",
    "اوتوماك_اناليسير_ريجريسيون_اناليسير": "automac.analyser.RegressionAnalyser",
    "اوتوماك_اناليسير_ريجريسيون_اناليسير_بلوت_ريجريسيون_ريسولتس": "automac.analyser.RegressionAnalyser.plot_regression_results",
    "اوتوماك_اناليسير_ريجريسيون_اناليسير_ريجريسيون_ميتريكس": "automac.analyser.RegressionAnalyser.regression_metrics",
    "اوتوماك_اناليسير_ريجريسيون_اناليسير_فاليداتيون_كورف_بلوتير": "automac.analyser.RegressionAnalyser.validation_curve_plotter",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير": "automac.analyser.ClassificationAnalyser",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_اوك_كورف_سافير": "automac.analyser.ClassificationAnalyser.auc_curve_saver",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_سكور_كومباريسون": "automac.analyser.ClassificationAnalyser.score_comparison",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_فاليداتيون_كورف_بلوتير": "automac.analyser.ClassificationAnalyser.validation_curve_plotter",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_كاليبيراتيون_كورف": "automac.analyser.ClassificationAnalyser.caliberation_curve",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_كروس_فاليداتور": "automac.analyser.ClassificationAnalyser.cross_validator",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_كلاسيفيكاتيون_ريبورت_كومباريسون": "automac.analyser.ClassificationAnalyser.classification_report_comparison",
    "اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_ليرنينج_كورف_سافير": "automac.analyser.ClassificationAnalyser.learning_curve_saver",
    "اوتوماك_اوتوتون_ريجريسيون_تونير": "automac.autotune.RegressionTuner",
    "اوتوماك_اوتوتون_ريجريسيون_تونير_تون": "automac.autotune.RegressionTuner.tune",
    "اوتوماك_اوتوتون_كلاسيفيكاتيون_تونير": "automac.autotune.ClassificationTuner",
    "اوتوماك_اوتوتون_كلاسيفيكاتيون_تونير_تون": "automac.autotune.ClassificationTuner.tune",
    "اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج": "automac.feature_engineering.AdvancedFeatureEngineering",
    "اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_إنشاء_كثير_حدود_فيتوريس": "automac.feature_engineering.AdvancedFeatureEngineering.create_polynomial_features",
    "اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_إنشاء_ينتيراكتيونس": "automac.feature_engineering.AdvancedFeatureEngineering.create_interactions",
    "اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_ابلي_بكا_فيتوريس": "automac.feature_engineering.AdvancedFeatureEngineering.apply_pca_features",
    "اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_ابلي_بوروتا_سيليكتيون": "automac.feature_engineering.AdvancedFeatureEngineering.apply_boruta_selection",
    "اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_ريكورسيف_فيتور_اديتيون": "automac.feature_engineering.AdvancedFeatureEngineering.recursive_feature_addition",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك": "automac.feature_engineering.FeatureImportance",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_احذف_مولتيكولينيريتي": "automac.feature_engineering.FeatureImportance.remove_multicollinearity",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_جلب_فيتور_يمبورتانسيس": "automac.feature_engineering.FeatureImportance.get_feature_importances",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_فيت_كل_عند_ونك": "automac.feature_engineering.FeatureImportance.fit_all_at_once",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_هاندل_اوتليرس": "automac.feature_engineering.FeatureImportance.handle_outliers",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_يكستراكت_يمبورتانت_فيتور": "automac.feature_engineering.FeatureImportance.extract_important_feature",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج": "automac.feature_engineering.FeatureEngineering",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_سكال_فيتوريس": "automac.feature_engineering.FeatureEngineering.scale_features",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_فيت_كل_عند_ونك": "automac.feature_engineering.FeatureEngineering.fit_all_at_once",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_ينكود_تارجيت": "automac.feature_engineering.FeatureEngineering.encode_target",
    "اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_ينكود_كاتيجوريس": "automac.feature_engineering.FeatureEngineering.encode_categories",
    "اوتوماك_نص_ترانسفورم": "automac.text.transform",
}

AUTOMAC_CONSTS = {
}

IMPORT_MODULES = ['automac', 'automac.analyser', 'automac.autotune', 'automac.feature_engineering', 'automac.text']
IMPORT_CHECK = r"(?<![\w.])(?:automac)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOMAC_HELP = [
    "# automac - مكتبة automac للغة APL",
]

_AUTOMAC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _automac_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOMAC_CONSTS:
        return AUTOMAC_CONSTS[word]
    if word in AUTOMAC_FUNCS:
        return AUTOMAC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOMAC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOMAC_TOKEN.sub(_automac_replace, text)
