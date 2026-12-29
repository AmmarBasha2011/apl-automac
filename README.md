Last updated: 2026-12-08

# مكتبة automac للغة APL

مكتبة automac للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `automac`.

## التثبيت

```
عمار مكتبة تحميل automac
```

أو من داخل مشروعك:

```apl
استورد automac
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `automac`، فلازم تكون متسطبة:

```
pip install automac
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 35، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتوماك_اناليسير_أساس_اناليسير` | `automac.analyser.BaseAnalyser` | دالة |
| `اوتوماك_اناليسير_ريجريسيون_اناليسير` | `automac.analyser.RegressionAnalyser` | دالة |
| `اوتوماك_اناليسير_ريجريسيون_اناليسير_بلوت_ريجريسيون_ريسولتس` | `automac.analyser.RegressionAnalyser.plot_regression_results` | دالة |
| `اوتوماك_اناليسير_ريجريسيون_اناليسير_ريجريسيون_ميتريكس` | `automac.analyser.RegressionAnalyser.regression_metrics` | دالة |
| `اوتوماك_اناليسير_ريجريسيون_اناليسير_فاليداتيون_كورف_بلوتير` | `automac.analyser.RegressionAnalyser.validation_curve_plotter` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير` | `automac.analyser.ClassificationAnalyser` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_اوك_كورف_سافير` | `automac.analyser.ClassificationAnalyser.auc_curve_saver` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_سكور_كومباريسون` | `automac.analyser.ClassificationAnalyser.score_comparison` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_فاليداتيون_كورف_بلوتير` | `automac.analyser.ClassificationAnalyser.validation_curve_plotter` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_كاليبيراتيون_كورف` | `automac.analyser.ClassificationAnalyser.caliberation_curve` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_كروس_فاليداتور` | `automac.analyser.ClassificationAnalyser.cross_validator` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_كلاسيفيكاتيون_ريبورت_كومباريسون` | `automac.analyser.ClassificationAnalyser.classification_report_comparison` | دالة |
| `اوتوماك_اناليسير_كلاسيفيكاتيون_اناليسير_ليرنينج_كورف_سافير` | `automac.analyser.ClassificationAnalyser.learning_curve_saver` | دالة |
| `اوتوماك_اوتوتون_ريجريسيون_تونير` | `automac.autotune.RegressionTuner` | دالة |
| `اوتوماك_اوتوتون_ريجريسيون_تونير_تون` | `automac.autotune.RegressionTuner.tune` | دالة |
| `اوتوماك_اوتوتون_كلاسيفيكاتيون_تونير` | `automac.autotune.ClassificationTuner` | دالة |
| `اوتوماك_اوتوتون_كلاسيفيكاتيون_تونير_تون` | `automac.autotune.ClassificationTuner.tune` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج` | `automac.feature_engineering.AdvancedFeatureEngineering` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_إنشاء_كثير_حدود_فيتوريس` | `automac.feature_engineering.AdvancedFeatureEngineering.create_polynomial_features` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_إنشاء_ينتيراكتيونس` | `automac.feature_engineering.AdvancedFeatureEngineering.create_interactions` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_ابلي_بكا_فيتوريس` | `automac.feature_engineering.AdvancedFeatureEngineering.apply_pca_features` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_ابلي_بوروتا_سيليكتيون` | `automac.feature_engineering.AdvancedFeatureEngineering.apply_boruta_selection` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_ادفانسيد_فيتور_ينجينيرينج_ريكورسيف_فيتور_اديتيون` | `automac.feature_engineering.AdvancedFeatureEngineering.recursive_feature_addition` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك` | `automac.feature_engineering.FeatureImportance` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_احذف_مولتيكولينيريتي` | `automac.feature_engineering.FeatureImportance.remove_multicollinearity` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_جلب_فيتور_يمبورتانسيس` | `automac.feature_engineering.FeatureImportance.get_feature_importances` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_فيت_كل_عند_ونك` | `automac.feature_engineering.FeatureImportance.fit_all_at_once` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_هاندل_اوتليرس` | `automac.feature_engineering.FeatureImportance.handle_outliers` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_يمبورتانك_يكستراكت_يمبورتانت_فيتور` | `automac.feature_engineering.FeatureImportance.extract_important_feature` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج` | `automac.feature_engineering.FeatureEngineering` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_سكال_فيتوريس` | `automac.feature_engineering.FeatureEngineering.scale_features` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_فيت_كل_عند_ونك` | `automac.feature_engineering.FeatureEngineering.fit_all_at_once` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_ينكود_تارجيت` | `automac.feature_engineering.FeatureEngineering.encode_target` | دالة |
| `اوتوماك_فيتور_ينجينيرينج_فيتور_ينجينيرينج_ينكود_كاتيجوريس` | `automac.feature_engineering.FeatureEngineering.encode_categories` | دالة |
| `اوتوماك_نص_ترانسفورم` | `automac.text.transform` | دالة |
