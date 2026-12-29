Last updated: 2026-12-02

# مكتبة lime للغة APL

تفسير تنبؤات النماذج محليا. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lime`.

## التثبيت

```
عمار مكتبة تحميل lime
```

أو من داخل مشروعك:

```apl
استورد lime
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lime`، فلازم تكون متسطبة:

```
pip install lime
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 68، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لايم_ديسكريتيز_أساس_ديسكريتيزير` | `lime.discretize.BaseDiscretizer` | دالة |
| `لايم_ديسكريتيز_أساس_ديسكريتيزير_بينس` | `lime.discretize.BaseDiscretizer.bins` | دالة |
| `لايم_ديسكريتيز_أساس_ديسكريتيزير_جلب_ونديسكريتيز_قيم` | `lime.discretize.BaseDiscretizer.get_undiscretize_values` | دالة |
| `لايم_ديسكريتيز_أساس_ديسكريتيزير_ديسكريتيز` | `lime.discretize.BaseDiscretizer.discretize` | دالة |
| `لايم_ديسكريتيز_أساس_ديسكريتيزير_ونديسكريتيز` | `lime.discretize.BaseDiscretizer.undiscretize` | دالة |
| `لايم_ديسكريتيز_إحصاءات_ديسكريتيزير` | `lime.discretize.StatsDiscretizer` | دالة |
| `لايم_ديسكريتيز_إحصاءات_ديسكريتيزير_بينس` | `lime.discretize.StatsDiscretizer.bins` | دالة |
| `لايم_ديسكريتيز_ديسيل_ديسكريتيزير` | `lime.discretize.DecileDiscretizer` | دالة |
| `لايم_ديسكريتيز_ديسيل_ديسكريتيزير_بينس` | `lime.discretize.DecileDiscretizer.bins` | دالة |
| `لايم_ديسكريتيز_كوارتيل_ديسكريتيزير` | `lime.discretize.QuartileDiscretizer` | دالة |
| `لايم_ديسكريتيز_كوارتيل_ديسكريتيزير_بينس` | `lime.discretize.QuartileDiscretizer.bins` | دالة |
| `لايم_ديسكريتيز_ينتروبي_ديسكريتيزير` | `lime.discretize.EntropyDiscretizer` | دالة |
| `لايم_ديسكريتيز_ينتروبي_ديسكريتيزير_بينس` | `lime.discretize.EntropyDiscretizer.bins` | دالة |
| `لايم_سوبمودولار_بيك_سوبمودولار_بيك` | `lime.submodular_pick.SubmodularPick` | دالة |
| `لايم_ليم_أساس_ليم_أساس` | `lime.lime_base.LimeBase` | دالة |
| `لايم_ليم_أساس_ليم_أساس_جينيرات_لارس_مسار` | `lime.lime_base.LimeBase.generate_lars_path` | دالة |
| `لايم_ليم_أساس_ليم_أساس_فوروارد_سيليكتيون` | `lime.lime_base.LimeBase.forward_selection` | دالة |
| `لايم_ليم_أساس_ليم_أساس_فيتور_سيليكتيون` | `lime.lime_base.LimeBase.feature_selection` | دالة |
| `لايم_ليم_أساس_ليم_أساس_يكسبلين_ينستانك_ويث_بيانات` | `lime.lime_base.LimeBase.explain_instance_with_data` | دالة |
| `لايم_ليم_تابولار_تابل_دومين_مابير` | `lime.lime_tabular.TableDomainMapper` | دالة |
| `لايم_ليم_تابولار_تابل_دومين_مابير_طبّق_يكسب_يدس` | `lime.lime_tabular.TableDomainMapper.map_exp_ids` | دالة |
| `لايم_ليم_تابولار_تابل_دومين_مابير_فيسواليز_ينستانك_هتمل` | `lime.lime_tabular.TableDomainMapper.visualize_instance_html` | دالة |
| `لايم_ليم_تابولار_ريكورينت_تابولار_يكسبلينير` | `lime.lime_tabular.RecurrentTabularExplainer` | دالة |
| `لايم_ليم_تابولار_ريكورينت_تابولار_يكسبلينير_يكسبلين_ينستانك` | `lime.lime_tabular.RecurrentTabularExplainer.explain_instance` | دالة |
| `لايم_ليم_تابولار_ليم_تابولار_يكسبلينير` | `lime.lime_tabular.LimeTabularExplainer` | دالة |
| `لايم_ليم_تابولار_ليم_تابولار_يكسبلينير_فاليدات_ترينينج_بيانات_إحصاءات` | `lime.lime_tabular.LimeTabularExplainer.validate_training_data_stats` | دالة |
| `لايم_ليم_تابولار_ليم_تابولار_يكسبلينير_كونفيرت_اند_راوند` | `lime.lime_tabular.LimeTabularExplainer.convert_and_round` | دالة |
| `لايم_ليم_تابولار_ليم_تابولار_يكسبلينير_يكسبلين_ينستانك` | `lime.lime_tabular.LimeTabularExplainer.explain_instance` | دالة |
| `لايم_ليم_نص_ليم_نص_يكسبلينير` | `lime.lime_text.LimeTextExplainer` | دالة |
| `لايم_ليم_نص_ليم_نص_يكسبلينير_يكسبلين_ينستانك` | `lime.lime_text.LimeTextExplainer.explain_instance` | دالة |
| `لايم_ليم_نص_نص_دومين_مابير` | `lime.lime_text.TextDomainMapper` | دالة |
| `لايم_ليم_نص_نص_دومين_مابير_طبّق_يكسب_يدس` | `lime.lime_text.TextDomainMapper.map_exp_ids` | دالة |
| `لايم_ليم_نص_نص_دومين_مابير_فيسواليز_ينستانك_هتمل` | `lime.lime_text.TextDomainMapper.visualize_instance_html` | دالة |
| `لايم_ليم_نص_ينديكسيد_تشاراكتيرس` | `lime.lime_text.IndexedCharacters` | دالة |
| `لايم_ليم_نص_ينديكسيد_تشاراكتيرس_راو_نص` | `lime.lime_text.IndexedCharacters.raw_string` | دالة |
| `لايم_ليم_نص_ينديكسيد_تشاراكتيرس_كلمة` | `lime.lime_text.IndexedCharacters.word` | دالة |
| `لايم_ليم_نص_ينديكسيد_تشاراكتيرس_نص_بوسيتيون` | `lime.lime_text.IndexedCharacters.string_position` | دالة |
| `لايم_ليم_نص_ينديكسيد_تشاراكتيرس_نوم_كلمات` | `lime.lime_text.IndexedCharacters.num_words` | دالة |
| `لايم_ليم_نص_ينديكسيد_تشاراكتيرس_ينفيرس_ريموفينج` | `lime.lime_text.IndexedCharacters.inverse_removing` | دالة |
| `لايم_ليم_نص_ينديكسيد_نص` | `lime.lime_text.IndexedString` | دالة |
| `لايم_ليم_نص_ينديكسيد_نص_راو_نص` | `lime.lime_text.IndexedString.raw_string` | دالة |
| `لايم_ليم_نص_ينديكسيد_نص_كلمة` | `lime.lime_text.IndexedString.word` | دالة |
| `لايم_ليم_نص_ينديكسيد_نص_نص_بوسيتيون` | `lime.lime_text.IndexedString.string_position` | دالة |
| `لايم_ليم_نص_ينديكسيد_نص_نوم_كلمات` | `lime.lime_text.IndexedString.num_words` | دالة |
| `لايم_ليم_نص_ينديكسيد_نص_ينفيرس_ريموفينج` | `lime.lime_text.IndexedString.inverse_removing` | دالة |
| `لايم_ليم_يماج_ليم_يماج_يكسبلينير` | `lime.lime_image.LimeImageExplainer` | دالة |
| `لايم_ليم_يماج_ليم_يماج_يكسبلينير_بيانات_لابيلس` | `lime.lime_image.LimeImageExplainer.data_labels` | دالة |
| `لايم_ليم_يماج_ليم_يماج_يكسبلينير_يكسبلين_ينستانك` | `lime.lime_image.LimeImageExplainer.explain_instance` | دالة |
| `لايم_ليم_يماج_يماج_يكسبلاناتيون` | `lime.lime_image.ImageExplanation` | دالة |
| `لايم_ليم_يماج_يماج_يكسبلاناتيون_جلب_يماج_اند_ماسك` | `lime.lime_image.ImageExplanation.get_image_and_mask` | دالة |
| `لايم_وتيلس_جينيريك_وتيلس_يملك_ارج` | `lime.utils.generic_utils.has_arg` | دالة |
| `لايم_ورابيرس_سيكيت_يماج_أساس_غلاف` | `lime.wrappers.scikit_image.BaseWrapper` | دالة |
| `لايم_ورابيرس_سيكيت_يماج_أساس_غلاف_صفّي_بارامس` | `lime.wrappers.scikit_image.BaseWrapper.filter_params` | دالة |
| `لايم_ورابيرس_سيكيت_يماج_أساس_غلاف_ضبط_بارامس` | `lime.wrappers.scikit_image.BaseWrapper.set_params` | دالة |
| `لايم_ورابيرس_سيكيت_يماج_سيجمينتاتيون_الجوريثم` | `lime.wrappers.scikit_image.SegmentationAlgorithm` | دالة |
| `لايم_يكسبلاناتيون_دومين_مابير` | `lime.explanation.DomainMapper` | دالة |
| `لايم_يكسبلاناتيون_دومين_مابير_طبّق_يكسب_يدس` | `lime.explanation.DomainMapper.map_exp_ids` | دالة |
| `لايم_يكسبلاناتيون_دومين_مابير_فيسواليز_ينستانك_هتمل` | `lime.explanation.DomainMapper.visualize_instance_html` | دالة |
| `لايم_يكسبلاناتيون_يد_جينيراتور` | `lime.explanation.id_generator` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون` | `lime.explanation.Explanation` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون_اس_بيبلوت_فيجور` | `lime.explanation.Explanation.as_pyplot_figure` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون_اس_طبّق` | `lime.explanation.Explanation.as_map` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون_اس_قائمة` | `lime.explanation.Explanation.as_list` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون_اس_هتمل` | `lime.explanation.Explanation.as_html` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون_افيلابل_لابيلس` | `lime.explanation.Explanation.available_labels` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون_ساف_إلى_ملف` | `lime.explanation.Explanation.save_to_file` | دالة |
| `لايم_يكسبلاناتيون_يكسبلاناتيون_شو_ين_نوتيبوك` | `lime.explanation.Explanation.show_in_notebook` | دالة |
| `لايم_يكسيبتيونس_ليم_خطأ` | `lime.exceptions.LimeError` | دالة |
