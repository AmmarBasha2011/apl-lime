"""مولّد تلقائياً — مكتبة lime لـ APL.

تفسير تنبؤات النماذج محليا.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIME_FUNCS = {
    "لايم_ديسكريتيز_أساس_ديسكريتيزير": "lime.discretize.BaseDiscretizer",
    "لايم_ديسكريتيز_أساس_ديسكريتيزير_بينس": "lime.discretize.BaseDiscretizer.bins",
    "لايم_ديسكريتيز_أساس_ديسكريتيزير_جلب_ونديسكريتيز_قيم": "lime.discretize.BaseDiscretizer.get_undiscretize_values",
    "لايم_ديسكريتيز_أساس_ديسكريتيزير_ديسكريتيز": "lime.discretize.BaseDiscretizer.discretize",
    "لايم_ديسكريتيز_أساس_ديسكريتيزير_ونديسكريتيز": "lime.discretize.BaseDiscretizer.undiscretize",
    "لايم_ديسكريتيز_إحصاءات_ديسكريتيزير": "lime.discretize.StatsDiscretizer",
    "لايم_ديسكريتيز_إحصاءات_ديسكريتيزير_بينس": "lime.discretize.StatsDiscretizer.bins",
    "لايم_ديسكريتيز_ديسيل_ديسكريتيزير": "lime.discretize.DecileDiscretizer",
    "لايم_ديسكريتيز_ديسيل_ديسكريتيزير_بينس": "lime.discretize.DecileDiscretizer.bins",
    "لايم_ديسكريتيز_كوارتيل_ديسكريتيزير": "lime.discretize.QuartileDiscretizer",
    "لايم_ديسكريتيز_كوارتيل_ديسكريتيزير_بينس": "lime.discretize.QuartileDiscretizer.bins",
    "لايم_ديسكريتيز_ينتروبي_ديسكريتيزير": "lime.discretize.EntropyDiscretizer",
    "لايم_ديسكريتيز_ينتروبي_ديسكريتيزير_بينس": "lime.discretize.EntropyDiscretizer.bins",
    "لايم_سوبمودولار_بيك_سوبمودولار_بيك": "lime.submodular_pick.SubmodularPick",
    "لايم_ليم_أساس_ليم_أساس": "lime.lime_base.LimeBase",
    "لايم_ليم_أساس_ليم_أساس_جينيرات_لارس_مسار": "lime.lime_base.LimeBase.generate_lars_path",
    "لايم_ليم_أساس_ليم_أساس_فوروارد_سيليكتيون": "lime.lime_base.LimeBase.forward_selection",
    "لايم_ليم_أساس_ليم_أساس_فيتور_سيليكتيون": "lime.lime_base.LimeBase.feature_selection",
    "لايم_ليم_أساس_ليم_أساس_يكسبلين_ينستانك_ويث_بيانات": "lime.lime_base.LimeBase.explain_instance_with_data",
    "لايم_ليم_تابولار_تابل_دومين_مابير": "lime.lime_tabular.TableDomainMapper",
    "لايم_ليم_تابولار_تابل_دومين_مابير_طبّق_يكسب_يدس": "lime.lime_tabular.TableDomainMapper.map_exp_ids",
    "لايم_ليم_تابولار_تابل_دومين_مابير_فيسواليز_ينستانك_هتمل": "lime.lime_tabular.TableDomainMapper.visualize_instance_html",
    "لايم_ليم_تابولار_ريكورينت_تابولار_يكسبلينير": "lime.lime_tabular.RecurrentTabularExplainer",
    "لايم_ليم_تابولار_ريكورينت_تابولار_يكسبلينير_يكسبلين_ينستانك": "lime.lime_tabular.RecurrentTabularExplainer.explain_instance",
    "لايم_ليم_تابولار_ليم_تابولار_يكسبلينير": "lime.lime_tabular.LimeTabularExplainer",
    "لايم_ليم_تابولار_ليم_تابولار_يكسبلينير_فاليدات_ترينينج_بيانات_إحصاءات": "lime.lime_tabular.LimeTabularExplainer.validate_training_data_stats",
    "لايم_ليم_تابولار_ليم_تابولار_يكسبلينير_كونفيرت_اند_راوند": "lime.lime_tabular.LimeTabularExplainer.convert_and_round",
    "لايم_ليم_تابولار_ليم_تابولار_يكسبلينير_يكسبلين_ينستانك": "lime.lime_tabular.LimeTabularExplainer.explain_instance",
    "لايم_ليم_نص_ليم_نص_يكسبلينير": "lime.lime_text.LimeTextExplainer",
    "لايم_ليم_نص_ليم_نص_يكسبلينير_يكسبلين_ينستانك": "lime.lime_text.LimeTextExplainer.explain_instance",
    "لايم_ليم_نص_نص_دومين_مابير": "lime.lime_text.TextDomainMapper",
    "لايم_ليم_نص_نص_دومين_مابير_طبّق_يكسب_يدس": "lime.lime_text.TextDomainMapper.map_exp_ids",
    "لايم_ليم_نص_نص_دومين_مابير_فيسواليز_ينستانك_هتمل": "lime.lime_text.TextDomainMapper.visualize_instance_html",
    "لايم_ليم_نص_ينديكسيد_تشاراكتيرس": "lime.lime_text.IndexedCharacters",
    "لايم_ليم_نص_ينديكسيد_تشاراكتيرس_راو_نص": "lime.lime_text.IndexedCharacters.raw_string",
    "لايم_ليم_نص_ينديكسيد_تشاراكتيرس_كلمة": "lime.lime_text.IndexedCharacters.word",
    "لايم_ليم_نص_ينديكسيد_تشاراكتيرس_نص_بوسيتيون": "lime.lime_text.IndexedCharacters.string_position",
    "لايم_ليم_نص_ينديكسيد_تشاراكتيرس_نوم_كلمات": "lime.lime_text.IndexedCharacters.num_words",
    "لايم_ليم_نص_ينديكسيد_تشاراكتيرس_ينفيرس_ريموفينج": "lime.lime_text.IndexedCharacters.inverse_removing",
    "لايم_ليم_نص_ينديكسيد_نص": "lime.lime_text.IndexedString",
    "لايم_ليم_نص_ينديكسيد_نص_راو_نص": "lime.lime_text.IndexedString.raw_string",
    "لايم_ليم_نص_ينديكسيد_نص_كلمة": "lime.lime_text.IndexedString.word",
    "لايم_ليم_نص_ينديكسيد_نص_نص_بوسيتيون": "lime.lime_text.IndexedString.string_position",
    "لايم_ليم_نص_ينديكسيد_نص_نوم_كلمات": "lime.lime_text.IndexedString.num_words",
    "لايم_ليم_نص_ينديكسيد_نص_ينفيرس_ريموفينج": "lime.lime_text.IndexedString.inverse_removing",
    "لايم_ليم_يماج_ليم_يماج_يكسبلينير": "lime.lime_image.LimeImageExplainer",
    "لايم_ليم_يماج_ليم_يماج_يكسبلينير_بيانات_لابيلس": "lime.lime_image.LimeImageExplainer.data_labels",
    "لايم_ليم_يماج_ليم_يماج_يكسبلينير_يكسبلين_ينستانك": "lime.lime_image.LimeImageExplainer.explain_instance",
    "لايم_ليم_يماج_يماج_يكسبلاناتيون": "lime.lime_image.ImageExplanation",
    "لايم_ليم_يماج_يماج_يكسبلاناتيون_جلب_يماج_اند_ماسك": "lime.lime_image.ImageExplanation.get_image_and_mask",
    "لايم_وتيلس_جينيريك_وتيلس_يملك_ارج": "lime.utils.generic_utils.has_arg",
    "لايم_ورابيرس_سيكيت_يماج_أساس_غلاف": "lime.wrappers.scikit_image.BaseWrapper",
    "لايم_ورابيرس_سيكيت_يماج_أساس_غلاف_صفّي_بارامس": "lime.wrappers.scikit_image.BaseWrapper.filter_params",
    "لايم_ورابيرس_سيكيت_يماج_أساس_غلاف_ضبط_بارامس": "lime.wrappers.scikit_image.BaseWrapper.set_params",
    "لايم_ورابيرس_سيكيت_يماج_سيجمينتاتيون_الجوريثم": "lime.wrappers.scikit_image.SegmentationAlgorithm",
    "لايم_يكسبلاناتيون_دومين_مابير": "lime.explanation.DomainMapper",
    "لايم_يكسبلاناتيون_دومين_مابير_طبّق_يكسب_يدس": "lime.explanation.DomainMapper.map_exp_ids",
    "لايم_يكسبلاناتيون_دومين_مابير_فيسواليز_ينستانك_هتمل": "lime.explanation.DomainMapper.visualize_instance_html",
    "لايم_يكسبلاناتيون_يد_جينيراتور": "lime.explanation.id_generator",
    "لايم_يكسبلاناتيون_يكسبلاناتيون": "lime.explanation.Explanation",
    "لايم_يكسبلاناتيون_يكسبلاناتيون_اس_بيبلوت_فيجور": "lime.explanation.Explanation.as_pyplot_figure",
    "لايم_يكسبلاناتيون_يكسبلاناتيون_اس_طبّق": "lime.explanation.Explanation.as_map",
    "لايم_يكسبلاناتيون_يكسبلاناتيون_اس_قائمة": "lime.explanation.Explanation.as_list",
    "لايم_يكسبلاناتيون_يكسبلاناتيون_اس_هتمل": "lime.explanation.Explanation.as_html",
    "لايم_يكسبلاناتيون_يكسبلاناتيون_افيلابل_لابيلس": "lime.explanation.Explanation.available_labels",
    "لايم_يكسبلاناتيون_يكسبلاناتيون_ساف_إلى_ملف": "lime.explanation.Explanation.save_to_file",
    "لايم_يكسبلاناتيون_يكسبلاناتيون_شو_ين_نوتيبوك": "lime.explanation.Explanation.show_in_notebook",
    "لايم_يكسيبتيونس_ليم_خطأ": "lime.exceptions.LimeError",
}

LIME_CONSTS = {
}

IMPORT_MODULES = ['lime', 'lime.discretize', 'lime.exceptions', 'lime.explanation', 'lime.lime_base', 'lime.lime_image', 'lime.lime_tabular', 'lime.lime_text', 'lime.submodular_pick', 'lime.utils.generic_utils', 'lime.wrappers.scikit_image']
IMPORT_CHECK = r"(?<![\w.])(?:lime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIME_HELP = [
    "# lime - تفسير تنبؤات النماذج محليا",
]

_LIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lime_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIME_CONSTS:
        return LIME_CONSTS[word]
    if word in LIME_FUNCS:
        return LIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIME_TOKEN.sub(_lime_replace, text)
