Last updated: 2026-12-08

# مكتبة estival للغة APL

مكتبة estival للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `estival`.

## التثبيت

```
عمار مكتبة تحميل estival
```

أو من داخل مشروعك:

```apl
استورد estival
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `estival`، فلازم تكون متسطبة:

```
pip install estival
```

## الكلمات اللي بتضيفها

**108 عنصراً عربياً** (الدوال: 102، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يستيفال_بريورس_أساس_بريور` | `estival.priors.BasePrior` | دالة |
| `يستيفال_بريورس_أساس_بريور_إلى_بيمك` | `estival.priors.BasePrior.to_pymc` | دالة |
| `يستيفال_بريورس_أساس_بريور_باوندس` | `estival.priors.BasePrior.bounds` | دالة |
| `يستيفال_بريورس_أساس_بريور_بدف` | `estival.priors.BasePrior.pdf` | دالة |
| `يستيفال_بريورس_أساس_بريور_بف` | `estival.priors.BasePrior.ppf` | دالة |
| `يستيفال_بريورس_أساس_بريور_جلب_سيريس` | `estival.priors.BasePrior.get_series` | دالة |
| `يستيفال_بريورس_أساس_بريور_فينيت_باوندس` | `estival.priors.BasePrior.finite_bounds` | دالة |
| `يستيفال_بريورس_أساس_بريور_كدف` | `estival.priors.BasePrior.cdf` | دالة |
| `يستيفال_بريورس_أساس_بريور_لوجبدف` | `estival.priors.BasePrior.logpdf` | دالة |
| `يستيفال_بريورس_بيتا_بريور` | `estival.priors.BetaPrior` | دالة |
| `يستيفال_بريورس_بيتا_بريور_إلى_بيمك` | `estival.priors.BetaPrior.to_pymc` | دالة |
| `يستيفال_بريورس_بيتا_بريور_فروم_متوسط_اند_سي` | `estival.priors.BetaPrior.from_mean_and_ci` | دالة |
| `يستيفال_بريورس_ترونك_نورمال_بريور` | `estival.priors.TruncNormalPrior` | دالة |
| `يستيفال_بريورس_ترونك_نورمال_بريور_إلى_بيمك` | `estival.priors.TruncNormalPrior.to_pymc` | دالة |
| `يستيفال_بريورس_جاما_بريور` | `estival.priors.GammaPrior` | دالة |
| `يستيفال_بريورس_جاما_بريور_إلى_بيمك` | `estival.priors.GammaPrior.to_pymc` | دالة |
| `يستيفال_بريورس_جاما_بريور_فروم_متوسط` | `estival.priors.GammaPrior.from_mean` | دالة |
| `يستيفال_بريورس_جاما_بريور_فروم_نمط` | `estival.priors.GammaPrior.from_mode` | دالة |
| `يستيفال_بريورس_نورمال_بريور` | `estival.priors.NormalPrior` | دالة |
| `يستيفال_بريورس_نورمال_بريور_إلى_بيمك` | `estival.priors.NormalPrior.to_pymc` | دالة |
| `يستيفال_بريورس_ونيفورم_بريور` | `estival.priors.UniformPrior` | دالة |
| `يستيفال_بريورس_ونيفورم_بريور_إلى_بيمك` | `estival.priors.UniformPrior.to_pymc` | دالة |
| `يستيفال_تارجيتس_أساس_تارجيت` | `estival.targets.BaseTarget` | دالة |
| `يستيفال_تارجيتس_أساس_تارجيت_جلب_بريورس` | `estival.targets.BaseTarget.get_priors` | دالة |
| `يستيفال_تارجيتس_أساس_تارجيت_جلب_يفالواتور` | `estival.targets.BaseTarget.get_evaluator` | دالة |
| `يستيفال_تارجيتس_أساس_تارجيت_فيلتيريد` | `estival.targets.BaseTarget.filtered` | دالة |
| `يستيفال_تارجيتس_بيتا_تارجيت` | `estival.targets.BetaTarget` | دالة |
| `يستيفال_تارجيتس_بيتا_تارجيت_جلب_يفالواتور` | `estival.targets.BetaTarget.get_evaluator` | دالة |
| `يستيفال_تارجيتس_بيتا_تارجيت_فروم_متوسط_اند_سي` | `estival.targets.BetaTarget.from_mean_and_ci` | دالة |
| `يستيفال_تارجيتس_بيتا_يفالواتور` | `estival.targets.BetaEvaluator` | دالة |
| `يستيفال_تارجيتس_بيتا_يفالواتور_يفالوات` | `estival.targets.BetaEvaluator.evaluate` | دالة |
| `يستيفال_تارجيتس_بينوميال_تارجيت` | `estival.targets.BinomialTarget` | دالة |
| `يستيفال_تارجيتس_بينوميال_تارجيت_جلب_يفالواتور` | `estival.targets.BinomialTarget.get_evaluator` | دالة |
| `يستيفال_تارجيتس_بينوميال_يفالواتور` | `estival.targets.BinomialEvaluator` | دالة |
| `يستيفال_تارجيتس_بينوميال_يفالواتور_يفالوات` | `estival.targets.BinomialEvaluator.evaluate` | دالة |
| `يستيفال_تارجيتس_تارجيت_يفالواتور` | `estival.targets.TargetEvaluator` | دالة |
| `يستيفال_تارجيتس_تارجيت_يفالواتور_يفالوات` | `estival.targets.TargetEvaluator.evaluate` | دالة |
| `يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت` | `estival.targets.TruncatedNormalTarget` | دالة |
| `يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_جلب_بريورس` | `estival.targets.TruncatedNormalTarget.get_priors` | دالة |
| `يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_جلب_يفالواتور` | `estival.targets.TruncatedNormalTarget.get_evaluator` | دالة |
| `يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_يفالواتور` | `estival.targets.TruncatedNormalTargetEvaluator` | دالة |
| `يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_يفالواتور_يفالوات` | `estival.targets.TruncatedNormalTargetEvaluator.evaluate` | دالة |
| `يستيفال_تارجيتس_جلب_تارجيت_سد` | `estival.targets.get_target_sd` | دالة |
| `يستيفال_تارجيتس_كوستوم_تارجيت` | `estival.targets.CustomTarget` | دالة |
| `يستيفال_تارجيتس_كوستوم_تارجيت_جلب_يفالواتور` | `estival.targets.CustomTarget.get_evaluator` | دالة |
| `يستيفال_تارجيتس_كوستوم_تارجيت_يفالواتور` | `estival.targets.CustomTargetEvaluator` | دالة |
| `يستيفال_تارجيتس_كوستوم_تارجيت_يفالواتور_يفالوات` | `estival.targets.CustomTargetEvaluator.evaluate` | دالة |
| `يستيفال_تارجيتس_نورمال_تارجيت` | `estival.targets.NormalTarget` | دالة |
| `يستيفال_تارجيتس_نورمال_تارجيت_جلب_بريورس` | `estival.targets.NormalTarget.get_priors` | دالة |
| `يستيفال_تارجيتس_نورمال_تارجيت_جلب_يفالواتور` | `estival.targets.NormalTarget.get_evaluator` | دالة |
| `يستيفال_تارجيتس_نورمال_تارجيت_يفالواتور` | `estival.targets.NormalTargetEvaluator` | دالة |
| `يستيفال_تارجيتس_نورمال_تارجيت_يفالواتور_يفالوات` | `estival.targets.NormalTargetEvaluator.evaluate` | دالة |
| `يستيفال_تارجيتس_نيجاتيف_بينوميال_تارجيت` | `estival.targets.NegativeBinomialTarget` | دالة |
| `يستيفال_تارجيتس_نيجاتيف_بينوميال_تارجيت_جلب_بريورس` | `estival.targets.NegativeBinomialTarget.get_priors` | دالة |
| `يستيفال_تارجيتس_نيجاتيف_بينوميال_تارجيت_جلب_يفالواتور` | `estival.targets.NegativeBinomialTarget.get_evaluator` | دالة |
| `يستيفال_تارجيتس_نيجاتيف_بينوميال_يفالواتور` | `estival.targets.NegativeBinomialEvaluator` | دالة |
| `يستيفال_تارجيتس_نيجاتيف_بينوميال_يفالواتور_يفالوات` | `estival.targets.NegativeBinomialEvaluator.evaluate` | دالة |
| `يستيفال_سامبلينج_تولس_حمّل_كل_فروم_هدف` | `estival.sampling.tools.load_all_from_hdf` | دالة |
| `يستيفال_سامبلينج_تولس_داتافرام_إلى_سامبليتيراتور` | `estival.sampling.tools.dataframe_to_sampleiterator` | دالة |
| `يستيفال_سامبلينج_تولس_سامبليد_ريسولتس` | `estival.sampling.tools.SampledResults` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر` | `estival.sampling.tools.SampleIterator` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر_إلى_اري` | `estival.sampling.tools.SampleIterator.to_array` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر_إلى_هدف_5` | `estival.sampling.tools.SampleIterator.to_hdf5` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر_اقرأ_هدف_5` | `estival.sampling.tools.SampleIterator.read_hdf5` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر_ضبط_فهرس` | `estival.sampling.tools.SampleIterator.set_index` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر_فروم_اري` | `estival.sampling.tools.SampleIterator.from_array` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر_كونفيرت` | `estival.sampling.tools.SampleIterator.convert` | دالة |
| `يستيفال_سامبلينج_تولس_عينة_مكرر_يتيروس` | `estival.sampling.tools.SampleIterator.iterrows` | دالة |
| `يستيفال_سامبلينج_تولس_فاليدات_سامبليكونتينير` | `estival.sampling.tools.validate_samplecontainer` | دالة |
| `يستيفال_سامبلينج_تولس_فهرس_جيتير` | `estival.sampling.tools.IndexGetter` | دالة |
| `يستيفال_سامبلينج_تولس_كساري_إلى_سامبليتيراتور` | `estival.sampling.tools.xarray_to_sampleiterator` | دالة |
| `يستيفال_سامبلينج_تولس_كوانتيليس_فور_ريسولتس` | `estival.sampling.tools.quantiles_for_results` | دالة |
| `يستيفال_سامبلينج_تولس_ليكيليهود_يكستراس_فور_سامبليس` | `estival.sampling.tools.likelihood_extras_for_samples` | دالة |
| `يستيفال_سامبلينج_تولس_ليكيليهود_يكستراس_فور_يداتا` | `estival.sampling.tools.likelihood_extras_for_idata` | دالة |
| `يستيفال_سامبلينج_تولس_موديل_ريسولتس_فور_سامبليس` | `estival.sampling.tools.model_results_for_samples` | دالة |
| `يستيفال_سامبلينج_تولس_يداتا_إلى_سامبليتيراتور` | `estival.sampling.tools.idata_to_sampleiterator` | دالة |
| `يستيفال_موديل_بيسيان_كومبارتمينتال_موديل` | `estival.model.BayesianCompartmentalModel` | دالة |
| `يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_شغّل` | `estival.model.BayesianCompartmentalModel.run` | دالة |
| `يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_شغّل_جاكس` | `estival.model.BayesianCompartmentalModel.run_jax` | دالة |
| `يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_لوجبريور` | `estival.model.BayesianCompartmentalModel.logprior` | دالة |
| `يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_لوجبوستيريور` | `estival.model.BayesianCompartmentalModel.logposterior` | دالة |
| `يستيفال_موديل_ريسولتس_بيانات` | `estival.model.ResultsData` | دالة |
| `يستيفال_موديل_كابتور_موديل_كوارجس` | `estival.model.capture_model_kwargs` | دالة |
| `يستيفال_وتيلس_باراليل_بروسيس_ينيت_كلاودبيكل` | `estival.utils.parallel.process_init_cloudpickle` | دالة |
| `يستيفال_وتيلس_باراليل_جينيريك_كبكل_وركير` | `estival.utils.parallel.generic_cpkl_worker` | دالة |
| `يستيفال_وتيلس_باراليل_طبّق_باراليل` | `estival.utils.parallel.map_parallel` | دالة |
| `يستيفال_وتيلس_عينة_بريور_حجم_معلومات` | `estival.utils.sample.PriorSizeInfo` | دالة |
| `يستيفال_وتيلس_عينة_بف` | `estival.utils.sample.ppf` | دالة |
| `يستيفال_وتيلس_عينة_جلب_بريور_سيزينفو` | `estival.utils.sample.get_prior_sizeinfo` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير` | `estival.utils.sample.SampledPriorsManager` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_بف` | `estival.utils.sample.SampledPriorsManager.ppf` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_ديستانك_ماتريكس` | `estival.utils.sample.SampledPriorsManager.distance_matrix` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_سوبول` | `estival.utils.sample.SampledPriorsManager.sobol` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_كدف` | `estival.utils.sample.SampledPriorsManager.cdf` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_كونسترين` | `estival.utils.sample.SampledPriorsManager.constrain` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_كونفيرت` | `estival.utils.sample.SampledPriorsManager.convert` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_لهس` | `estival.utils.sample.SampledPriorsManager.lhs` | دالة |
| `يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_ونيفورم` | `estival.utils.sample.SampledPriorsManager.uniform` | دالة |
| `يستيفال_وتيلس_عينة_عينة_أنواع` | `estival.utils.sample.SampleTypes` | دالة |
| `يستيفال_وتيلس_عينة_كدف` | `estival.utils.sample.cdf` | دالة |
| `يستيفال_وتيلس_عينة_كونسترين` | `estival.utils.sample.constrain` | دالة |
| `يستيفال_وتيلس_عينة_كونفيرت_عينة_نوع` | `estival.utils.sample.convert_sample_type` | دالة |
| `يستيفال_وتيلس_عينة_عينة_أنواع_ARRAY` | `estival.utils.sample.SampleTypes.ARRAY` | ثابت |
| `يستيفال_وتيلس_عينة_عينة_أنواع_DICT` | `estival.utils.sample.SampleTypes.DICT` | ثابت |
| `يستيفال_وتيلس_عينة_عينة_أنواع_INPUT` | `estival.utils.sample.SampleTypes.INPUT` | ثابت |
| `يستيفال_وتيلس_عينة_عينة_أنواع_LIST_OF_DICTS` | `estival.utils.sample.SampleTypes.LIST_OF_DICTS` | ثابت |
| `يستيفال_وتيلس_عينة_عينة_أنواع_بانداس` | `estival.utils.sample.SampleTypes.PANDAS` | ثابت |
| `يستيفال_وتيلس_عينة_عينة_أنواع_سامبليتيراتور` | `estival.utils.sample.SampleTypes.SAMPLEITERATOR` | ثابت |
