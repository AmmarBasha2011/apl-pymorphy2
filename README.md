Last updated: 2026-12-07

# مكتبة pymorphy2 للغة APL

مكتبة pymorphy2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymorphy2`.

## التثبيت

```
عمار مكتبة تحميل pymorphy2
```

أو من داخل مشروعك:

```apl
استورد pymorphy2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymorphy2`، فلازم تكون متسطبة:

```
pip install pymorphy2
```

## الكلمات اللي بتضيفها

**189 عنصراً عربياً** (الدوال: 167، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيمورفي_2_اناليزير_بارس` | `pymorphy2.analyzer.Parse` | دالة |
| `بيمورفي_2_اناليزير_بارس_ماك_اجري_ويث_رقم` | `pymorphy2.analyzer.Parse.make_agree_with_number` | دالة |
| `بيمورفي_2_اناليزير_بارس_ينفليكت` | `pymorphy2.analyzer.Parse.inflect` | دالة |
| `بيمورفي_2_اناليزير_بروبابيليتي_يستيماتور` | `pymorphy2.analyzer.ProbabilityEstimator` | دالة |
| `بيمورفي_2_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_بارسيس` | `pymorphy2.analyzer.ProbabilityEstimator.apply_to_parses` | دالة |
| `بيمورفي_2_اناليزير_بروبابيليتي_يستيماتور_ابلي_إلى_تاجس` | `pymorphy2.analyzer.ProbabilityEstimator.apply_to_tags` | دالة |
| `بيمورفي_2_اناليزير_لانج_قاموس_مسار` | `pymorphy2.analyzer.lang_dict_path` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير` | `pymorphy2.analyzer.MorphAnalyzer` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_بارس` | `pymorphy2.analyzer.MorphAnalyzer.parse` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_تاج` | `pymorphy2.analyzer.MorphAnalyzer.tag` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_تشوس_ديكتيوناري_مسار` | `pymorphy2.analyzer.MorphAnalyzer.choose_dictionary_path` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_تشوس_لانجواج` | `pymorphy2.analyzer.MorphAnalyzer.choose_language` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_تكرار_كنون_كلمة_بارسيس` | `pymorphy2.analyzer.MorphAnalyzer.iter_known_word_parses` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_جلب_ليكسيم` | `pymorphy2.analyzer.MorphAnalyzer.get_lexeme` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_سير_2_لات` | `pymorphy2.analyzer.MorphAnalyzer.cyr2lat` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_كلمة_هل_كنون` | `pymorphy2.analyzer.MorphAnalyzer.word_is_known` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_لات_2_سير` | `pymorphy2.analyzer.MorphAnalyzer.lat2cyr` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_نورمال_فورمس` | `pymorphy2.analyzer.MorphAnalyzer.normal_forms` | دالة |
| `بيمورفي_2_تاجسيت_سيريليك_وبينكوربورا_تاج` | `pymorphy2.tagset.CyrillicOpencorporaTag` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج` | `pymorphy2.tagset.OpencorporaTag` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_أضف_جراميميس_إلى_كنون` | `pymorphy2.tagset.OpencorporaTag.add_grammemes_to_known` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_جراميم_هل_كنون` | `pymorphy2.tagset.OpencorporaTag.grammeme_is_known` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_سير_2_لات` | `pymorphy2.tagset.OpencorporaTag.cyr2lat` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_فيكس_رار_كاسيس` | `pymorphy2.tagset.OpencorporaTag.fix_rare_cases` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_لات_2_سير` | `pymorphy2.tagset.OpencorporaTag.lat2cyr` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_نوميرال_اجريمينت_جراميميس` | `pymorphy2.tagset.OpencorporaTag.numeral_agreement_grammemes` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_هل_برودوكتيف` | `pymorphy2.tagset.OpencorporaTag.is_productive` | دالة |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_وبداتيد_جراميميس` | `pymorphy2.tagset.OpencorporaTag.updated_grammemes` | دالة |
| `بيمورفي_2_توكينيزيرس_سيمبل_كلمة_توكينيز` | `pymorphy2.tokenizers.simple_word_tokenize` | دالة |
| `بيمورفي_2_داوج_اسيرت_كان_إنشاء` | `pymorphy2.dawg.assert_can_create` | دالة |
| `بيمورفي_2_داوج_بريديكتيون_سوفيكسيس_DAWG` | `pymorphy2.dawg.PredictionSuffixesDAWG` | دالة |
| `بيمورفي_2_داوج_بيثون_بريفيكس_ماتشير` | `pymorphy2.dawg.PythonPrefixMatcher` | دالة |
| `بيمورفي_2_داوج_بيثون_بريفيكس_ماتشير_بريفيكسيس` | `pymorphy2.dawg.PythonPrefixMatcher.prefixes` | دالة |
| `بيمورفي_2_داوج_بيثون_بريفيكس_ماتشير_هل_بريفيكسيد` | `pymorphy2.dawg.PythonPrefixMatcher.is_prefixed` | دالة |
| `بيمورفي_2_داوج_داوج_بريفيكس_ماتشير` | `pymorphy2.dawg.DawgPrefixMatcher` | دالة |
| `بيمورفي_2_داوج_داوج_بريفيكس_ماتشير_هل_بريفيكسيد` | `pymorphy2.dawg.DawgPrefixMatcher.is_prefixed` | دالة |
| `بيمورفي_2_داوج_كلمات_داوج` | `pymorphy2.dawg.WordsDawg` | دالة |
| `بيمورفي_2_داوج_كونديتيونال_بروب_ديست_DAWG` | `pymorphy2.dawg.ConditionalProbDistDAWG` | دالة |
| `بيمورفي_2_داوج_كونديتيونال_بروب_ديست_DAWG_بروب` | `pymorphy2.dawg.ConditionalProbDistDAWG.prob` | دالة |
| `بيمورفي_2_ذاكرة_مؤقتة_ميمويزيد_ويث_سينجل_ارجومينت` | `pymorphy2.cache.memoized_with_single_argument` | دالة |
| `بيمورفي_2_شابيس_ريستور_كابيتاليزاتيون` | `pymorphy2.shapes.restore_capitalization` | دالة |
| `بيمورفي_2_شابيس_ريستور_كلمة_كاس` | `pymorphy2.shapes.restore_word_case` | دالة |
| `بيمورفي_2_شابيس_هل_بونكتواتيون` | `pymorphy2.shapes.is_punctuation` | دالة |
| `بيمورفي_2_شابيس_هل_رومان_رقم` | `pymorphy2.shapes.is_roman_number` | دالة |
| `بيمورفي_2_شابيس_هل_لاتين` | `pymorphy2.shapes.is_latin` | دالة |
| `بيمورفي_2_شابيس_هل_لاتين_حرف` | `pymorphy2.shapes.is_latin_char` | دالة |
| `بيمورفي_2_كلي_بارس` | `pymorphy2.cli.parse` | دالة |
| `بيمورفي_2_كلي_شو_قاموس_ميتا` | `pymorphy2.cli.show_dict_meta` | دالة |
| `بيمورفي_2_كلي_شو_قاموس_ميم_وساج` | `pymorphy2.cli.show_dict_mem_usage` | دالة |
| `بيمورفي_2_كلي_مين` | `pymorphy2.cli.main` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بارس_بارس_وبينكوربورا_كسمل` | `pymorphy2.opencorpora_dict.parse.parse_opencorpora_xml` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بارس_بارسيد_ديكتيوناري` | `pymorphy2.opencorpora_dict.parse.ParsedDictionary` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بارس_جلب_ديكتيوناري_معلومات` | `pymorphy2.opencorpora_dict.parse.get_dictionary_info` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بارس_كسمل_امسح_يليم` | `pymorphy2.opencorpora_dict.parse.xml_clear_elem` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بروبابيليتي_أضف_كونديتيونال_تاج_بروبابيليتي` | `pymorphy2.opencorpora_dict.probability.add_conditional_tag_probability` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بروبابيليتي_بويلد_كبد_داوج` | `pymorphy2.opencorpora_dict.probability.build_cpd_dawg` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بروبابيليتي_يستيمات_كونديتيونال_تاج_بروبابيليتي` | `pymorphy2.opencorpora_dict.probability.estimate_conditional_tag_probability` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_أسقط_ونسوبورتيد_بارسيس` | `pymorphy2.opencorpora_dict.preprocess.drop_unsupported_parses` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_تاج_2_جراميميس` | `pymorphy2.opencorpora_dict.preprocess.tag2grammemes` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_ريبلاك_ريدوندانت_جراميميس` | `pymorphy2.opencorpora_dict.preprocess.replace_redundant_grammemes` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_بريبروسيس_سيمبليفي_تاجس` | `pymorphy2.opencorpora_dict.preprocess.simplify_tags` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_ستوراج_اكتب_ميتا` | `pymorphy2.opencorpora_dict.storage.write_meta` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_ستوراج_حدّث_ميتا` | `pymorphy2.opencorpora_dict.storage.update_meta` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_ستوراج_حمّل_قاموس` | `pymorphy2.opencorpora_dict.storage.load_dict` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_ستوراج_حمّل_ميتا` | `pymorphy2.opencorpora_dict.storage.load_meta` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_ستوراج_ساف_كومبيليد_قاموس` | `pymorphy2.opencorpora_dict.storage.save_compiled_dict` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_ستوراج_لوديد_ديكتيوناري` | `pymorphy2.opencorpora_dict.storage.LoadedDictionary` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري` | `pymorphy2.opencorpora_dict.wrapper.Dictionary` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_باراديجم_معلومات` | `pymorphy2.opencorpora_dict.wrapper.Dictionary.build_paradigm_info` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_تاج_معلومات` | `pymorphy2.opencorpora_dict.wrapper.Dictionary.build_tag_info` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_ستيم` | `pymorphy2.opencorpora_dict.wrapper.Dictionary.build_stem` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_بويلد_نورمال_فورم` | `pymorphy2.opencorpora_dict.wrapper.Dictionary.build_normal_form` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_تكرار_كنون_كلمات` | `pymorphy2.opencorpora_dict.wrapper.Dictionary.iter_known_words` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_غلاف_ديكتيوناري_كلمة_هل_كنون` | `pymorphy2.opencorpora_dict.wrapper.Dictionary.word_is_known` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_كومبيل_كومبيل_بارسيد_قاموس` | `pymorphy2.opencorpora_dict.compile.compile_parsed_dict` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_كومبيل_كومبيليد_ديكتيوناري` | `pymorphy2.opencorpora_dict.compile.CompiledDictionary` | دالة |
| `بيمورفي_2_وبينكوربورا_قاموس_كومبيل_كونفيرت_إلى_بيمورفي_2` | `pymorphy2.opencorpora_dict.compile.convert_to_pymorphy2` | دالة |
| `بيمورفي_2_وتيلس_الأطول_كومون_سوبسترينج` | `pymorphy2.utils.longest_common_substring` | دالة |
| `بيمورفي_2_وتيلس_توافيق_من_كل_لينجثس` | `pymorphy2.utils.combinations_of_all_lengths` | دالة |
| `بيمورفي_2_وتيلس_جسون_اقرأ` | `pymorphy2.utils.json_read` | دالة |
| `بيمورفي_2_وتيلس_جسون_اكتب` | `pymorphy2.utils.json_write` | دالة |
| `بيمورفي_2_وتيلس_جلب_ميم_وساج` | `pymorphy2.utils.get_mem_usage` | دالة |
| `بيمورفي_2_وتيلس_كلمة_سبليتس` | `pymorphy2.utils.word_splits` | دالة |
| `بيمورفي_2_وتيلس_كوارجس_ريبر` | `pymorphy2.utils.kwargs_repr` | دالة |
| `بيمورفي_2_وتيلس_لارجيست_يليمينتس` | `pymorphy2.utils.largest_elements` | دالة |
| `بيمورفي_2_وتيلس_ويث_بروجريس` | `pymorphy2.utils.with_progress` | دالة |
| `بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت` | `pymorphy2.units.base.BaseAnalyzerUnit` | دالة |
| `بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_بارس` | `pymorphy2.units.base.BaseAnalyzerUnit.parse` | دالة |
| `بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_تاج` | `pymorphy2.units.base.BaseAnalyzerUnit.tag` | دالة |
| `بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_جلب_ليكسيم` | `pymorphy2.units.base.BaseAnalyzerUnit.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_كلون` | `pymorphy2.units.base.BaseAnalyzerUnit.clone` | دالة |
| `بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_نورماليزيد` | `pymorphy2.units.base.BaseAnalyzerUnit.normalized` | دالة |
| `بيمورفي_2_ونيتس_أساس_أساس_اناليزير_ونيت_ينيت` | `pymorphy2.units.base.BaseAnalyzerUnit.init` | دالة |
| `بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت` | `pymorphy2.units.base.AnalogyAnalizerUnit` | دالة |
| `بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_جلب_ليكسيم` | `pymorphy2.units.base.AnalogyAnalizerUnit.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_ليكسيميزير` | `pymorphy2.units.base.AnalogyAnalizerUnit.lexemizer` | دالة |
| `بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزيد` | `pymorphy2.units.base.AnalogyAnalizerUnit.normalized` | دالة |
| `بيمورفي_2_ونيتس_أساس_انالوجي_اناليزير_ونيت_نورماليزير` | `pymorphy2.units.base.AnalogyAnalizerUnit.normalizer` | دالة |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير` | `pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_جلب_ليكسيم` | `pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_نورماليزيد` | `pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.normalized` | دالة |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_ينيت` | `pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.init` | دالة |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير` | `pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_جلب_ليكسيم` | `pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_نورماليزيد` | `pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer.normalized` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير` | `pymorphy2.units.by_analogy.KnownPrefixAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بارس` | `pymorphy2.units.by_analogy.KnownPrefixAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_بوسيبل_سبليتس` | `pymorphy2.units.by_analogy.KnownPrefixAnalyzer.possible_splits` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_تاج` | `pymorphy2.units.by_analogy.KnownPrefixAnalyzer.tag` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_بريفيكس_اناليزير_ينيت` | `pymorphy2.units.by_analogy.KnownPrefixAnalyzer.init` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير` | `pymorphy2.units.by_analogy.KnownSuffixAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_بارس` | `pymorphy2.units.by_analogy.KnownSuffixAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_تاج` | `pymorphy2.units.by_analogy.KnownSuffixAnalyzer.tag` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_كنون_سوفيكس_اناليزير_ينيت` | `pymorphy2.units.by_analogy.KnownSuffixAnalyzer.init` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير` | `pymorphy2.units.by_analogy.UnknownPrefixAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_بارس` | `pymorphy2.units.by_analogy.UnknownPrefixAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_تاج` | `pymorphy2.units.by_analogy.UnknownPrefixAnalyzer.tag` | دالة |
| `بيمورفي_2_ونيتس_حسب_انالوجي_ونكنون_بريفيكس_اناليزير_ينيت` | `pymorphy2.units.by_analogy.UnknownPrefixAnalyzer.init` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير` | `pymorphy2.units.by_shape.PunctuationAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_تشيك_شاب` | `pymorphy2.units.by_shape.PunctuationAnalyzer.check_shape` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير` | `pymorphy2.units.by_shape.NumberAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير_تشيك_شاب` | `pymorphy2.units.by_shape.NumberAnalyzer.check_shape` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير_جلب_تاج` | `pymorphy2.units.by_shape.NumberAnalyzer.get_tag` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_رقم_اناليزير_ينيت` | `pymorphy2.units.by_shape.NumberAnalyzer.init` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير` | `pymorphy2.units.by_shape.RomanNumberAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير_تشيك_شاب` | `pymorphy2.units.by_shape.RomanNumberAnalyzer.check_shape` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير` | `pymorphy2.units.by_shape.LatinAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير_تشيك_شاب` | `pymorphy2.units.by_shape.LatinAnalyzer.check_shape` | دالة |
| `بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير` | `pymorphy2.units.by_lookup.DictionaryAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_بارس` | `pymorphy2.units.by_lookup.DictionaryAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_تاج` | `pymorphy2.units.by_lookup.DictionaryAnalyzer.tag` | دالة |
| `بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_جلب_ليكسيم` | `pymorphy2.units.by_lookup.DictionaryAnalyzer.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_حسب_لوكوب_ديكتيوناري_اناليزير_نورماليزيد` | `pymorphy2.units.by_lookup.DictionaryAnalyzer.normalized` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_ريبلاك_جراميميس` | `pymorphy2.units.by_hyphen.replace_grammemes` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير` | `pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_بارس` | `pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_تاج` | `pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.tag` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_جلب_ليكسيم` | `pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_شاولد_بارس` | `pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.should_parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_نورماليزيد` | `pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.normalized` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_ادفيرب_اناليزير_ينيت` | `pymorphy2.units.by_hyphen.HyphenAdverbAnalyzer.init` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير` | `pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بارس` | `pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_بوسيبل_سبليتس` | `pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.possible_splits` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_تاج` | `pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.tag` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_ليكسيميزير` | `pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.lexemizer` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفين_سيباراتيد_بارتيكل_اناليزير_نورماليزير` | `pymorphy2.units.by_hyphen.HyphenSeparatedParticleAnalyzer.normalizer` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير` | `pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_بارس` | `pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_جلب_ليكسيم` | `pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_نورماليزيد` | `pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.normalized` | دالة |
| `بيمورفي_2_ونيتس_حسب_هيفين_هيفيناتيد_كلمات_اناليزير_ينيت` | `pymorphy2.units.by_hyphen.HyphenatedWordsAnalyzer.init` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_أضف_بارس_يف_نوت_سين` | `pymorphy2.units.utils.add_parse_if_not_seen` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_أضف_تاج_يف_نوت_سين` | `pymorphy2.units.utils.add_tag_if_not_seen` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_ألحق_ميثود` | `pymorphy2.units.utils.append_method` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_ريبلاك_ميثودس_ستاك` | `pymorphy2.units.utils.replace_methods_stack` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_ويث_بريفيكس` | `pymorphy2.units.utils.with_prefix` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_ويث_سوفيكس` | `pymorphy2.units.utils.with_suffix` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_ويثاوت_آخر_ميثود` | `pymorphy2.units.utils.without_last_method` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_ويثاوت_ثابت_بريفيكس` | `pymorphy2.units.utils.without_fixed_prefix` | دالة |
| `بيمورفي_2_ونيتس_وتيلس_ويثاوت_ثابت_سوفيكس` | `pymorphy2.units.utils.without_fixed_suffix` | دالة |
| `بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير` | `pymorphy2.units.unkn.UnknAnalyzer` | دالة |
| `بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_بارس` | `pymorphy2.units.unkn.UnknAnalyzer.parse` | دالة |
| `بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_تاج` | `pymorphy2.units.unkn.UnknAnalyzer.tag` | دالة |
| `بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_جلب_ليكسيم` | `pymorphy2.units.unkn.UnknAnalyzer.get_lexeme` | دالة |
| `بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_نورماليزيد` | `pymorphy2.units.unkn.UnknAnalyzer.normalized` | دالة |
| `بيمورفي_2_ونيتس_ونكن_ونكن_اناليزير_ينيت` | `pymorphy2.units.unkn.UnknAnalyzer.init` | دالة |
| `بيمورفي_2_اناليزير_مورف_اناليزير_DICT_PATH_ENV_فاريابل` | `pymorphy2.analyzer.MorphAnalyzer.DICT_PATH_ENV_VARIABLE` | ثابت |
| `بيمورفي_2_تاجسيت_سيريليك_وبينكوربورا_تاج_فورمات` | `pymorphy2.tagset.CyrillicOpencorporaTag.FORMAT` | ثابت |
| `بيمورفي_2_تاجسيت_وبينكوربورا_تاج_فورمات` | `pymorphy2.tagset.OpencorporaTag.FORMAT` | ثابت |
| `بيمورفي_2_داوج_بريديكتيون_سوفيكسيس_DAWG_DATA_فورمات` | `pymorphy2.dawg.PredictionSuffixesDAWG.DATA_FORMAT` | ثابت |
| `بيمورفي_2_داوج_كلمات_داوج_DATA_فورمات` | `pymorphy2.dawg.WordsDawg.DATA_FORMAT` | ثابت |
| `بيمورفي_2_داوج_كونديتيونال_بروب_ديست_DAWG_مولتيبلير` | `pymorphy2.dawg.ConditionalProbDistDAWG.MULTIPLIER` | ثابت |
| `بيمورفي_2_داوج_يكستينسيون_افيلابل` | `pymorphy2.dawg.EXTENSION_AVAILABLE` | ثابت |
| `بيمورفي_2_كلي_DOC` | `pymorphy2.cli.DOC` | ثابت |
| `بيمورفي_2_كلي_PY2` | `pymorphy2.cli.PY2` | ثابت |
| `بيمورفي_2_لانج_رو_إعداد_ينيتيال_ليتيرس` | `pymorphy2.lang.ru.config.INITIAL_LETTERS` | ثابت |
| `بيمورفي_2_لانج_رو_ينيتيال_ليتيرس` | `pymorphy2.lang.ru.INITIAL_LETTERS` | ثابت |
| `بيمورفي_2_لانج_وك_إعداد_ينيتيال_ليتيرس` | `pymorphy2.lang.uk.config.INITIAL_LETTERS` | ثابت |
| `بيمورفي_2_لانج_وك_ينيتيال_ليتيرس` | `pymorphy2.lang.uk.INITIAL_LETTERS` | ثابت |
| `بيمورفي_2_وبينكوربورا_قاموس_ستوراج_كورينت_فورمات_فيرسيون` | `pymorphy2.opencorpora_dict.storage.CURRENT_FORMAT_VERSION` | ثابت |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_أول_اسم_اناليزير_TAG_باتيرن` | `pymorphy2.units.abbreviations.AbbreviatedFirstNameAnalyzer.TAG_PATTERN` | ثابت |
| `بيمورفي_2_ونيتس_ابريفياتيونس_ابريفياتيد_باترونيميك_اناليزير_TAG_باتيرن` | `pymorphy2.units.abbreviations.AbbreviatedPatronymicAnalyzer.TAG_PATTERN` | ثابت |
| `بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR` | `pymorphy2.units.by_shape.PunctuationAnalyzer.TAG_STR` | ثابت |
| `بيمورفي_2_ونيتس_حسب_شاب_بونكتواتيون_اناليزير_TAG_STR_CYR` | `pymorphy2.units.by_shape.PunctuationAnalyzer.TAG_STR_CYR` | ثابت |
| `بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR` | `pymorphy2.units.by_shape.RomanNumberAnalyzer.TAG_STR` | ثابت |
| `بيمورفي_2_ونيتس_حسب_شاب_رومان_رقم_اناليزير_TAG_STR_CYR` | `pymorphy2.units.by_shape.RomanNumberAnalyzer.TAG_STR_CYR` | ثابت |
| `بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR` | `pymorphy2.units.by_shape.LatinAnalyzer.TAG_STR` | ثابت |
| `بيمورفي_2_ونيتس_حسب_شاب_لاتين_اناليزير_TAG_STR_CYR` | `pymorphy2.units.by_shape.LatinAnalyzer.TAG_STR_CYR` | ثابت |
