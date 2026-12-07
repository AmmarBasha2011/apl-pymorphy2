"""مولّد تلقائياً — مكتبة pymorphy2 لـ APL.

مكتبة pymorphy2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymorphy2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMORPHY2_FUNCS = {
    "بيمورفي_2_اناليزير_بارس": "pymorphy2.analyzer.Parse",
    "بيمورفي_2_اناليزير_بارس_ماك_اجري_ويث_رقم": "pymorphy2.analyzer.Parse.make_agree_with_number",
    "بيمورفي_2_اناليزير_بارس_ينفليكت": "pymorphy2.analyzer.Parse.inflect",
    "بيمورفي_2_اناليزير_بروبابيليتي_يستيماتور": "pymorphy2.analyzer.ProbabilityEstimator",
    "بيمورفي_2_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_بارسيس": "pymorphy2.analyzer.ProbabilityEstimator.apply_to_parses",
    "بيمورفي_2_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_تاجس": "pymorphy2.analyzer.ProbabilityEstimator.apply_to_tags",
    "بيمورفي_2_اناليزير_لانج_قاموس_مسار": "pymorphy2.analyzer.lang_dict_path",
    "بيمورفي_2_اناليزير_مورف_اناليزير": "pymorphy2.analyzer.MorphAnalyzer",
    "بيمورفي_2_اناليزير_مورف_اناليزير_بارس": "pymorphy2.analyzer.MorphAnalyzer.parse",
    "بيمورفي_2_اناليزير_مورف_اناليزير_تاج": "pymorphy2.analyzer.MorphAnalyzer.tag",
    "بيمورفي_2_اناليزير_مورف_اناليزير_تشوس_ديكتيوناري_مسار": "pymorphy2.analyzer.MorphAnalyzer.choose_dictionary_path",
    "بيمورفي_2_اناليزير_مورف_اناليزير_تشوس_لانجواج": "pymorphy2.analyzer.MorphAnalyzer.choose_language",
    "بيمورفي_2_اناليزير_مورف_اناليزير_تكرار_كنون_كلمة_بارسيس": "pymorphy2.analyzer.MorphAnalyzer.iter_known_word_parses",
    "بيمورفي_2_اناليزير_مورف_اناليزير_جلب_ليكسيم": "pymorphy2.analyzer.MorphAnalyzer.get_lexeme",
    "بيمورفي_2_اناليزير_مورف_اناليزير_سير_2_لات": "pymorphy2.analyzer.MorphAnalyzer.cyr2lat",
    "بيمورفي_2_اناليزير_مورف_اناليزير_كلمة_هل_كنون": "pymorphy2.analyzer.MorphAnalyzer.word_is_known",
    "بيمورفي_2_اناليزير_مورف_اناليزير_لات_2_سير": "pymorphy2.analyzer.MorphAnalyzer.lat2cyr",
    "بيمورفي_2_اناليزير_مورف_اناليزير_نورمال_فورمس": "pymorphy2.analyzer.MorphAnalyzer.normal_forms",
    "بيمورفي_2_تاجسيت_سيريليك_وبينكوربورا_تاج": "pymorphy2.tagset.CyrillicOpencorporaTag",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج": "pymorphy2.tagset.OpencorporaTag",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_أضف_جراميميس_إلى_كنون": "pymorphy2.tagset.OpencorporaTag.add_grammemes_to_known",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_جراميم_هل_كنون": "pymorphy2.tagset.OpencorporaTag.grammeme_is_known",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_سير_2_لات": "pymorphy2.tagset.OpencorporaTag.cyr2lat",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_فيكس_رار_كاسيس": "pymorphy2.tagset.OpencorporaTag.fix_rare_cases",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_لات_2_سير": "pymorphy2.tagset.OpencorporaTag.lat2cyr",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_نوميرال_اجريمينت_جراميميس": "pymorphy2.tagset.OpencorporaTag.numeral_agreement_grammemes",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_هل_برودوكتيف": "pymorphy2.tagset.OpencorporaTag.is_productive",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_وبداتيد_جراميميس": "pymorphy2.tagset.OpencorporaTag.updated_grammemes",
    "بيمورفي_2_توكينيزيرس_سيمبل_كلمة_توكينيز": "pymorphy2.tokenizers.simple_word_tokenize",
    "بيمورفي_2_داوج_اسيرت_كان_إنشاء": "pymorphy2.dawg.assert_can_create",
    "بيمورفي_2_داوج_بريديكتيون_سوفيكسيس_DAWG": "pymorphy2.dawg.PredictionSuffixesDAWG",
    "بيمورفي_2_داوج_بيثون_بريفيكس_ماتشير": "pymorphy2.dawg.PythonPrefixMatcher",
    "بيمورفي_2_داوج_بيثون_بريفيكس_ماتشير_بريفيكسيس": "pymorphy2.dawg.PythonPrefixMatcher.prefixes",
    "بيمورفي_2_داوج_بيثون_بريفيكس_ماتشير_هل_بريفيكسيد": "pymorphy2.dawg.PythonPrefixMatcher.is_prefixed",
    "بيمورفي_2_داوج_داوج_بريفيكس_ماتشير": "pymorphy2.dawg.DawgPrefixMatcher",
    "بيمورفي_2_داوج_داوج_بريفيكس_ماتشير_هل_بريفيكسيد": "pymorphy2.dawg.DawgPrefixMatcher.is_prefixed",
    "بيمورفي_2_داوج_كلمات_داوج": "pymorphy2.dawg.WordsDawg",
    "بيمورفي_2_داوج_كونديتيونال_بروب_ديست_DAWG": "pymorphy2.dawg.ConditionalProbDistDAWG",
    "بيمورفي_2_داوج_كونديتيونال_بروب_ديست_DAWG_بروب": "pymorphy2.dawg.ConditionalProbDistDAWG.prob",
    "بيمورفي_2_ذاكرة_مؤقتة_ميمويزيد_ويث_سينجل_ارجومينت": "pymorphy2.cache.memoized_with_single_argument",
    "بيمورفي_2_شابيس_ريستور_كابيتاليزاتيون": "pymorphy2.shapes.restore_capitalization",
    "بيمورفي_2_شابيس_ريستور_كلمة_كاس": "pymorphy2.shapes.restore_word_case",
    "بيمورفي_2_شابيس_هل_بونكتواتيون": "pymorphy2.shapes.is_punctuation",
    "بيمورفي_2_شابيس_هل_رومان_رقم": "pymorphy2.shapes.is_roman_number",
    "بيمورفي_2_شابيس_هل_لاتين": "pymorphy2.shapes.is_latin",
    "بيمورفي_2_شابيس_هل_لاتين_حرف": "pymorphy2.shapes.is_latin_char",
    "بيمورفي_2_كلي_بارس": "pymorphy2.cli.parse",
    "بيمورفي_2_كلي_شو_قاموس_ميتا": "pymorphy2.cli.show_dict_meta",
    "بيمورفي_2_كلي_شو_قاموس_ميم_وساج": "pymorphy2.cli.show_dict_mem_usage",
    "بيمورفي_2_كلي_مين": "pymorphy2.cli.main",
    "بيمورفي_2_وبينكوربورا_قاموس_بارس_بارس_وبينكوربورا_كسمل": "pymorphy2.opencorpora_dict.parse.parse_opencorpora_xml",
    "بيمورفي_2_وبينكوربورا_قاموس_بارس_بارسيد_ديكتيوناري": "pymorphy2.opencorpora_dict.parse.ParsedDictionary",
    "بيمورفي_2_وبينكوربورا_قاموس_بارس_جلب_ديكتيوناري_معلومات": "pymorphy2.opencorpora_dict.parse.get_dictionary_info",
    "بيمورفي_2_وبينكوربورا_قاموس_بارس_كسمل_امسح_يليم": "pymorphy2.opencorpora_dict.parse.xml_clear_elem",
    "بيمورفي_2_وبينكوربورا_قاموس_بروبابيليتي_أضف_كونديتيونال_تاج_بروبابيليتي": "pymorphy2.opencorpora_dict.probability.add_conditional_tag_probability",
    "بيمورفي_2_وبينكوربورا_قاموس_بروبابيليتي_بويلد_كبد_داوج": "pymorphy2.opencorpora_dict.probability.build_cpd_dawg",
    "بيمورفي_2_وبينكوربورا_قاموس_بروبابيليتي_يستيمات_كونديتيونال_تاج_بروبابيليتي": "pymorphy2.opencorpora_dict.probability.estimate_conditional_tag_probability",
    "بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_أسقط_ونسوبورتيد_بارسيس": "pymorphy2.opencorpora_dict.preprocess.drop_unsupported_parses",
    "بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_تاج_2_جراميميس": "pymorphy2.opencorpora_dict.preprocess.tag2grammemes",
    "بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_ريبلاك_ريدوندانت_جراميميس": "pymorphy2.opencorpora_dict.preprocess.replace_redundant_grammemes",
    "بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_سيمبليفي_تاجس": "pymorphy2.opencorpora_dict.preprocess.simplify_tags",
    "بيمورفي_2_وبينكوربورا_قاموس_ستوراج_اكتب_ميتا": "pymorphy2.opencorpora_dict.storage.write_meta",
    "بيمورفي_2_وبينكوربورا_قاموس_ستوراج_حدّث_ميتا": "pymorphy2.opencorpora_dict.storage.update_meta",
    "بيمورفي_2_وبينكوربورا_قاموس_ستوراج_حمّل_قاموس": "pymorphy2.opencorpora_dict.storage.load_dict",
    "بيمورفي_2_وبينكوربورا_قاموس_ستوراج_حمّل_ميتا": "pymorphy2.opencorpora_dict.storage.load_meta",
    "بيمورفي_2_وبينكوربورا_قاموس_ستوراج_ساف_كومبيليد_قاموس": "pymorphy2.opencorpora_dict.storage.save_compiled_dict",
    "بيمورفي_2_وبينكوربورا_قاموس_ستوراج_لوديد_ديكتيوناري": "pymorphy2.opencorpora_dict.storage.LoadedDictionary",
    "بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري": "pymorphy2.opencorpora_dict.wrapper.Dictionary",
    "بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_باراديجم_معلومات": "pymorphy2.opencorpora_dict.wrapper.Dictionary.build_paradigm_info",
    "بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_تاج_معلومات": "pymorphy2.opencorpora_dict.wrapper.Dictionary.build_tag_info",
    "بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_ستيم": "pymorphy2.opencorpora_dict.wrapper.Dictionary.build_stem",
    "بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_نورمال_فورم": "pymorphy2.opencorpora_dict.wrapper.Dictionary.build_normal_form",
    "بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_تكرار_كنون_كلمات": "pymorphy2.opencorpora_dict.wrapper.Dictionary.iter_known_words",
    "بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_كلمة_هل_كنون": "pymorphy2.opencorpora_dict.wrapper.Dictionary.word_is_known",
    "بيمورفي_2_وبينكوربورا_قاموس_كومبيل_كومبيل_بارسيد_قاموس": "pymorphy2.opencorpora_dict.compile.compile_parsed_dict",
    "بيمورفي_2_وبينكوربورا_قاموس_كومبيل_كومبيليد_ديكتيوناري": "pymorphy2.opencorpora_dict.compile.CompiledDictionary",
    "بيمورفي_2_وبينكوربورا_قاموس_كومبيل_كونفيرت_إلى_بيمورفي_2": "pymorphy2.opencorpora_dict.compile.convert_to_pymorphy2",
    "بيمورفي_2_وتيلس_الأطول_كومون_سوبسترينج": "pymorphy2.utils.longest_common_substring",
    "بيمورفي_2_وتيلس_توافيق_من_كل_لينجثس": "pymorphy2.utils.combinations_of_all_lengths",
    "بيمورفي_2_وتيلس_جسون_اقرأ": "pymorphy2.utils.json_read",
    "بيمورفي_2_وتيلس_جسون_اكتب": "pymorphy2.utils.json_write",
    "بيمورفي_2_وتيلس_جلب_ميم_وساج": "pymorphy2.utils.get_mem_usage",
    "بيمورفي_2_وتيلس_كلمة_سبليتس": "pymorphy2.utils.word_splits",
    "بيمورفي_2_وتيلس_كوارجس_ريبر": "pymorphy2.utils.kwargs_repr",
    "بيمورفي_2_وتيلس_لارجيست_يليمينتس": "pymorphy2.utils.largest_elements",
    "بيمورفي_2_وتيلس_ويث_بروجريس": "pymorphy2.utils.with_progress",
    "بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت": "pymorphy2.units.base.BaseAnalyzerUnit",
    "بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_بارس": "pymorphy2.units.base.BaseAnalyzerUnit.parse",
    "بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_تاج": "pymorphy2.units.base.BaseAnalyzerUnit.tag",
    "بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_جلب_ليكسيم": "pymorphy2.units.base.BaseAnalyzerUnit.get_lexeme",
    "بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_كلون": "pymorphy2.units.base.BaseAnalyzerUnit.clone",
    "بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_نورماليزيد": "pymorphy2.units.base.BaseAnalyzerUnit.normalized",
    "بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_ينيت": "pymorphy2.units.base.BaseAnalyzerUnit.init",
    "بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت": "pymorphy2.units.base.AnalogyAnalizerUnit",
    "بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_جلب_ليكسيم": "pymorphy2.units.base.AnalogyAnalizerUnit.get_lexeme",
    "بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_ليكسيميزير": "pymorphy2.units.base.AnalogyAnalizerUnit.lexemizer",
    "بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزيد": "pymorphy2.units.base.AnalogyAnalizerUnit.normalized",
    "بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزير": "pymorphy2.units.base.AnalogyAnalizerUnit.normalizer",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير": "pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_جلب_ليكسيم": "pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.get_lexeme",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_نورماليزيد": "pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.normalized",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_ينيت": "pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.init",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير": "pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_جلب_ليكسيم": "pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer.get_lexeme",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_نورماليزيد": "pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer.normalized",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير": "pymorphy2.units.by_analogy.KnownPrefixAnalyzer",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بارس": "pymorphy2.units.by_analogy.KnownPrefixAnalyzer.parse",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بوسيبل_سبليتس": "pymorphy2.units.by_analogy.KnownPrefixAnalyzer.possible_splits",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_تاج": "pymorphy2.units.by_analogy.KnownPrefixAnalyzer.tag",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_ينيت": "pymorphy2.units.by_analogy.KnownPrefixAnalyzer.init",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير": "pymorphy2.units.by_analogy.KnownSuffixAnalyzer",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_بارس": "pymorphy2.units.by_analogy.KnownSuffixAnalyzer.parse",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_تاج": "pymorphy2.units.by_analogy.KnownSuffixAnalyzer.tag",
    "بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_ينيت": "pymorphy2.units.by_analogy.KnownSuffixAnalyzer.init",
    "بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير": "pymorphy2.units.by_analogy.UnknownPrefixAnalyzer",
    "بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_بارس": "pymorphy2.units.by_analogy.UnknownPrefixAnalyzer.parse",
    "بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_تاج": "pymorphy2.units.by_analogy.UnknownPrefixAnalyzer.tag",
    "بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_ينيت": "pymorphy2.units.by_analogy.UnknownPrefixAnalyzer.init",
    "بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير": "pymorphy2.units.by_shape.PunctuationAnalyzer",
    "بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_تشيك_شاب": "pymorphy2.units.by_shape.PunctuationAnalyzer.check_shape",
    "بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير": "pymorphy2.units.by_shape.NumberAnalyzer",
    "بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير_تشيك_شاب": "pymorphy2.units.by_shape.NumberAnalyzer.check_shape",
    "بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير_جلب_تاج": "pymorphy2.units.by_shape.NumberAnalyzer.get_tag",
    "بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير_ينيت": "pymorphy2.units.by_shape.NumberAnalyzer.init",
    "بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير": "pymorphy2.units.by_shape.RomanNumberAnalyzer",
    "بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير_تشيك_شاب": "pymorphy2.units.by_shape.RomanNumberAnalyzer.check_shape",
    "بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير": "pymorphy2.units.by_shape.LatinAnalyzer",
    "بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير_تشيك_شاب": "pymorphy2.units.by_shape.LatinAnalyzer.check_shape",
    "بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير": "pymorphy2.units.by_lookup.DictionaryAnalyzer",
    "بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_بارس": "pymorphy2.units.by_lookup.DictionaryAnalyzer.parse",
    "بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_تاج": "pymorphy2.units.by_lookup.DictionaryAnalyzer.tag",
    "بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_جلب_ليكسيم": "pymorphy2.units.by_lookup.DictionaryAnalyzer.get_lexeme",
    "بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_نورماليزيد": "pymorphy2.units.by_lookup.DictionaryAnalyzer.normalized",
    "بيمورفي_2_ونيتس_حسب_هيفين_ريبلاك_جراميميس": "pymorphy2.units.by_hyphen.replace_grammemes",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير": "pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_بارس": "pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.parse",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_تاج": "pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.tag",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_جلب_ليكسيم": "pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.get_lexeme",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_شاولد_بارس": "pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.should_parse",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_نورماليزيد": "pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.normalized",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_ينيت": "pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.init",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير": "pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بارس": "pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.parse",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بوسيبل_سبليتس": "pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.possible_splits",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_تاج": "pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.tag",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_ليكسيميزير": "pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.lexemizer",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_نورماليزير": "pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.normalizer",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير": "pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_بارس": "pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.parse",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_جلب_ليكسيم": "pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.get_lexeme",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_نورماليزيد": "pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.normalized",
    "بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_ينيت": "pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.init",
    "بيمورفي_2_ونيتس_وتيلس_أضف_بارس_يف_نوت_سين": "pymorphy2.units.utils.add_parse_if_not_seen",
    "بيمورفي_2_ونيتس_وتيلس_أضف_تاج_يف_نوت_سين": "pymorphy2.units.utils.add_tag_if_not_seen",
    "بيمورفي_2_ونيتس_وتيلس_ألحق_ميثود": "pymorphy2.units.utils.append_method",
    "بيمورفي_2_ونيتس_وتيلس_ريبلاك_ميثودس_ستاك": "pymorphy2.units.utils.replace_methods_stack",
    "بيمورفي_2_ونيتس_وتيلس_ويث_بريفيكس": "pymorphy2.units.utils.with_prefix",
    "بيمورفي_2_ونيتس_وتيلس_ويث_سوفيكس": "pymorphy2.units.utils.with_suffix",
    "بيمورفي_2_ونيتس_وتيلس_ويثاوت_آخر_ميثود": "pymorphy2.units.utils.without_last_method",
    "بيمورفي_2_ونيتس_وتيلس_ويثاوت_ثابت_بريفيكس": "pymorphy2.units.utils.without_fixed_prefix",
    "بيمورفي_2_ونيتس_وتيلس_ويثاوت_ثابت_سوفيكس": "pymorphy2.units.utils.without_fixed_suffix",
    "بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير": "pymorphy2.units.unkn.UnknAnalyzer",
    "بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_بارس": "pymorphy2.units.unkn.UnknAnalyzer.parse",
    "بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_تاج": "pymorphy2.units.unkn.UnknAnalyzer.tag",
    "بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_جلب_ليكسيم": "pymorphy2.units.unkn.UnknAnalyzer.get_lexeme",
    "بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_نورماليزيد": "pymorphy2.units.unkn.UnknAnalyzer.normalized",
    "بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_ينيت": "pymorphy2.units.unkn.UnknAnalyzer.init",
}

PYMORPHY2_CONSTS = {
    "بيمورفي_2_اناليزير_مورف_اناليزير_DICT_PATH_ENV_فاريابل": "pymorphy2.analyzer.MorphAnalyzer.DICT_PATH_ENV_VARIABLE",
    "بيمورفي_2_تاجسيت_سيريليك_وبينكوربورا_تاج_فورمات": "pymorphy2.tagset.CyrillicOpencorporaTag.FORMAT",
    "بيمورفي_2_تاجسيت_وبينكوربورا_تاج_فورمات": "pymorphy2.tagset.OpencorporaTag.FORMAT",
    "بيمورفي_2_داوج_بريديكتيون_سوفيكسيس_DAWG_DATA_فورمات": "pymorphy2.dawg.PredictionSuffixesDAWG.DATA_FORMAT",
    "بيمورفي_2_داوج_كلمات_داوج_DATA_فورمات": "pymorphy2.dawg.WordsDawg.DATA_FORMAT",
    "بيمورفي_2_داوج_كونديتيونال_بروب_ديست_DAWG_مولتيبلير": "pymorphy2.dawg.ConditionalProbDistDAWG.MULTIPLIER",
    "بيمورفي_2_داوج_يكستينسيون_افيلابل": "pymorphy2.dawg.EXTENSION_AVAILABLE",
    "بيمورفي_2_كلي_DOC": "pymorphy2.cli.DOC",
    "بيمورفي_2_كلي_PY2": "pymorphy2.cli.PY2",
    "بيمورفي_2_لانج_رو_إعداد_ينيتيال_ليتيرس": "pymorphy2.lang.ru.config.INITIAL_LETTERS",
    "بيمورفي_2_لانج_رو_ينيتيال_ليتيرس": "pymorphy2.lang.ru.INITIAL_LETTERS",
    "بيمورفي_2_لانج_وك_إعداد_ينيتيال_ليتيرس": "pymorphy2.lang.uk.config.INITIAL_LETTERS",
    "بيمورفي_2_لانج_وك_ينيتيال_ليتيرس": "pymorphy2.lang.uk.INITIAL_LETTERS",
    "بيمورفي_2_وبينكوربورا_قاموس_ستوراج_كورينت_فورمات_فيرسيون": "pymorphy2.opencorpora_dict.storage.CURRENT_FORMAT_VERSION",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_TAG_باتيرن": "pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.TAG_PATTERN",
    "بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_TAG_باتيرن": "pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer.TAG_PATTERN",
    "بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR": "pymorphy2.units.by_shape.PunctuationAnalyzer.TAG_STR",
    "بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR_CYR": "pymorphy2.units.by_shape.PunctuationAnalyzer.TAG_STR_CYR",
    "بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR": "pymorphy2.units.by_shape.RomanNumberAnalyzer.TAG_STR",
    "بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR_CYR": "pymorphy2.units.by_shape.RomanNumberAnalyzer.TAG_STR_CYR",
    "بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR": "pymorphy2.units.by_shape.LatinAnalyzer.TAG_STR",
    "بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR_CYR": "pymorphy2.units.by_shape.LatinAnalyzer.TAG_STR_CYR",
}

IMPORT_MODULES = ['pymorphy2', 'pymorphy2.analyzer', 'pymorphy2.cache', 'pymorphy2.cli', 'pymorphy2.dawg', 'pymorphy2.lang.ru', 'pymorphy2.lang.ru.config', 'pymorphy2.lang.uk', 'pymorphy2.lang.uk.config', 'pymorphy2.opencorpora_dict.compile', 'pymorphy2.opencorpora_dict.parse', 'pymorphy2.opencorpora_dict.preprocess', 'pymorphy2.opencorpora_dict.probability', 'pymorphy2.opencorpora_dict.storage', 'pymorphy2.opencorpora_dict.wrapper', 'pymorphy2.shapes', 'pymorphy2.tagset', 'pymorphy2.tokenizers', 'pymorphy2.units.abbreviations', 'pymorphy2.units.base', 'pymorphy2.units.by_analogy', 'pymorphy2.units.by_hyphen', 'pymorphy2.units.by_lookup', 'pymorphy2.units.by_shape', 'pymorphy2.units.unkn', 'pymorphy2.units.utils', 'pymorphy2.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pymorphy2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMORPHY2_HELP = [
    "# pymorphy2 - مكتبة pymorphy2 للغة APL",
]

_PYMORPHY2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymorphy2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMORPHY2_CONSTS:
        return PYMORPHY2_CONSTS[word]
    if word in PYMORPHY2_FUNCS:
        return PYMORPHY2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMORPHY2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMORPHY2_TOKEN.sub(_pymorphy2_replace, text)
