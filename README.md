# مكتبة unit_scaling للغة APL

مكتبة unit_scaling للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `unit_scaling`.

## التثبيت

```
عمار مكتبة تحميل unit_scaling
```

أو من داخل مشروعك:

```apl
استورد unit_scaling
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `unit_scaling`، فلازم تكون متسطبة:

```
pip install unit-scaling
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 67، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيت_سكالينج_باراميتير_باراميتير` | `unit_scaling.parameter.Parameter` | دالة |
| `ونيت_سكالينج_باراميتير_باراميتير_بيانات` | `unit_scaling.parameter.ParameterData` | دالة |
| `ونيت_سكالينج_باراميتير_يملك_باراميتير_بيانات` | `unit_scaling.parameter.has_parameter_data` | دالة |
| `ونيت_سكالينج_ترانسفورمس_وتيلس_ابلي_ترانسفورم` | `unit_scaling.transforms.utils.apply_transform` | دالة |
| `ونيت_سكالينج_ترانسفورمس_وتيلس_باتش_إلى_يكسباند_مودوليس` | `unit_scaling.transforms.utils.patch_to_expand_modules` | دالة |
| `ونيت_سكالينج_ترانسفورمس_وتيلس_تورتش_ن_مودوليس_إلى_وسير_مودوليس` | `unit_scaling.transforms.utils.torch_nn_modules_to_user_modules` | دالة |
| `ونيت_سكالينج_ترانسفورمس_وتيلس_ريبلاك_نود_ويث_فونكتيون` | `unit_scaling.transforms.utils.replace_node_with_function` | دالة |
| `ونيت_سكالينج_دوكس_دوكسترينج_فروم` | `unit_scaling.docs.docstring_from` | دالة |
| `ونيت_سكالينج_دوكس_فورمات_دوكسترينج` | `unit_scaling.docs.format_docstring` | دالة |
| `ونيت_سكالينج_دوكس_مولت_دوكسترينج` | `unit_scaling.docs.mult_docstring` | دالة |
| `ونيت_سكالينج_دوكس_ينهيريت_دوكسترينج` | `unit_scaling.docs.inherit_docstring` | دالة |
| `ونيت_سكالينج_سكال_سكال_بود` | `unit_scaling.scale.scale_bwd` | دالة |
| `ونيت_سكالينج_سكال_سكال_فود` | `unit_scaling.scale.scale_fwd` | دالة |
| `ونيت_سكالينج_فورماتس_FP_فورمات` | `unit_scaling.formats.FPFormat` | دالة |
| `ونيت_سكالينج_فورماتس_FP_فورمات_كوانتيس` | `unit_scaling.formats.FPFormat.quantise` | دالة |
| `ونيت_سكالينج_فورماتس_FP_فورمات_كوانتيس_بود` | `unit_scaling.formats.FPFormat.quantise_bwd` | دالة |
| `ونيت_سكالينج_فورماتس_FP_فورمات_كوانتيس_فود` | `unit_scaling.formats.FPFormat.quantise_fwd` | دالة |
| `ونيت_سكالينج_فورماتس_صف_إلى_فورمات` | `unit_scaling.formats.tuple_to_format` | دالة |
| `ونيت_سكالينج_فورماتس_فورمات_إلى_صف` | `unit_scaling.formats.format_to_tuple` | دالة |
| `ونيت_سكالينج_فونكتيونال_أضف` | `unit_scaling.functional.add` | دالة |
| `ونيت_سكالينج_فونكتيونال_جيلو` | `unit_scaling.functional.gelu` | دالة |
| `ونيت_سكالينج_فونكتيونال_دروباوت` | `unit_scaling.functional.dropout` | دالة |
| `ونيت_سكالينج_فونكتيونال_رمس_نورم` | `unit_scaling.functional.rms_norm` | دالة |
| `ونيت_سكالينج_فونكتيونال_ريسيدوال_أضف` | `unit_scaling.functional.residual_add` | دالة |
| `ونيت_سكالينج_فونكتيونال_ريسيدوال_ابلي` | `unit_scaling.functional.residual_apply` | دالة |
| `ونيت_سكالينج_فونكتيونال_ريسيدوال_قسّم` | `unit_scaling.functional.residual_split` | دالة |
| `ونيت_سكالينج_فونكتيونال_سكاليد_دوت_ضرب_اتينتيون` | `unit_scaling.functional.scaled_dot_product_attention` | دالة |
| `ونيت_سكالينج_فونكتيونال_سوفتماكس` | `unit_scaling.functional.softmax` | دالة |
| `ونيت_سكالينج_فونكتيونال_سيلو` | `unit_scaling.functional.silu` | دالة |
| `ونيت_سكالينج_فونكتيونال_سيلو_جلو` | `unit_scaling.functional.silu_glu` | دالة |
| `ونيت_سكالينج_فونكتيونال_ضرب_مصفوفات` | `unit_scaling.functional.matmul` | دالة |
| `ونيت_سكالينج_فونكتيونال_كروس_ينتروبي` | `unit_scaling.functional.cross_entropy` | دالة |
| `ونيت_سكالينج_فونكتيونال_كونف_1_د` | `unit_scaling.functional.conv1d` | دالة |
| `ونيت_سكالينج_فونكتيونال_لير_نورم` | `unit_scaling.functional.layer_norm` | دالة |
| `ونيت_سكالينج_فونكتيونال_لينير` | `unit_scaling.functional.linear` | دالة |
| `ونيت_سكالينج_فونكتيونال_لينير_ريداوت` | `unit_scaling.functional.linear_readout` | دالة |
| `ونيت_سكالينج_فونكتيونال_مس_لوس` | `unit_scaling.functional.mse_loss` | دالة |
| `ونيت_سكالينج_فونكتيونال_يمبيدينج` | `unit_scaling.functional.embedding` | دالة |
| `ونيت_سكالينج_كور_فونكتيونال_ترانسفورمير_ريسيدوال_سكالينج_رول` | `unit_scaling.core.functional.transformer_residual_scaling_rule` | دالة |
| `ونيت_سكالينج_كور_فونكتيونال_رمس` | `unit_scaling.core.functional.rms` | دالة |
| `ونيت_سكالينج_كور_فونكتيونال_سكال_يليمينتويس` | `unit_scaling.core.functional.scale_elementwise` | دالة |
| `ونيت_سكالينج_كور_فونكتيونال_لوجاريثميك_ينتيربولاتيون` | `unit_scaling.core.functional.logarithmic_interpolation` | دالة |
| `ونيت_سكالينج_كونسترينتس_إلى_اوتبوت_سكال` | `unit_scaling.constraints.to_output_scale` | دالة |
| `ونيت_سكالينج_كونسترينتس_إلى_جراد_ينبوت_سكال` | `unit_scaling.constraints.to_grad_input_scale` | دالة |
| `ونيت_سكالينج_كونسترينتس_إلى_يسار_جراد_سكال` | `unit_scaling.constraints.to_left_grad_scale` | دالة |
| `ونيت_سكالينج_كونسترينتس_إلى_يمين_جراد_سكال` | `unit_scaling.constraints.to_right_grad_scale` | دالة |
| `ونيت_سكالينج_كونسترينتس_ابلي_كونسترينت` | `unit_scaling.constraints.apply_constraint` | دالة |
| `ونيت_سكالينج_كونسترينتس_امين` | `unit_scaling.constraints.amean` | دالة |
| `ونيت_سكالينج_كونسترينتس_جمين` | `unit_scaling.constraints.gmean` | دالة |
| `ونيت_سكالينج_كونسترينتس_همين` | `unit_scaling.constraints.hmean` | دالة |
| `ونيت_سكالينج_وبتيم_SGD` | `unit_scaling.optim.SGD` | دالة |
| `ونيت_سكالينج_وبتيم_ادام` | `unit_scaling.optim.Adam` | دالة |
| `ونيت_سكالينج_وبتيم_ادام_W` | `unit_scaling.optim.AdamW` | دالة |
| `ونيت_سكالينج_وبتيم_سكاليد_باراميتيرس` | `unit_scaling.optim.scaled_parameters` | دالة |
| `ونيت_سكالينج_وبتيم_لر_سكال_فور_ديبث` | `unit_scaling.optim.lr_scale_for_depth` | دالة |
| `ونيت_سكالينج_وبتيم_لر_سكال_فونك_ادام` | `unit_scaling.optim.lr_scale_func_adam` | دالة |
| `ونيت_سكالينج_وبتيم_لر_سكال_فونك_سجد` | `unit_scaling.optim.lr_scale_func_sgd` | دالة |
| `ونيت_سكالينج_وتيلس_اناليس_مودول` | `unit_scaling.utils.analyse_module` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكير` | `unit_scaling.utils.ScaleTracker` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكير_باكوارد` | `unit_scaling.utils.ScaleTracker.backward` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكير_تراك` | `unit_scaling.utils.ScaleTracker.track` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكير_فوروارد` | `unit_scaling.utils.ScaleTracker.forward` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير` | `unit_scaling.utils.ScaleTrackingInterpreter` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير_استدعاء_فونكتيون` | `unit_scaling.utils.ScaleTrackingInterpreter.call_function` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير_بلاسيهولدير` | `unit_scaling.utils.ScaleTrackingInterpreter.placeholder` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_تراكينج_ينتيربريتير_شغّل_نود` | `unit_scaling.utils.ScaleTrackingInterpreter.run_node` | دالة |
| `ونيت_سكالينج_وتيلس_سكال_زوج` | `unit_scaling.utils.ScalePair` | دالة |
