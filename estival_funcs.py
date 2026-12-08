"""مولّد تلقائياً — مكتبة estival لـ APL.

مكتبة estival للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية estival، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESTIVAL_FUNCS = {
    "يستيفال_بريورس_أساس_بريور": "estival.priors.BasePrior",
    "يستيفال_بريورس_أساس_بريور_إلى_بيمك": "estival.priors.BasePrior.to_pymc",
    "يستيفال_بريورس_أساس_بريور_باوندس": "estival.priors.BasePrior.bounds",
    "يستيفال_بريورس_أساس_بريور_بدف": "estival.priors.BasePrior.pdf",
    "يستيفال_بريورس_أساس_بريور_بف": "estival.priors.BasePrior.ppf",
    "يستيفال_بريورس_أساس_بريور_جلب_سيريس": "estival.priors.BasePrior.get_series",
    "يستيفال_بريورس_أساس_بريور_فينيت_باوندس": "estival.priors.BasePrior.finite_bounds",
    "يستيفال_بريورس_أساس_بريور_كدف": "estival.priors.BasePrior.cdf",
    "يستيفال_بريورس_أساس_بريور_لوجبدف": "estival.priors.BasePrior.logpdf",
    "يستيفال_بريورس_بيتا_بريور": "estival.priors.BetaPrior",
    "يستيفال_بريورس_بيتا_بريور_إلى_بيمك": "estival.priors.BetaPrior.to_pymc",
    "يستيفال_بريورس_بيتا_بريور_فروم_متوسط_اند_سي": "estival.priors.BetaPrior.from_mean_and_ci",
    "يستيفال_بريورس_ترونك_نورمال_بريور": "estival.priors.TruncNormalPrior",
    "يستيفال_بريورس_ترونك_نورمال_بريور_إلى_بيمك": "estival.priors.TruncNormalPrior.to_pymc",
    "يستيفال_بريورس_جاما_بريور": "estival.priors.GammaPrior",
    "يستيفال_بريورس_جاما_بريور_إلى_بيمك": "estival.priors.GammaPrior.to_pymc",
    "يستيفال_بريورس_جاما_بريور_فروم_متوسط": "estival.priors.GammaPrior.from_mean",
    "يستيفال_بريورس_جاما_بريور_فروم_نمط": "estival.priors.GammaPrior.from_mode",
    "يستيفال_بريورس_نورمال_بريور": "estival.priors.NormalPrior",
    "يستيفال_بريورس_نورمال_بريور_إلى_بيمك": "estival.priors.NormalPrior.to_pymc",
    "يستيفال_بريورس_ونيفورم_بريور": "estival.priors.UniformPrior",
    "يستيفال_بريورس_ونيفورم_بريور_إلى_بيمك": "estival.priors.UniformPrior.to_pymc",
    "يستيفال_تارجيتس_أساس_تارجيت": "estival.targets.BaseTarget",
    "يستيفال_تارجيتس_أساس_تارجيت_جلب_بريورس": "estival.targets.BaseTarget.get_priors",
    "يستيفال_تارجيتس_أساس_تارجيت_جلب_يفالواتور": "estival.targets.BaseTarget.get_evaluator",
    "يستيفال_تارجيتس_أساس_تارجيت_فيلتيريد": "estival.targets.BaseTarget.filtered",
    "يستيفال_تارجيتس_بيتا_تارجيت": "estival.targets.BetaTarget",
    "يستيفال_تارجيتس_بيتا_تارجيت_جلب_يفالواتور": "estival.targets.BetaTarget.get_evaluator",
    "يستيفال_تارجيتس_بيتا_تارجيت_فروم_متوسط_اند_سي": "estival.targets.BetaTarget.from_mean_and_ci",
    "يستيفال_تارجيتس_بيتا_يفالواتور": "estival.targets.BetaEvaluator",
    "يستيفال_تارجيتس_بيتا_يفالواتور_يفالوات": "estival.targets.BetaEvaluator.evaluate",
    "يستيفال_تارجيتس_بينوميال_تارجيت": "estival.targets.BinomialTarget",
    "يستيفال_تارجيتس_بينوميال_تارجيت_جلب_يفالواتور": "estival.targets.BinomialTarget.get_evaluator",
    "يستيفال_تارجيتس_بينوميال_يفالواتور": "estival.targets.BinomialEvaluator",
    "يستيفال_تارجيتس_بينوميال_يفالواتور_يفالوات": "estival.targets.BinomialEvaluator.evaluate",
    "يستيفال_تارجيتس_تارجيت_يفالواتور": "estival.targets.TargetEvaluator",
    "يستيفال_تارجيتس_تارجيت_يفالواتور_يفالوات": "estival.targets.TargetEvaluator.evaluate",
    "يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت": "estival.targets.TruncatedNormalTarget",
    "يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_جلب_بريورس": "estival.targets.TruncatedNormalTarget.get_priors",
    "يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_جلب_يفالواتور": "estival.targets.TruncatedNormalTarget.get_evaluator",
    "يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_يفالواتور": "estival.targets.TruncatedNormalTargetEvaluator",
    "يستيفال_تارجيتس_ترونكاتيد_نورمال_تارجيت_يفالواتور_يفالوات": "estival.targets.TruncatedNormalTargetEvaluator.evaluate",
    "يستيفال_تارجيتس_جلب_تارجيت_سد": "estival.targets.get_target_sd",
    "يستيفال_تارجيتس_كوستوم_تارجيت": "estival.targets.CustomTarget",
    "يستيفال_تارجيتس_كوستوم_تارجيت_جلب_يفالواتور": "estival.targets.CustomTarget.get_evaluator",
    "يستيفال_تارجيتس_كوستوم_تارجيت_يفالواتور": "estival.targets.CustomTargetEvaluator",
    "يستيفال_تارجيتس_كوستوم_تارجيت_يفالواتور_يفالوات": "estival.targets.CustomTargetEvaluator.evaluate",
    "يستيفال_تارجيتس_نورمال_تارجيت": "estival.targets.NormalTarget",
    "يستيفال_تارجيتس_نورمال_تارجيت_جلب_بريورس": "estival.targets.NormalTarget.get_priors",
    "يستيفال_تارجيتس_نورمال_تارجيت_جلب_يفالواتور": "estival.targets.NormalTarget.get_evaluator",
    "يستيفال_تارجيتس_نورمال_تارجيت_يفالواتور": "estival.targets.NormalTargetEvaluator",
    "يستيفال_تارجيتس_نورمال_تارجيت_يفالواتور_يفالوات": "estival.targets.NormalTargetEvaluator.evaluate",
    "يستيفال_تارجيتس_نيجاتيف_بينوميال_تارجيت": "estival.targets.NegativeBinomialTarget",
    "يستيفال_تارجيتس_نيجاتيف_بينوميال_تارجيت_جلب_بريورس": "estival.targets.NegativeBinomialTarget.get_priors",
    "يستيفال_تارجيتس_نيجاتيف_بينوميال_تارجيت_جلب_يفالواتور": "estival.targets.NegativeBinomialTarget.get_evaluator",
    "يستيفال_تارجيتس_نيجاتيف_بينوميال_يفالواتور": "estival.targets.NegativeBinomialEvaluator",
    "يستيفال_تارجيتس_نيجاتيف_بينوميال_يفالواتور_يفالوات": "estival.targets.NegativeBinomialEvaluator.evaluate",
    "يستيفال_سامبلينج_تولس_حمّل_كل_فروم_هدف": "estival.sampling.tools.load_all_from_hdf",
    "يستيفال_سامبلينج_تولس_داتافرام_إلى_سامبليتيراتور": "estival.sampling.tools.dataframe_to_sampleiterator",
    "يستيفال_سامبلينج_تولس_سامبليد_ريسولتس": "estival.sampling.tools.SampledResults",
    "يستيفال_سامبلينج_تولس_عينة_مكرر": "estival.sampling.tools.SampleIterator",
    "يستيفال_سامبلينج_تولس_عينة_مكرر_إلى_اري": "estival.sampling.tools.SampleIterator.to_array",
    "يستيفال_سامبلينج_تولس_عينة_مكرر_إلى_هدف_5": "estival.sampling.tools.SampleIterator.to_hdf5",
    "يستيفال_سامبلينج_تولس_عينة_مكرر_اقرأ_هدف_5": "estival.sampling.tools.SampleIterator.read_hdf5",
    "يستيفال_سامبلينج_تولس_عينة_مكرر_ضبط_فهرس": "estival.sampling.tools.SampleIterator.set_index",
    "يستيفال_سامبلينج_تولس_عينة_مكرر_فروم_اري": "estival.sampling.tools.SampleIterator.from_array",
    "يستيفال_سامبلينج_تولس_عينة_مكرر_كونفيرت": "estival.sampling.tools.SampleIterator.convert",
    "يستيفال_سامبلينج_تولس_عينة_مكرر_يتيروس": "estival.sampling.tools.SampleIterator.iterrows",
    "يستيفال_سامبلينج_تولس_فاليدات_سامبليكونتينير": "estival.sampling.tools.validate_samplecontainer",
    "يستيفال_سامبلينج_تولس_فهرس_جيتير": "estival.sampling.tools.IndexGetter",
    "يستيفال_سامبلينج_تولس_كساري_إلى_سامبليتيراتور": "estival.sampling.tools.xarray_to_sampleiterator",
    "يستيفال_سامبلينج_تولس_كوانتيليس_فور_ريسولتس": "estival.sampling.tools.quantiles_for_results",
    "يستيفال_سامبلينج_تولس_ليكيليهود_يكستراس_فور_سامبليس": "estival.sampling.tools.likelihood_extras_for_samples",
    "يستيفال_سامبلينج_تولس_ليكيليهود_يكستراس_فور_يداتا": "estival.sampling.tools.likelihood_extras_for_idata",
    "يستيفال_سامبلينج_تولس_موديل_ريسولتس_فور_سامبليس": "estival.sampling.tools.model_results_for_samples",
    "يستيفال_سامبلينج_تولس_يداتا_إلى_سامبليتيراتور": "estival.sampling.tools.idata_to_sampleiterator",
    "يستيفال_موديل_بيسيان_كومبارتمينتال_موديل": "estival.model.BayesianCompartmentalModel",
    "يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_شغّل": "estival.model.BayesianCompartmentalModel.run",
    "يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_شغّل_جاكس": "estival.model.BayesianCompartmentalModel.run_jax",
    "يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_لوجبريور": "estival.model.BayesianCompartmentalModel.logprior",
    "يستيفال_موديل_بيسيان_كومبارتمينتال_موديل_لوجبوستيريور": "estival.model.BayesianCompartmentalModel.logposterior",
    "يستيفال_موديل_ريسولتس_بيانات": "estival.model.ResultsData",
    "يستيفال_موديل_كابتور_موديل_كوارجس": "estival.model.capture_model_kwargs",
    "يستيفال_وتيلس_باراليل_بروسيس_ينيت_كلاودبيكل": "estival.utils.parallel.process_init_cloudpickle",
    "يستيفال_وتيلس_باراليل_جينيريك_كبكل_وركير": "estival.utils.parallel.generic_cpkl_worker",
    "يستيفال_وتيلس_باراليل_طبّق_باراليل": "estival.utils.parallel.map_parallel",
    "يستيفال_وتيلس_عينة_بريور_حجم_معلومات": "estival.utils.sample.PriorSizeInfo",
    "يستيفال_وتيلس_عينة_بف": "estival.utils.sample.ppf",
    "يستيفال_وتيلس_عينة_جلب_بريور_سيزينفو": "estival.utils.sample.get_prior_sizeinfo",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير": "estival.utils.sample.SampledPriorsManager",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_بف": "estival.utils.sample.SampledPriorsManager.ppf",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_ديستانك_ماتريكس": "estival.utils.sample.SampledPriorsManager.distance_matrix",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_سوبول": "estival.utils.sample.SampledPriorsManager.sobol",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_كدف": "estival.utils.sample.SampledPriorsManager.cdf",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_كونسترين": "estival.utils.sample.SampledPriorsManager.constrain",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_كونفيرت": "estival.utils.sample.SampledPriorsManager.convert",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_لهس": "estival.utils.sample.SampledPriorsManager.lhs",
    "يستيفال_وتيلس_عينة_سامبليد_بريورس_ماناجير_ونيفورم": "estival.utils.sample.SampledPriorsManager.uniform",
    "يستيفال_وتيلس_عينة_عينة_أنواع": "estival.utils.sample.SampleTypes",
    "يستيفال_وتيلس_عينة_كدف": "estival.utils.sample.cdf",
    "يستيفال_وتيلس_عينة_كونسترين": "estival.utils.sample.constrain",
    "يستيفال_وتيلس_عينة_كونفيرت_عينة_نوع": "estival.utils.sample.convert_sample_type",
}

ESTIVAL_CONSTS = {
    "يستيفال_وتيلس_عينة_عينة_أنواع_ARRAY": "estival.utils.sample.SampleTypes.ARRAY",
    "يستيفال_وتيلس_عينة_عينة_أنواع_DICT": "estival.utils.sample.SampleTypes.DICT",
    "يستيفال_وتيلس_عينة_عينة_أنواع_INPUT": "estival.utils.sample.SampleTypes.INPUT",
    "يستيفال_وتيلس_عينة_عينة_أنواع_LIST_OF_DICTS": "estival.utils.sample.SampleTypes.LIST_OF_DICTS",
    "يستيفال_وتيلس_عينة_عينة_أنواع_بانداس": "estival.utils.sample.SampleTypes.PANDAS",
    "يستيفال_وتيلس_عينة_عينة_أنواع_سامبليتيراتور": "estival.utils.sample.SampleTypes.SAMPLEITERATOR",
}

IMPORT_MODULES = ['estival', 'estival.model', 'estival.priors', 'estival.sampling.tools', 'estival.targets', 'estival.utils.parallel', 'estival.utils.sample']
IMPORT_CHECK = r"(?<![\w.])(?:estival)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESTIVAL_HELP = [
    "# estival - مكتبة estival للغة APL",
]

_ESTIVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _estival_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESTIVAL_CONSTS:
        return ESTIVAL_CONSTS[word]
    if word in ESTIVAL_FUNCS:
        return ESTIVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESTIVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESTIVAL_TOKEN.sub(_estival_replace, text)
