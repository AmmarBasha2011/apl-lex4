"""مولّد تلقائياً — مكتبة lex4 لـ APL.

مكتبة lex4 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lex4، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LEX4_FUNCS = {
    "ليكس_4_ادابت_جير_إحصاءات": "lex4.adapt_gear.stats",
    "ليكس_4_ادابت_جير_اقرأ_إعداد": "lex4.adapt_gear.read_config",
    "ليكس_4_ادابت_جير_اكتيف_كويري_لينس": "lex4.adapt_gear.active_query_lens",
    "ليكس_4_ادابت_جير_التالي_جير": "lex4.adapt_gear.next_gear",
    "ليكس_4_ادابت_جير_التالي_جير_هيستيريسيس": "lex4.adapt_gear.next_gear_hysteresis",
    "ليكس_4_ادابت_جير_باتش": "lex4.adapt_gear.patch",
    "ليكس_4_ادابت_جير_ريسيت_إحصاءات": "lex4.adapt_gear.reset_stats",
    "ليكس_4_ادابت_جير_هل_ينابليد": "lex4.adapt_gear.is_enabled",
    "ليكس_4_بروكسي_بارس_موديل_الياسيس": "lex4.proxy.parse_model_aliases",
    "ليكس_4_بروكسي_بريبار_تشات_ريكويست": "lex4.proxy.prepare_chat_request",
    "ليكس_4_بروكسي_بويلد_كونتينواتيون_بيلود": "lex4.proxy.build_continuation_payload",
    "ليكس_4_بروكسي_كلاسيفي_اوتو_ليكسيكون_نمط": "lex4.proxy.classify_auto_lexicon_mode",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_سيرفير": "lex4.proxy.LexiconProxyServer",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_سيرفير_إحصاءات_سنابشوت": "lex4.proxy.LexiconProxyServer.stats_snapshot",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_سيرفير_ريكورد_نمط": "lex4.proxy.LexiconProxyServer.record_mode",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير": "lex4.proxy.LexiconProxyHandler",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_دو_GET": "lex4.proxy.LexiconProxyHandler.do_GET",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_دو_HEAD": "lex4.proxy.LexiconProxyHandler.do_HEAD",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_دو_PATCH": "lex4.proxy.LexiconProxyHandler.do_PATCH",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_دو_POST": "lex4.proxy.LexiconProxyHandler.do_POST",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_دو_PUT": "lex4.proxy.LexiconProxyHandler.do_PUT",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_دو_احذف": "lex4.proxy.LexiconProxyHandler.do_DELETE",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_دو_خيارات": "lex4.proxy.LexiconProxyHandler.do_OPTIONS",
    "ليكس_4_بروكسي_ليكسيكون_بروكسي_هاندلير_سجل_ميساج": "lex4.proxy.LexiconProxyHandler.log_message",
    "ليكس_4_بروكسي_ميب_اوجمينت_موديلس": "lex4.proxy.maybe_augment_models",
    "ليكس_4_بروكسي_ميب_ينجيكت_ديفاولتس": "lex4.proxy.maybe_inject_defaults",
    "ليكس_4_بروكسي_مين": "lex4.proxy.main",
    "ليكس_4_بروكسي_نورماليز_ليكسيكون_نمط": "lex4.proxy.normalize_lexicon_mode",
    "ليكس_4_بروكسي_يستيمات_ثينكينج_توكينس": "lex4.proxy.estimate_thinking_tokens",
    "ليكس_4_بريسيتس_بريسيت": "lex4.presets.Preset",
    "ليكس_4_بريسيتس_ريسولف_بريسيت": "lex4.presets.resolve_preset",
    "ليكس_4_بريسيتس_كومبوت_كف_جيب_فور_كونتيكست": "lex4.presets.compute_kv_gib_for_context",
    "ليكس_4_كلي_بويلد_بارسير": "lex4.cli.build_parser",
    "ليكس_4_كلي_بويلد_دوكير_شغّل_كمد": "lex4.cli.build_docker_run_cmd",
    "ليكس_4_كلي_كمد_بريسيتس": "lex4.cli.cmd_presets",
    "ليكس_4_كلي_كمد_بول": "lex4.cli.cmd_pull",
    "ليكس_4_كلي_كمد_بينتش": "lex4.cli.cmd_bench",
    "ليكس_4_كلي_كمد_تشات": "lex4.cli.cmd_chat",
    "ليكس_4_كلي_كمد_دوكتور": "lex4.cli.cmd_doctor",
    "ليكس_4_كلي_كمد_دون": "lex4.cli.cmd_down",
    "ليكس_4_كلي_كمد_ستاتوس": "lex4.cli.cmd_status",
    "ليكس_4_كلي_كمد_لوجس": "lex4.cli.cmd_logs",
    "ليكس_4_كلي_كمد_وب": "lex4.cli.cmd_up",
    "ليكس_4_كلي_كمد_ينكود": "lex4.cli.cmd_encode",
    "ليكس_4_كلي_مين": "lex4.cli.main",
    "ليكس_4_ينجين_باجير_V_4_تير_سلوت_الوكاتور": "lex4.engine.pager.V4TierSlotAllocator",
    "ليكس_4_ينجين_باجير_V_4_تير_سلوت_الوكاتور_أدنى_يفيكتابل_سكور": "lex4.engine.pager.V4TierSlotAllocator.min_evictable_score",
    "ليكس_4_ينجين_باجير_V_4_تير_سلوت_الوكاتور_الوكات_فور": "lex4.engine.pager.V4TierSlotAllocator.allocate_for",
    "ليكس_4_ينجين_باجير_V_4_تير_سلوت_الوكاتور_تاوتش": "lex4.engine.pager.V4TierSlotAllocator.touch",
    "ليكس_4_ينجين_باجير_V_4_تير_سلوت_الوكاتور_ديكي_اند_أضف_ماس": "lex4.engine.pager.V4TierSlotAllocator.decay_and_add_mass",
    "ليكس_4_ينجين_باجير_V_4_تير_سلوت_الوكاتور_هل_ريسيدينت": "lex4.engine.pager.V4TierSlotAllocator.is_resident",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير": "lex4.engine.pager.V4GlobalPager",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_إحصاءات": "lex4.engine.pager.V4GlobalPager.stats",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_إيقاف": "lex4.engine.pager.V4GlobalPager.stop",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_بدء": "lex4.engine.pager.V4GlobalPager.start",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_بوست_ستيب_هارفيست": "lex4.engine.pager.V4GlobalPager.post_step_harvest",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_ريجيستير_لير": "lex4.engine.pager.V4GlobalPager.register_layer",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_ضبط_ستيب_نمط": "lex4.engine.pager.V4GlobalPager.set_step_mode",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_فيناليز_علم_بوفيرس": "lex4.engine.pager.V4GlobalPager.finalize_flag_buffers",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_كوميت_ريدي_عند_تدفق_0": "lex4.engine.pager.V4GlobalPager.commit_ready_on_stream0",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_كوميت_ريدي_قبل_جراف": "lex4.engine.pager.V4GlobalPager.commit_ready_before_graph",
    "ليكس_4_ينجين_باجير_V_4_جلوبال_باجير_ميب_اكتب_إحصاءات_ملف": "lex4.engine.pager.V4GlobalPager.maybe_write_stats_file",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير": "lex4.engine.pager.V4LayerPager",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_أغلق": "lex4.engine.pager.V4LayerPager.close",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_اتاتش_لير": "lex4.engine.pager.V4LayerPager.attach_layer",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_استهلك_يكساكت_ديكود_ريدي": "lex4.engine.pager.V4LayerPager.consume_exact_decode_ready",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_بريبار_بريفيل_ادابتيف": "lex4.engine.pager.V4LayerPager.prepare_prefill_adaptive",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_بريبار_ديكود_يكساكت": "lex4.engine.pager.V4LayerPager.prepare_decode_exact",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_بريد_يكسبيرت_ينتو": "lex4.engine.pager.V4LayerPager.pread_expert_into",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_بريد_يكسبيرت_ينتو_بوف": "lex4.engine.pager.V4LayerPager.pread_expert_into_buf",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_بلان_بريفيل_وافيس": "lex4.engine.pager.V4LayerPager.plan_prefill_waves",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_حمّل_واف_تزامن": "lex4.engine.pager.V4LayerPager.load_wave_sync",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_ستيب_نمط": "lex4.engine.pager.V4LayerPager.step_mode",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_كوميت_يكسبيرت_فروم_بينيد": "lex4.engine.pager.V4LayerPager.commit_expert_from_pinned",
    "ليكس_4_ينجين_باجير_V_4_لير_باجير_هل_يكساكت_ستيب": "lex4.engine.pager.V4LayerPager.is_exact_step",
    "ليكس_4_ينجين_باجير_حمّل_رتاق_بين_يكسبيرتس": "lex4.engine.pager.load_rtaq_pin_experts",
    "ليكس_4_ينجين_باجير_حمّل_يكسبيرت_بريوريتي": "lex4.engine.pager.load_expert_priority",
    "ليكس_4_ينجين_باجير_حمّل_يكسبيرت_بريوريتي_اند_سكوريس": "lex4.engine.pager.load_expert_priority_and_scores",
    "ليكس_4_ينجين_باجير_ريراوت_إلى_ريسيدينت": "lex4.engine.pager.reroute_to_resident",
    "ليكس_4_ينجين_باجير_فوسيد_راوت_ريسيدينت_كودا": "lex4.engine.pager.fused_route_resident_cuda",
    "ليكس_4_ينجين_باجير_كومبوت_جلوبال_لير_بودجيتس": "lex4.engine.pager.compute_global_layer_budgets",
    "ليكس_4_ينجين_باجير_كومبوت_لير_ذاكرة_مؤقتة_بلان": "lex4.engine.pager.compute_layer_cache_plan",
    "ليكس_4_ينجين_باجير_كومبين_ليكسيكون_موديس": "lex4.engine.pager.combine_lexicon_modes",
    "ليكس_4_ينجين_باجير_نورماليز_ليكسيكون_نمط": "lex4.engine.pager.normalize_lexicon_mode",
    "ليكس_4_ينجين_بلاكويل_ما_ف_42_تريليس_ما_مجمّع_موي": "lex4.engine.blackwell_mma.v42_trellis_mma_grouped_moe",
    "ليكس_4_ينجين_بلاكويل_ما_ف_4_ما_ضرب_مصفوفات": "lex4.engine.blackwell_mma.v4_mma_matmul",
    "ليكس_4_ينجين_بلاكويل_ما_ف_4_ما_مجمّع_موي": "lex4.engine.blackwell_mma.v4_mma_grouped_moe",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير": "lex4.engine.think_ctrl.ThinkController",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_ابلي_لوجيتس_ينبلاك": "lex4.engine.think_ctrl.ThinkController.apply_logits_inplace",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_ريجيستير_راوتيرس": "lex4.engine.think_ctrl.ThinkController.register_routers",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_ضبط_راوتير_ستيريد": "lex4.engine.think_ctrl.ThinkController.set_router_steered",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_عند_أضف_ريكويست": "lex4.engine.think_ctrl.ThinkController.on_add_request",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_عند_احذف_ريكويست": "lex4.engine.think_ctrl.ThinkController.on_remove_request",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_عند_سامبليد_توكينس": "lex4.engine.think_ctrl.ThinkController.on_sampled_tokens",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_عند_قبل_يكسيكوت_موديل": "lex4.engine.think_ctrl.ThinkController.on_before_execute_model",
    "ليكس_4_ينجين_ثينك_كترل_ثينك_كونترولير_ميب_ريلود_إعداد": "lex4.engine.think_ctrl.ThinkController.maybe_reload_config",
    "ليكس_4_ينجين_ثينك_كترل_جلب_كونترولير": "lex4.engine.think_ctrl.get_controller",
    "ليكس_4_ينجين_ثينك_كترل_ينستال_هوكس": "lex4.engine.think_ctrl.install_hooks",
    "ليكس_4_ينجين_رونتيم_حمّل_ليكس_4_مانيفيست": "lex4.engine.runtime.load_lex4_manifest",
    "ليكس_4_ينجين_رونتيم_ريليس_بينيد_ستاجينج": "lex4.engine.runtime.release_pinned_staging",
    "ليكس_4_ينجين_رونتيم_ليكسيكون_V_4_مو_E_لير": "lex4.engine.runtime.LexiconV4MoELayer",
    "ليكس_4_ينجين_رونتيم_ليكسيكون_V_4_مو_E_لير_فروم_ملف": "lex4.engine.runtime.LexiconV4MoELayer.from_file",
    "ليكس_4_ينجين_رونتيم_ليكسيكون_V_4_مو_E_لير_فوروارد": "lex4.engine.runtime.LexiconV4MoELayer.forward",
    "ليكس_4_ينجين_رونتيم_ليكسيكون_V_4_وركسباك": "lex4.engine.runtime.LexiconV4Workspace",
    "ليكس_4_ينجين_رونتيم_ليكسيكون_V_4_وركسباك_ينسور_كاباسيتي": "lex4.engine.runtime.LexiconV4Workspace.ensure_capacity",
    "ليكس_4_ينجين_فلم_بلوجين_ريجيستير": "lex4.engine.vllm_plugin.register",
    "ليكس_4_ينجين_فورمات_V_4_لير_ملف": "lex4.engine.format.V4LayerFile",
    "ليكس_4_ينجين_فورمات_V_4_لير_ملف_أغلق": "lex4.engine.format.V4LayerFile.close",
    "ليكس_4_ينجين_فورمات_V_4_لير_ملف_اقرأ_سيجنس": "lex4.engine.format.V4LayerFile.read_signs",
    "ليكس_4_ينجين_فورمات_V_4_لير_ملف_اقرأ_كوديبوك": "lex4.engine.format.V4LayerFile.read_codebook",
    "ليكس_4_ينجين_فورمات_V_4_لير_ملف_اقرأ_يكسبيرت_راو": "lex4.engine.format.V4LayerFile.read_expert_raw",
    "ليكس_4_ينجين_فورمات_اكتب_ف_4_لير": "lex4.engine.format.write_v4_layer",
    "ليكس_4_ينجين_فورمات_اليجن_وب": "lex4.engine.format.align_up",
    "ليكس_4_ينجين_فورمات_ديسيرياليز_ماتريكس_بيلود": "lex4.engine.format.deserialize_matrix_payload",
    "ليكس_4_ينجين_فورمات_سيرياليز_ماتريكس_بيلود": "lex4.engine.format.serialize_matrix_payload",
    "ليكس_4_ينجين_فورمات_لير_هيدير": "lex4.engine.format.LayerHeader",
    "ليكس_4_ينجين_فورمات_لير_هيدير_إلى_قاموس": "lex4.engine.format.LayerHeader.to_dict",
    "ليكس_4_ينجين_فورمات_لير_هيدير_فروم_قاموس": "lex4.engine.format.LayerHeader.from_dict",
    "ليكس_4_ينجين_فورمات_ماتريكس_بيلود_بايتات": "lex4.engine.format.matrix_payload_bytes",
    "ليكس_4_ينجين_فورمات_يكسبيرت_بيلود_بايتات": "lex4.engine.format.expert_payload_bytes",
    "ليكس_4_ينجين_كوديبوكس_E_8_فورونوي_كوديك": "lex4.engine.codebooks.E8VoronoiCodec",
    "ليكس_4_ينجين_كوديبوكس_E_8_فورونوي_كوديك_ينكود_ديكود": "lex4.engine.codebooks.E8VoronoiCodec.encode_decode",
    "ليكس_4_ينجين_كوديبوكس_بريكومبوت_لدلق_L": "lex4.engine.codebooks.precompute_ldlq_L",
    "ليكس_4_ينجين_كوديبوكس_بويلد_تريليس_ل_14_لوت": "lex4.engine.codebooks.build_trellis_l14_lut",
    "ليكس_4_ينجين_كوديبوكس_ترين_سيم_كوديبوك": "lex4.engine.codebooks.train_sym_codebook",
    "ليكس_4_ينجين_كوديبوكس_جلب_فيتيربي_ل_14_يكست": "lex4.engine.codebooks.get_viterbi_l14_ext",
    "ليكس_4_ينجين_كوديبوكس_ريفيت_ج_128_سكاليس": "lex4.engine.codebooks.refit_g128_scales",
    "ليكس_4_ينجين_كوديبوكس_سيم_VQ_كوديك": "lex4.engine.codebooks.SymVQCodec",
    "ليكس_4_ينجين_كوديبوكس_سيم_VQ_كوديك_ينكود_ديكود": "lex4.engine.codebooks.SymVQCodec.encode_decode",
    "ليكس_4_ينجين_كوديبوكس_سيم_VQ_كوديك_ينكود_ديكود_فول": "lex4.engine.codebooks.SymVQCodec.encode_decode_full",
    "ليكس_4_ينجين_كوديبوكس_كوانتيز_ي_8_نيريست": "lex4.engine.codebooks.quantize_e8_nearest",
    "ليكس_4_ينجين_كوديبوكس_لدلق_كوانتيز_تريليس_ل_14": "lex4.engine.codebooks.ldlq_quantize_trellis_l14",
    "ليكس_4_ينجين_كوديبوكس_لدلق_كوانتيز_ماتريكس": "lex4.engine.codebooks.ldlq_quantize_matrix",
    "ليكس_4_ينجين_كوديبوكس_ماك_هادامارد_128": "lex4.engine.codebooks.make_hadamard_128",
    "ليكس_4_ينجين_كوديبوكس_ونباك_تريليس_ل_14_سو_ريف": "lex4.engine.codebooks.unpack_trellis_l14_soa_ref",
    "ليكس_4_ينجين_كيرنيلس_باك_سيم_2_د_8": "lex4.engine.kernels.pack_sym2d_8",
    "ليكس_4_ينجين_كيرنيلس_باك_سيم_4_د_10": "lex4.engine.kernels.pack_sym4d_10",
    "ليكس_4_ينجين_كيرنيلس_باك_سيم_4_د_12": "lex4.engine.kernels.pack_sym4d_12",
    "ليكس_4_ينجين_كيرنيلس_باك_سيم_4_د_14": "lex4.engine.kernels.pack_sym4d_14",
    "ليكس_4_ينجين_كيرنيلس_باك_سيم_8_د_16": "lex4.engine.kernels.pack_sym8d_16",
    "ليكس_4_ينجين_كيرنيلس_رهت_128_كوانت_فب_8_بلوك_128": "lex4.engine.kernels.rht128_quant_fp8_block128",
    "ليكس_4_ينجين_كيرنيلس_رهت_128_كوانت_فب_8_بير_رو": "lex4.engine.kernels.rht128_quant_fp8_per_row",
    "ليكس_4_ينجين_كيرنيلس_ريفيرينك_ديكوانت_سيم_2_د_8": "lex4.engine.kernels.reference_dequant_sym2d_8",
    "ليكس_4_ينجين_كيرنيلس_ريفيرينك_ديكوانت_سيم_4_د_10": "lex4.engine.kernels.reference_dequant_sym4d_10",
    "ليكس_4_ينجين_كيرنيلس_ريفيرينك_ديكوانت_سيم_4_د_12": "lex4.engine.kernels.reference_dequant_sym4d_12",
    "ليكس_4_ينجين_كيرنيلس_ريفيرينك_ديكوانت_سيم_4_د_14": "lex4.engine.kernels.reference_dequant_sym4d_14",
    "ليكس_4_ينجين_كيرنيلس_ريفيرينك_ديكوانت_سيم_8_د_16": "lex4.engine.kernels.reference_dequant_sym8d_16",
    "ليكس_4_ينجين_كيرنيلس_سويجلو_رهت_128_بف_16": "lex4.engine.kernels.swiglu_rht128_bf16",
    "ليكس_4_ينجين_كيرنيلس_سويجلو_رهت_128_كوانت_فب_8_بلوك_128": "lex4.engine.kernels.swiglu_rht128_quant_fp8_block128",
    "ليكس_4_ينجين_كيرنيلس_سويجلو_رهت_128_كوانت_فب_8_بير_رو": "lex4.engine.kernels.swiglu_rht128_quant_fp8_per_row",
    "ليكس_4_ينجين_كيرنيلس_سيم_4_د_10_فب_8_ضرب_مصفوفات": "lex4.engine.kernels.sym4d10_fp8_matmul",
    "ليكس_4_ينجين_كيرنيلس_سيم_4_د_12_فب_8_ضرب_مصفوفات": "lex4.engine.kernels.sym4d12_fp8_matmul",
    "ليكس_4_ينجين_كيرنيلس_سيم_8_د_16_فب_8_ضرب_مصفوفات": "lex4.engine.kernels.sym8d16_fp8_matmul",
    "ليكس_4_ينجين_كيرنيلس_كوانتيز_اكتيفاتيونس_فب_8_بلوك_128": "lex4.engine.kernels.quantize_activations_fp8_block128",
    "ليكس_4_ينجين_كيرنيلس_كوانتيز_اكتيفاتيونس_فب_8_بير_رو": "lex4.engine.kernels.quantize_activations_fp8_per_row",
    "ليكس_4_ينجين_كيرنيلس_كوديبوك_إلى_فب_8_و_8": "lex4.engine.kernels.codebook_to_fp8_u8",
    "ليكس_4_ينجين_كيرنيلس_كوديبوك_و_8_إلى_باكيد": "lex4.engine.kernels.codebook_u8_to_packed",
    "ليكس_4_ينجين_ينكودير_ابلي_رهت_128": "lex4.engine.encoder.apply_rht128",
    "ليكس_4_ينجين_ينكودير_بارس_كابتور_ديرس": "lex4.engine.encoder.parse_capture_dirs",
    "ليكس_4_ينجين_ينكودير_بارس_موي_موديل_سبيك": "lex4.engine.encoder.parse_moe_model_spec",
    "ليكس_4_ينجين_ينكودير_باك_تير_بلانيس": "lex4.engine.encoder.pack_tier_planes",
    "ليكس_4_ينجين_ينكودير_بويلد_كل_كوديكس": "lex4.engine.encoder.build_all_codecs",
    "ليكس_4_ينجين_ينكودير_جمّع_توكينس_حسب_يكسبيرت": "lex4.engine.encoder.group_tokens_by_expert",
    "ليكس_4_ينجين_ينكودير_حمّل_كابتوريد_توكينس": "lex4.engine.encoder.load_captured_tokens",
    "ليكس_4_ينجين_ينكودير_ديكوانت_فب_8_بلوك_128": "lex4.engine.encoder.dequant_fp8_block128",
    "ليكس_4_ينجين_ينكودير_راوت_توكينس": "lex4.engine.encoder.route_tokens",
    "ليكس_4_ينجين_ينكودير_سكال_وفيرهيد_بو": "lex4.engine.encoder.scale_overhead_bpw",
    "ليكس_4_ينجين_ينكودير_سولف_جلوبال_رد_الوكاتيون": "lex4.engine.encoder.solve_global_rd_allocation",
    "ليكس_4_ينجين_ينكودير_شغّل_ستاج_1_سينسيتيفيتي": "lex4.engine.encoder.run_stage1_sensitivity",
    "ليكس_4_ينجين_ينكودير_شغّل_ستاج_2_ينكود": "lex4.engine.encoder.run_stage2_encode",
    "ليكس_4_ينجين_ينكودير_كومبوت_يكسبيرت_هيسيانس_مولتيدومين": "lex4.engine.encoder.compute_expert_hessians_multidomain",
    "ليكس_4_ينجين_ينكودير_ماك_لير_سيجنس": "lex4.engine.encoder.make_layer_signs",
    "ليكس_4_ينجين_ينكودير_مو_E_موديل_سبيك": "lex4.engine.encoder.MoEModelSpec",
    "ليكس_4_ينجين_ينكودير_ونيفيرسال_مو_E_ساورك": "lex4.engine.encoder.UniversalMoESource",
    "ليكس_4_ينجين_ينكودير_ونيفيرسال_مو_E_ساورك_حمّل_راوتير_انحياز": "lex4.engine.encoder.UniversalMoESource.load_router_bias",
    "ليكس_4_ينجين_ينكودير_ونيفيرسال_مو_E_ساورك_حمّل_لير_ويغتس": "lex4.engine.encoder.UniversalMoESource.load_layer_weights",
    "ليكس_4_ينجين_ينكودير_ينف_رهت_128": "lex4.engine.encoder.inv_rht128",
}

LEX4_CONSTS = {
    "ليكس_4_بروكسي_كلوسينج_THINK_TEXT": "lex4.proxy.CLOSING_THINK_TEXT",
    "ليكس_4_بريسيتس_GIB": "lex4.presets.GIB",
    "ليكس_4_بريسيتس_افتراضي_MODEL_REPO": "lex4.presets.DEFAULT_MODEL_REPO",
    "ليكس_4_بريسيتس_افتراضي_PORT": "lex4.presets.DEFAULT_PORT",
    "ليكس_4_بريسيتس_افتراضي_درافتير_REPO": "lex4.presets.DEFAULT_DRAFTER_REPO",
    "ليكس_4_بريسيتس_افتراضي_دوكير_IMAGE": "lex4.presets.DEFAULT_DOCKER_IMAGE",
    "ليكس_4_بريسيتس_افتراضي_سيرفيد_NAME": "lex4.presets.DEFAULT_SERVED_NAME",
    "ليكس_4_بريسيتس_افتراضي_ينتيرنال_VLLM_PORT": "lex4.presets.DEFAULT_INTERNAL_VLLM_PORT",
    "ليكس_4_كلي_WEBUI_IMAGE": "lex4.cli.WEBUI_IMAGE",
    "ليكس_4_كلي_WEBUI_كونتينير_NAME": "lex4.cli.WEBUI_CONTAINER_NAME",
    "ليكس_4_كلي_افتراضي_MODEL_REPO": "lex4.cli.DEFAULT_MODEL_REPO",
    "ليكس_4_كلي_افتراضي_PORT": "lex4.cli.DEFAULT_PORT",
    "ليكس_4_كلي_افتراضي_درافتير_REPO": "lex4.cli.DEFAULT_DRAFTER_REPO",
    "ليكس_4_كلي_افتراضي_دوكير_IMAGE": "lex4.cli.DEFAULT_DOCKER_IMAGE",
    "ليكس_4_كلي_افتراضي_سيرفيد_NAME": "lex4.cli.DEFAULT_SERVED_NAME",
    "ليكس_4_كلي_افتراضي_ينتيرنال_VLLM_PORT": "lex4.cli.DEFAULT_INTERNAL_VLLM_PORT",
    "ليكس_4_كلي_كونتينير_NAME": "lex4.cli.CONTAINER_NAME",
    "ليكس_4_ينجين_MAGIC": "lex4.engine.MAGIC",
    "ليكس_4_ينجين_ثينك_كترل_افتراضي_THINK_CLOSE_ID": "lex4.engine.think_ctrl.DEFAULT_THINK_CLOSE_ID",
    "ليكس_4_ينجين_ثينك_كترل_افتراضي_THINK_OPEN_ID": "lex4.engine.think_ctrl.DEFAULT_THINK_OPEN_ID",
    "ليكس_4_ينجين_فورمات_BLOCK_ALIGN": "lex4.engine.format.BLOCK_ALIGN",
    "ليكس_4_ينجين_فورمات_MAGIC": "lex4.engine.format.MAGIC",
    "ليكس_4_ينجين_فورمات_فيرسيون": "lex4.engine.format.VERSION",
    "ليكس_4_ينجين_فورمات_فيرسيون_تريليس": "lex4.engine.format.VERSION_TRELLIS",
    "ليكس_4_ينجين_كوديبوكس_تريليس_L14_ADD": "lex4.engine.codebooks.TRELLIS_L14_ADD",
    "ليكس_4_ينجين_كوديبوكس_تريليس_L14_MULT": "lex4.engine.codebooks.TRELLIS_L14_MULT",
}

IMPORT_MODULES = ['lex4', 'lex4.adapt_gear', 'lex4.cli', 'lex4.engine', 'lex4.engine.blackwell_mma', 'lex4.engine.codebooks', 'lex4.engine.encoder', 'lex4.engine.format', 'lex4.engine.kernels', 'lex4.engine.pager', 'lex4.engine.runtime', 'lex4.engine.think_ctrl', 'lex4.engine.vllm_plugin', 'lex4.presets', 'lex4.proxy']
IMPORT_CHECK = r"(?<![\w.])(?:lex4)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LEX4_HELP = [
    "# lex4 - مكتبة lex4 للغة APL",
]

_LEX4_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lex4_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LEX4_CONSTS:
        return LEX4_CONSTS[word]
    if word in LEX4_FUNCS:
        return LEX4_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LEX4_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LEX4_TOKEN.sub(_lex4_replace, text)
