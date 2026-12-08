"""مولّد تلقائياً — مكتبة unit_scaling لـ APL.

مكتبة unit_scaling للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unit_scaling، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIT_SCALING_FUNCS = {
    "ونيت_سكالينج_باراميتير_باراميتير": "unit_scaling.parameter.Parameter",
    "ونيت_سكالينج_باراميتير_باراميتير_بيانات": "unit_scaling.parameter.ParameterData",
    "ونيت_سكالينج_باراميتير_يملك_باراميتير_بيانات": "unit_scaling.parameter.has_parameter_data",
    "ونيت_سكالينج_ترانسفورمس_وتيلس_ابلي_ترانسفورم": "unit_scaling.transforms.utils.apply_transform",
    "ونيت_سكالينج_ترانسفورمس_وتيلس_باتش_إلى_يكسباند_مودوليس": "unit_scaling.transforms.utils.patch_to_expand_modules",
    "ونيت_سكالينج_ترانسفورمس_وتيلس_تورتش_ن_مودوليس_إلى_وسير_مودوليس": "unit_scaling.transforms.utils.torch_nn_modules_to_user_modules",
    "ونيت_سكالينج_ترانسفورمس_وتيلس_ريبلاك_نود_ويث_فونكتيون": "unit_scaling.transforms.utils.replace_node_with_function",
    "ونيت_سكالينج_دوكس_دوكسترينج_فروم": "unit_scaling.docs.docstring_from",
    "ونيت_سكالينج_دوكس_فورمات_دوكسترينج": "unit_scaling.docs.format_docstring",
    "ونيت_سكالينج_دوكس_مولت_دوكسترينج": "unit_scaling.docs.mult_docstring",
    "ونيت_سكالينج_دوكس_ينهيريت_دوكسترينج": "unit_scaling.docs.inherit_docstring",
    "ونيت_سكالينج_سكال_سكال_بود": "unit_scaling.scale.scale_bwd",
    "ونيت_سكالينج_سكال_سكال_فود": "unit_scaling.scale.scale_fwd",
    "ونيت_سكالينج_فورماتس_FP_فورمات": "unit_scaling.formats.FPFormat",
    "ونيت_سكالينج_فورماتس_FP_فورمات_كوانتيس": "unit_scaling.formats.FPFormat.quantise",
    "ونيت_سكالينج_فورماتس_FP_فورمات_كوانتيس_بود": "unit_scaling.formats.FPFormat.quantise_bwd",
    "ونيت_سكالينج_فورماتس_FP_فورمات_كوانتيس_فود": "unit_scaling.formats.FPFormat.quantise_fwd",
    "ونيت_سكالينج_فورماتس_صف_إلى_فورمات": "unit_scaling.formats.tuple_to_format",
    "ونيت_سكالينج_فورماتس_فورمات_إلى_صف": "unit_scaling.formats.format_to_tuple",
    "ونيت_سكالينج_فونكتيونال_أضف": "unit_scaling.functional.add",
    "ونيت_سكالينج_فونكتيونال_جيلو": "unit_scaling.functional.gelu",
    "ونيت_سكالينج_فونكتيونال_دروباوت": "unit_scaling.functional.dropout",
    "ونيت_سكالينج_فونكتيونال_رمس_نورم": "unit_scaling.functional.rms_norm",
    "ونيت_سكالينج_فونكتيونال_ريسيدوال_أضف": "unit_scaling.functional.residual_add",
    "ونيت_سكالينج_فونكتيونال_ريسيدوال_ابلي": "unit_scaling.functional.residual_apply",
    "ونيت_سكالينج_فونكتيونال_ريسيدوال_قسّم": "unit_scaling.functional.residual_split",
    "ونيت_سكالينج_فونكتيونال_سكاليد_دوت_ضرب_اتينتيون": "unit_scaling.functional.scaled_dot_product_attention",
    "ونيت_سكالينج_فونكتيونال_سوفتماكس": "unit_scaling.functional.softmax",
    "ونيت_سكالينج_فونكتيونال_سيلو": "unit_scaling.functional.silu",
    "ونيت_سكالينج_فونكتيونال_سيلو_جلو": "unit_scaling.functional.silu_glu",
    "ونيت_سكالينج_فونكتيونال_ضرب_مصفوفات": "unit_scaling.functional.matmul",
    "ونيت_سكالينج_فونكتيونال_كروس_ينتروبي": "unit_scaling.functional.cross_entropy",
    "ونيت_سكالينج_فونكتيونال_كونف_1_د": "unit_scaling.functional.conv1d",
    "ونيت_سكالينج_فونكتيونال_لير_نورم": "unit_scaling.functional.layer_norm",
    "ونيت_سكالينج_فونكتيونال_لينير": "unit_scaling.functional.linear",
    "ونيت_سكالينج_فونكتيونال_لينير_ريداوت": "unit_scaling.functional.linear_readout",
    "ونيت_سكالينج_فونكتيونال_مس_لوس": "unit_scaling.functional.mse_loss",
    "ونيت_سكالينج_فونكتيونال_يمبيدينج": "unit_scaling.functional.embedding",
    "ونيت_سكالينج_كور_فونكتيونال_ترانسفورمير_ريسيدوال_سكالينج_رول": "unit_scaling.core.functional.transformer_residual_scaling_rule",
    "ونيت_سكالينج_كور_فونكتيونال_رمس": "unit_scaling.core.functional.rms",
    "ونيت_سكالينج_كور_فونكتيونال_سكال_يليمينتويس": "unit_scaling.core.functional.scale_elementwise",
    "ونيت_سكالينج_كور_فونكتيونال_لوجاريثميك_ينتيربولاتيون": "unit_scaling.core.functional.logarithmic_interpolation",
    "ونيت_سكالينج_كونسترينتس_إلى_اوتبوت_سكال": "unit_scaling.constraints.to_output_scale",
    "ونيت_سكالينج_كونسترينتس_إلى_جراد_ينبوت_سكال": "unit_scaling.constraints.to_grad_input_scale",
    "ونيت_سكالينج_كونسترينتس_إلى_يسار_جراد_سكال": "unit_scaling.constraints.to_left_grad_scale",
    "ونيت_سكالينج_كونسترينتس_إلى_يمين_جراد_سكال": "unit_scaling.constraints.to_right_grad_scale",
    "ونيت_سكالينج_كونسترينتس_ابلي_كونسترينت": "unit_scaling.constraints.apply_constraint",
    "ونيت_سكالينج_كونسترينتس_امين": "unit_scaling.constraints.amean",
    "ونيت_سكالينج_كونسترينتس_جمين": "unit_scaling.constraints.gmean",
    "ونيت_سكالينج_كونسترينتس_همين": "unit_scaling.constraints.hmean",
    "ونيت_سكالينج_وبتيم_SGD": "unit_scaling.optim.SGD",
    "ونيت_سكالينج_وبتيم_ادام": "unit_scaling.optim.Adam",
    "ونيت_سكالينج_وبتيم_ادام_W": "unit_scaling.optim.AdamW",
    "ونيت_سكالينج_وبتيم_سكاليد_باراميتيرس": "unit_scaling.optim.scaled_parameters",
    "ونيت_سكالينج_وبتيم_لر_سكال_فور_ديبث": "unit_scaling.optim.lr_scale_for_depth",
    "ونيت_سكالينج_وبتيم_لر_سكال_فونك_ادام": "unit_scaling.optim.lr_scale_func_adam",
    "ونيت_سكالينج_وبتيم_لر_سكال_فونك_سجد": "unit_scaling.optim.lr_scale_func_sgd",
    "ونيت_سكالينج_وتيلس_اناليس_مودول": "unit_scaling.utils.analyse_module",
    "ونيت_سكالينج_وتيلس_سكال_تراكير": "unit_scaling.utils.ScaleTracker",
    "ونيت_سكالينج_وتيلس_سكال_تراكير_باكوارد": "unit_scaling.utils.ScaleTracker.backward",
    "ونيت_سكالينج_وتيلس_سكال_تراكير_تراك": "unit_scaling.utils.ScaleTracker.track",
    "ونيت_سكالينج_وتيلس_سكال_تراكير_فوروارد": "unit_scaling.utils.ScaleTracker.forward",
    "ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير": "unit_scaling.utils.ScaleTrackingInterpreter",
    "ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير_استدعاء_فونكتيون": "unit_scaling.utils.ScaleTrackingInterpreter.call_function",
    "ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير_بلاسيهولدير": "unit_scaling.utils.ScaleTrackingInterpreter.placeholder",
    "ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير_شغّل_نود": "unit_scaling.utils.ScaleTrackingInterpreter.run_node",
    "ونيت_سكالينج_وتيلس_سكال_زوج": "unit_scaling.utils.ScalePair",
}

UNIT_SCALING_CONSTS = {
}

IMPORT_MODULES = ['unit_scaling', 'unit_scaling.constraints', 'unit_scaling.core.functional', 'unit_scaling.docs', 'unit_scaling.formats', 'unit_scaling.functional', 'unit_scaling.optim', 'unit_scaling.parameter', 'unit_scaling.scale', 'unit_scaling.transforms.utils', 'unit_scaling.utils']
IMPORT_CHECK = r"(?<![\w.])(?:unit_scaling)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIT_SCALING_HELP = [
    "# unit_scaling - مكتبة unit_scaling للغة APL",
]

_UNIT_SCALING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unit_scaling_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIT_SCALING_CONSTS:
        return UNIT_SCALING_CONSTS[word]
    if word in UNIT_SCALING_FUNCS:
        return UNIT_SCALING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIT_SCALING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIT_SCALING_TOKEN.sub(_unit_scaling_replace, text)
