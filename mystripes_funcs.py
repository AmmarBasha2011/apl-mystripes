"""مولّد تلقائياً — مكتبة mystripes لـ APL.

مكتبة mystripes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mystripes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYSTRIPES_FUNCS = {
    "ميستريبيس_ابي_بلوت_ستريبيس": "mystripes.api.plot_stripes",
    "ميستريبيس_ابي_بويلد_بيريود_ينديكاتور_سبيكس": "mystripes.api.build_period_indicator_specs",
    "ميستريبيس_ابي_بويلد_ستريب_بيانات": "mystripes.api.build_stripe_data",
    "ميستريبيس_بروسيسينج_اجريجات_ديلي_سيريس_إلى_ستريبيس": "mystripes.processing.aggregate_daily_series_to_stripes",
    "ميستريبيس_بروسيسينج_بويلد_بيريود_ريبورت_تابليس": "mystripes.processing.build_period_report_tables",
    "ميستريبيس_بروسيسينج_بويلد_بيريودس_فروم_ينتريس": "mystripes.processing.build_periods_from_entries",
    "ميستريبيس_بروسيسينج_بويلد_ميرجيد_ديلي_سيريس": "mystripes.processing.build_merged_daily_series",
    "ميستريبيس_بروسيسينج_جديد_انومالي": "mystripes.processing.new_anomaly",
    "ميستريبيس_بروسيسينج_جديد_باسيلين": "mystripes.processing.new_baseline",
    "ميستريبيس_بروسيسينج_جديد_ميرج": "mystripes.processing.new_merge",
    "ميستريبيس_بروسيسينج_جديد_يرلي": "mystripes.processing.new_yearly",
    "ميستريبيس_بلوتينج_ريندير_ستريبيس_فيجور": "mystripes.plotting.render_stripes_figure",
    "ميستريبيس_بلوتينج_يكسبورت_فيجور_بايتات": "mystripes.plotting.export_figure_bytes",
    "ميستريبيس_توكر_TWCR_دونلود_ورك": "mystripes.twcr.TWCRDownloadWork",
    "ميستريبيس_توكر_بلان_توكر_دونلودس": "mystripes.twcr.plan_twcr_downloads",
    "ميستريبيس_توكر_فيتش_توكر_تيمبيراتور_سيريس": "mystripes.twcr.fetch_twcr_temperature_series",
    "ميستريبيس_توكر_فيتش_سافيد_توكر_تيمبيراتور_سيريس": "mystripes.twcr.fetch_saved_twcr_temperature_series",
    "ميستريبيس_توكر_ينسور_توكر_جريد_نافذة_مخزّن": "mystripes.twcr.ensure_twcr_grid_window_cached",
    "ميستريبيس_جيستيمب_بارس_جلوبال_متوسط_يستيماتيس": "mystripes.gistemp.parse_global_mean_estimates",
    "ميستريبيس_جيستيمب_حمّل_جلوبال_متوسط_يستيماتيس": "mystripes.gistemp.load_global_mean_estimates",
    "ميستريبيس_جيستيمب_فيتش_جلوبال_متوسط_يستيماتيس": "mystripes.gistemp.fetch_global_mean_estimates",
    "ميستريبيس_جيستيمب_متوسط_جلوبال_وارمينج_فور_بيريود": "mystripes.gistemp.average_global_warming_for_period",
    "ميستريبيس_جيوكودينج_سيرتش_بلاسيس": "mystripes.geocoding.search_places",
    "ميستريبيس_ريفريش_لاتيست_بيانات_نهاية_ثات_كان_تشانج_ستريبيس": "mystripes.refresh.latest_data_end_that_can_change_stripes",
    "ميستريبيس_ستوريلين_كوكي_كومبونينت_تزامن_ستوريلين_كوكي_ستور": "mystripes.storyline_cookie_component.sync_storyline_cookie_store",
    "ميستريبيس_ستوريلينيس_احذف_لوكال_ستوريلين": "mystripes.storylines.remove_local_storyline",
    "ميستريبيس_ستوريلينيس_بويلد_كوكي_تزامن_هتمل": "mystripes.storylines.build_cookie_sync_html",
    "ميستريبيس_ستوريلينيس_حمّل_كوكي_ستوريلينيس": "mystripes.storylines.load_cookie_storylines",
    "ميستريبيس_ستوريلينيس_حمّل_لوكال_ستوريلينيس": "mystripes.storylines.load_local_storylines",
    "ميستريبيس_ستوريلينيس_ديكود_ستوريلين_كوكي_قيمة": "mystripes.storylines.decode_storyline_cookie_value",
    "ميستريبيس_ستوريلينيس_ساف_لوكال_ستوريلين": "mystripes.storylines.save_local_storyline",
    "ميستريبيس_ستوريلينيس_ستوريلين_ستوراج_باكيند_فروم_هوست": "mystripes.storylines.storyline_storage_backend_from_host",
    "ميستريبيس_ستوريلينيس_ستوريلين_كوكي_اسم": "mystripes.storylines.storyline_cookie_name",
    "ميستريبيس_ستوريلينيس_سيرياليز_ستوريلين_بيلود": "mystripes.storylines.serialize_storyline_payload",
    "ميستريبيس_ستوريلينيس_نورماليز_ستوريلين_اسم": "mystripes.storylines.normalize_storyline_name",
    "ميستريبيس_ستوريلينيس_نورماليز_ستوريلين_بيلود": "mystripes.storylines.normalize_storyline_payload",
    "ميستريبيس_ستوريلينيس_ينكود_ستوريلين_كوكي_قيمة": "mystripes.storylines.encode_storyline_cookie_value",
    "ميستريبيس_كدس_CDS_ريكويست_خطأ": "mystripes.cds.CDSRequestError",
    "ميستريبيس_كدس_CDS_كريدينتيالس_ميسينج_خطأ": "mystripes.cds.CDSCredentialsMissingError",
    "ميستريبيس_كدس_CDS_مونثلي_داتاسيت": "mystripes.cds.CDSMonthlyDataset",
    "ميستريبيس_كدس_امسح_لوكال_كدس_إعداد": "mystripes.cds.clear_local_cds_config",
    "ميستريبيس_كدس_بارس_تيمبيراتور_ملف": "mystripes.cds.parse_temperature_file",
    "ميستريبيس_كدس_بارس_تيمبيراتور_نيتكدف_جريد": "mystripes.cds.parse_temperature_netcdf_grid",
    "ميستريبيس_كدس_جلب_داتاسيت_نافذة": "mystripes.cds.get_dataset_window",
    "ميستريبيس_كدس_حمّل_لوكال_كدس_إعداد": "mystripes.cds.load_local_cds_config",
    "ميستريبيس_كدس_ذاكرة_مؤقتة_مسار_قفل": "mystripes.cds.cache_path_lock",
    "ميستريبيس_كدس_ريسولف_كدس_إعداد": "mystripes.cds.resolve_cds_config",
    "ميستريبيس_كدس_ساف_لوكال_كدس_إعداد": "mystripes.cds.save_local_cds_config",
    "ميستريبيس_كدس_فيتش_بوينت_تيمبيراتور_سيريس": "mystripes.cds.fetch_point_temperature_series",
    "ميستريبيس_كدس_فيتش_تيمبيراتور_جريد_فرام": "mystripes.cds.fetch_temperature_grid_frame",
    "ميستريبيس_كدس_فيتش_سافيد_تيمبيراتور_سيريس": "mystripes.cds.fetch_saved_temperature_series",
    "ميستريبيس_كليمات_ستاك_بريفليغت_دونلود_ميساج": "mystripes.climate_stack.preflight_download_message",
    "ميستريبيس_كليمات_ستاك_بويلد_كليمات_باتش_بلان": "mystripes.climate_stack.build_climate_batch_plan",
    "ميستريبيس_كليمات_ستاك_بويلد_كليمات_ساورك_سليسيس": "mystripes.climate_stack.build_climate_source_slices",
    "ميستريبيس_كليمات_ستاك_بويلد_لوكاتيون_كليمات_ريكويستس": "mystripes.climate_stack.build_location_climate_requests",
    "ميستريبيس_كليمات_ستاك_جلب_كليمات_داتاسيت_نافذة": "mystripes.climate_stack.get_climate_dataset_window",
    "ميستريبيس_كليمات_ستاك_شاريد_كليمات_تاسك": "mystripes.climate_stack.SharedClimateTask",
    "ميستريبيس_كليمات_ستاك_فيتش_سافيد_كليمات_سيريس": "mystripes.climate_stack.fetch_saved_climate_series",
    "ميستريبيس_كليمات_ستاك_فيتش_سافيد_كليمات_سيريس_باتش": "mystripes.climate_stack.fetch_saved_climate_series_batch",
    "ميستريبيس_كليمات_ستاك_كليمات_باتش_بلان": "mystripes.climate_stack.ClimateBatchPlan",
    "ميستريبيس_كليمات_ستاك_كليمات_دونلود_يستيمات": "mystripes.climate_stack.ClimateDownloadEstimate",
    "ميستريبيس_كليمات_ستاك_كليمات_ساورك_شريحة": "mystripes.climate_stack.ClimateSourceSlice",
    "ميستريبيس_كليمات_ستاك_كليمات_ستاك_نوت": "mystripes.climate_stack.climate_stack_note",
    "ميستريبيس_كليمات_ستاك_لوكاتيون_كليمات_ريكويست": "mystripes.climate_stack.LocationClimateRequest",
    "ميستريبيس_كليمات_ستاك_يستيمات_كليمات_دونلودس": "mystripes.climate_stack.estimate_climate_downloads",
    "ميستريبيس_كوكي_كونسينت_بويلد_كوكي_كونسينت_بيلود": "mystripes.cookie_consent.build_cookie_consent_payload",
    "ميستريبيس_كوكي_كونسينت_ديكود_كوكي_كونسينت_قيمة": "mystripes.cookie_consent.decode_cookie_consent_value",
    "ميستريبيس_كوكي_كونسينت_كوكي_كونسينت_تشويك": "mystripes.cookie_consent.cookie_consent_choice",
    "ميستريبيس_كوكي_كونسينت_نورماليز_كوكي_كونسينت_بيلود": "mystripes.cookie_consent.normalize_cookie_consent_payload",
    "ميستريبيس_كوكي_كونسينت_نورماليز_كوكي_كونسينت_تشويك": "mystripes.cookie_consent.normalize_cookie_consent_choice",
    "ميستريبيس_كوكي_كونسينت_وبتيونال_كوكي_كونسينت_جرانتيد": "mystripes.cookie_consent.optional_cookie_consent_granted",
    "ميستريبيس_كوكي_كونسينت_ينكود_كوكي_كونسينت_قيمة": "mystripes.cookie_consent.encode_cookie_consent_value",
    "ميستريبيس_موديلس_CDS_إعداد": "mystripes.models.CDSConfig",
    "ميستريبيس_موديلس_جيوكودينج_نتيجة": "mystripes.models.GeocodingResult",
    "ميستريبيس_موديلس_داتاسيت_نافذة": "mystripes.models.DatasetWindow",
    "ميستريبيس_موديلس_ليف_بيريود": "mystripes.models.LifePeriod",
    "ميستريبيس_نوتيسيس_كوبيرنيكوس_كريديت_نوتيك": "mystripes.notices.copernicus_credit_notice",
}

MYSTRIPES_CONSTS = {
    "ميستريبيس_توكر_TWCR_GRID_STEP_ديجريس": "mystripes.twcr.TWCR_GRID_STEP_DEGREES",
    "ميستريبيس_توكر_TWCR_NCSS_URL": "mystripes.twcr.TWCR_NCSS_URL",
    "ميستريبيس_توكر_TWCR_داتاسيت_URL": "mystripes.twcr.TWCR_DATASET_URL",
    "ميستريبيس_توكر_TWCR_ديسبلي_NAME": "mystripes.twcr.TWCR_DISPLAY_NAME",
    "ميستريبيس_توكر_TWCR_ساورك_ID": "mystripes.twcr.TWCR_SOURCE_ID",
    "ميستريبيس_جيستيمب_NASA_جيستيمب_جلوبال_MEAN_URL": "mystripes.gistemp.NASA_GISTEMP_GLOBAL_MEAN_URL",
    "ميستريبيس_جيوكودينج_افتراضي_USER_AGENT": "mystripes.geocoding.DEFAULT_USER_AGENT",
    "ميستريبيس_جيوكودينج_جيوبيفي_سيرتش_URL": "mystripes.geocoding.GEOAPIFY_SEARCH_URL",
    "ميستريبيس_جيوكودينج_نوميناتيم_سيرتش_URL": "mystripes.geocoding.NOMINATIM_SEARCH_URL",
    "ميستريبيس_ستوريلينيس_ستوريلين_كوكي_MAX_AGE_ثوانٍ": "mystripes.storylines.STORYLINE_COOKIE_MAX_AGE_SECONDS",
    "ميستريبيس_ستوريلينيس_ستوريلين_كوكي_MAX_VALUE_طول": "mystripes.storylines.STORYLINE_COOKIE_MAX_VALUE_LENGTH",
    "ميستريبيس_ستوريلينيس_ستوريلين_كوكي_بريفيكس": "mystripes.storylines.STORYLINE_COOKIE_PREFIX",
    "ميستريبيس_كدس_GRID_STEP_ديجريس": "mystripes.cds.GRID_STEP_DEGREES",
    "ميستريبيس_كدس_افتراضي_كدسابي_URL": "mystripes.cds.DEFAULT_CDSAPI_URL",
    "ميستريبيس_كدس_داتاسيت_NAME": "mystripes.cds.DATASET_NAME",
    "ميستريبيس_كدس_داتاسيت_URL": "mystripes.cds.DATASET_URL",
    "ميستريبيس_كدس_داتاسيت_ليسينك_URL": "mystripes.cds.DATASET_LICENCE_URL",
    "ميستريبيس_كدس_كونسترينتس_URL": "mystripes.cds.CONSTRAINTS_URL",
    "ميستريبيس_كليمات_ستاك_FIRST_كومبليتيد": "mystripes.climate_stack.FIRST_COMPLETED",
    "ميستريبيس_كليمات_ستاك_TWCR_GRID_STEP_ديجريس": "mystripes.climate_stack.TWCR_GRID_STEP_DEGREES",
    "ميستريبيس_كليمات_ستاك_TWCR_ديسبلي_NAME": "mystripes.climate_stack.TWCR_DISPLAY_NAME",
    "ميستريبيس_كليمات_ستاك_TWCR_ساورك_ID": "mystripes.climate_stack.TWCR_SOURCE_ID",
    "ميستريبيس_كليمات_ستاك_TWCR_شاريد_BBOX_MAX_EXTRA_CELLS": "mystripes.climate_stack.TWCR_SHARED_BBOX_MAX_EXTRA_CELLS",
    "ميستريبيس_كليمات_ستاك_TWCR_شاريد_BBOX_MAX_GRID_CELLS": "mystripes.climate_stack.TWCR_SHARED_BBOX_MAX_GRID_CELLS",
    "ميستريبيس_كوكي_كونسينت_كوكي_كونسينت_MAX_AGE_ثوانٍ": "mystripes.cookie_consent.COOKIE_CONSENT_MAX_AGE_SECONDS",
    "ميستريبيس_كوكي_كونسينت_كوكي_كونسينت_فيرسيون": "mystripes.cookie_consent.COOKIE_CONSENT_VERSION",
    "ميستريبيس_كوكي_كونسينت_كوكي_كونسينت_كوكي_NAME": "mystripes.cookie_consent.COOKIE_CONSENT_COOKIE_NAME",
    "ميستريبيس_كوكي_كونسينت_وبتيونال_كونفينينك_بوربوس": "mystripes.cookie_consent.OPTIONAL_CONVENIENCE_PURPOSE",
    "ميستريبيس_نوتيسيس_ERA5_LAND_ريفيرينك_سيتاتيون": "mystripes.notices.ERA5_LAND_REFERENCE_CITATION",
    "ميستريبيس_نوتيسيس_ERA5_LAND_مونثلي_داتاسيت_DOI": "mystripes.notices.ERA5_LAND_MONTHLY_DATASET_DOI",
    "ميستريبيس_نوتيسيس_ERA5_LAND_مونثلي_داتاسيت_NAME": "mystripes.notices.ERA5_LAND_MONTHLY_DATASET_NAME",
    "ميستريبيس_نوتيسيس_ERA5_LAND_مونثلي_داتاسيت_URL": "mystripes.notices.ERA5_LAND_MONTHLY_DATASET_URL",
    "ميستريبيس_نوتيسيس_ERA5_ريفيرينك_سيتاتيون": "mystripes.notices.ERA5_REFERENCE_CITATION",
    "ميستريبيس_نوتيسيس_ERA5_مونثلي_داتاسيت_DOI": "mystripes.notices.ERA5_MONTHLY_DATASET_DOI",
    "ميستريبيس_نوتيسيس_ERA5_مونثلي_داتاسيت_NAME": "mystripes.notices.ERA5_MONTHLY_DATASET_NAME",
    "ميستريبيس_نوتيسيس_ERA5_مونثلي_داتاسيت_URL": "mystripes.notices.ERA5_MONTHLY_DATASET_URL",
    "ميستريبيس_نوتيسيس_NASA_جيستيمب_SHORT_ساورك_كريديت": "mystripes.notices.NASA_GISTEMP_SHORT_SOURCE_CREDIT",
    "ميستريبيس_نوتيسيس_NASA_جيستيمب_WEB_سيتاتيون_تيمبلات": "mystripes.notices.NASA_GISTEMP_WEB_CITATION_TEMPLATE",
    "ميستريبيس_نوتيسيس_NASA_جيستيمب_WEB_سيتاتيون_جويدانك": "mystripes.notices.NASA_GISTEMP_WEB_CITATION_GUIDANCE",
    "ميستريبيس_نوتيسيس_NASA_جيستيمب_ريفيرينك_سيتاتيون": "mystripes.notices.NASA_GISTEMP_REFERENCE_CITATION",
    "ميستريبيس_نوتيسيس_NASA_جيستيمب_ساورك_كريديت": "mystripes.notices.NASA_GISTEMP_SOURCE_CREDIT",
    "ميستريبيس_نوتيسيس_SHOW_YOUR_ستريبيس_URL": "mystripes.notices.SHOW_YOUR_STRIPES_URL",
    "ميستريبيس_نوتيسيس_SHOW_YOUR_ستريبيس_كريديت": "mystripes.notices.SHOW_YOUR_STRIPES_CREDIT",
    "ميستريبيس_نوتيسيس_TWCR_اكنوليدجيمينت_TEXT": "mystripes.notices.TWCR_ACKNOWLEDGEMENT_TEXT",
    "ميستريبيس_نوتيسيس_TWCR_ريفيرينك_سيتاتيون": "mystripes.notices.TWCR_REFERENCE_CITATION",
    "ميستريبيس_نوتيسيس_TWCR_فاونداتيونال_ريفيرينك_سيتاتيون": "mystripes.notices.TWCR_FOUNDATIONAL_REFERENCE_CITATION",
    "ميستريبيس_نوتيسيس_TWCR_مونثلي_داتاسيت_NAME": "mystripes.notices.TWCR_MONTHLY_DATASET_NAME",
    "ميستريبيس_نوتيسيس_TWCR_مونثلي_داتاسيت_URL": "mystripes.notices.TWCR_MONTHLY_DATASET_URL",
    "ميستريبيس_نوتيسيس_بروجيكت_ريبوسيتوري_URL": "mystripes.notices.PROJECT_REPOSITORY_URL",
    "ميستريبيس_نوتيسيس_بروجيكت_يسويس_URL": "mystripes.notices.PROJECT_ISSUES_URL",
    "ميستريبيس_نوتيسيس_جينيراتيد_جرافيكس_CC0_نوتيك": "mystripes.notices.GENERATED_GRAPHICS_CC0_NOTICE",
    "ميستريبيس_نوتيسيس_سوفتوار_MIT_نوتيك": "mystripes.notices.SOFTWARE_MIT_NOTICE",
    "ميستريبيس_نوتيسيس_كونتريبوتينج_GUIDE_URL": "mystripes.notices.CONTRIBUTING_GUIDE_URL",
}

IMPORT_MODULES = ['mystripes', 'mystripes.api', 'mystripes.cds', 'mystripes.climate_stack', 'mystripes.cookie_consent', 'mystripes.geocoding', 'mystripes.gistemp', 'mystripes.models', 'mystripes.notices', 'mystripes.plotting', 'mystripes.processing', 'mystripes.refresh', 'mystripes.storyline_cookie_component', 'mystripes.storylines', 'mystripes.twcr']
IMPORT_CHECK = r"(?<![\w.])(?:mystripes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYSTRIPES_HELP = [
    "# mystripes - مكتبة mystripes للغة APL",
]

_MYSTRIPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mystripes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYSTRIPES_CONSTS:
        return MYSTRIPES_CONSTS[word]
    if word in MYSTRIPES_FUNCS:
        return MYSTRIPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYSTRIPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYSTRIPES_TOKEN.sub(_mystripes_replace, text)
