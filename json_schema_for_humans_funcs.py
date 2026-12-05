"""مولّد تلقائياً — مكتبة json_schema_for_humans لـ APL.

مكتبة json_schema_for_humans للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_schema_for_humans، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_SCHEMA_FOR_HUMANS_FUNCS = {
    "جسون_ستشيما_فور_هومانس_تيمبلات_رينديرير_تيمبلات_رينديرير": "json_schema_for_humans.template_renderer.TemplateRenderer",
    "جسون_ستشيما_فور_هومانس_تيمبلات_رينديرير_تيمبلات_رينديرير_ريندير": "json_schema_for_humans.template_renderer.TemplateRenderer.render",
    "جسون_ستشيما_فور_هومانس_تيمبلاتينج_وتيلس_جلب_نوع_اسم": "json_schema_for_humans.templating_utils.get_type_name",
    "جسون_ستشيما_فور_هومانس_تيمبلاتينج_وتيلس_ستشيما_كيورد_إلى_صحيح": "json_schema_for_humans.templating_utils.schema_keyword_to_int",
    "جسون_ستشيما_فور_هومانس_تيمبلاتينج_وتيلس_ستشيما_كيورد_إلى_نص": "json_schema_for_humans.templating_utils.schema_keyword_to_str",
    "جسون_ستشيما_فور_هومانس_تيمبلاتينج_وتيلس_ستشيما_كيورد_كونفيرت_إلى_نص": "json_schema_for_humans.templating_utils.schema_keyword_convert_to_str",
    "جسون_ستشيما_فور_هومانس_تيمبلاتينج_وتيلس_ستشيما_كيورد_لوكوب_إلى_نص": "json_schema_for_humans.templating_utils.schema_keyword_lookup_to_str",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_أول_سطر": "json_schema_for_humans.jinja_filters.first_line",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_بيثون_إلى_جسون": "json_schema_for_humans.jinja_filters.python_to_json",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_أول_بروبيرتي": "json_schema_for_humans.jinja_filters.get_first_property",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_افتراضي": "json_schema_for_humans.jinja_filters.get_default",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_افتراضي_لوك_ين_ديسكريبتيون": "json_schema_for_humans.jinja_filters.get_default_look_in_description",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_ديسكريبتيون": "json_schema_for_humans.jinja_filters.get_description",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_ديسكريبتيون_ليتيرال": "json_schema_for_humans.jinja_filters.get_description_literal",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_ريكويريد_بروبيرتيس": "json_schema_for_humans.jinja_filters.get_required_properties",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_لوكال_وقت": "json_schema_for_humans.jinja_filters.get_local_time",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_نوميريك_ريستريكتيونس_نص": "json_schema_for_humans.jinja_filters.get_numeric_restrictions_text",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_جلب_وندوكومينتيد_ريكويريد_بروبيرتيس": "json_schema_for_humans.jinja_filters.get_undocumented_required_properties",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_ديبريكاتيد": "json_schema_for_humans.jinja_filters.deprecated",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_هل_ديبريكاتيد": "json_schema_for_humans.jinja_filters.is_deprecated",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_هل_ديبريكاتيد_لوك_ين_ديسكريبتيون": "json_schema_for_humans.jinja_filters.is_deprecated_look_in_description",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_هل_كومبينينج": "json_schema_for_humans.jinja_filters.is_combining",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_هل_نص_شورت": "json_schema_for_humans.jinja_filters.is_text_short",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_هيغليغت_جسون_يكسامبل": "json_schema_for_humans.jinja_filters.highlight_json_example",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_هيغليغت_يامل_يكسامبل": "json_schema_for_humans.jinja_filters.highlight_yaml_example",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_يامل_يكسامبل": "json_schema_for_humans.jinja_filters.yaml_example",
    "جسون_ستشيما_فور_هومانس_جينيرات_انسخ_اديتيونال_فيليس_إلى_تارجيت": "json_schema_for_humans.generate.copy_additional_files_to_target",
    "جسون_ستشيما_فور_هومانس_جينيرات_جينيرات_ستشيماس_دوك": "json_schema_for_humans.generate.generate_schemas_doc",
    "جسون_ستشيما_فور_هومانس_جينيرات_جينيرات_فروم_ستشيما": "json_schema_for_humans.generate.generate_from_schema",
    "جسون_ستشيما_فور_هومانس_جينيرات_جينيرات_فروم_فيلينام": "json_schema_for_humans.generate.generate_from_filename",
    "جسون_ستشيما_فور_هومانس_جينيرات_جينيرات_فروم_ملف_وبجيكت": "json_schema_for_humans.generate.generate_from_file_object",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_جلب_فينال_إعداد": "json_schema_for_humans.generation_configuration.get_final_config",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_جينيراتيون_كونفيجوراتيون": "json_schema_for_humans.generation_configuration.GenerationConfiguration",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_جينيراتيون_كونفيجوراتيون_إلى_جسون": "json_schema_for_humans.generation_configuration.GenerationConfiguration.to_json",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_جينيراتيون_كونفيجوراتيون_إلى_قاموس": "json_schema_for_humans.generation_configuration.GenerationConfiguration.to_dict",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_جينيراتيون_كونفيجوراتيون_ستشيما": "json_schema_for_humans.generation_configuration.GenerationConfiguration.schema",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_جينيراتيون_كونفيجوراتيون_فروم_جسون": "json_schema_for_humans.generation_configuration.GenerationConfiguration.from_json",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_جينيراتيون_كونفيجوراتيون_فروم_قاموس": "json_schema_for_humans.generation_configuration.GenerationConfiguration.from_dict",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_إلى_ريندير_ستشيما_إلى_ريندير": "json_schema_for_humans.schema.schema_to_render.SchemaToRender",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_إلى_ريندير_ستشيما_إلى_ريندير_ريندير": "json_schema_for_humans.schema.schema_to_render.SchemaToRender.render",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_إلى_ريندير_نو_نتيجة_ملف_خطأ": "json_schema_for_humans.schema.schema_to_render.NoResultFileError",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_كيورد_ستشيما_كيورد": "json_schema_for_humans.schema.schema_keyword.SchemaKeyword",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_ستشيما_نود": "json_schema_for_humans.schema.schema_node.SchemaNode",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_ستشيما_نود_جلب_كيورد": "json_schema_for_humans.schema.schema_node.SchemaNode.get_keyword",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_ستشيما_نود_شاولد_بي_ا_لينك": "json_schema_for_humans.schema.schema_node.SchemaNode.should_be_a_link",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_ستشيما_نود_نود_هل_بارينت": "json_schema_for_humans.schema.schema_node.SchemaNode.node_is_parent",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_ستشيما_نود_يملك_سيركولار_ريفيرينك": "json_schema_for_humans.schema.schema_node.SchemaNode.has_circular_reference",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_ستشيما_نود_ينوم_ديسكريبتيون": "json_schema_for_humans.schema.schema_node.SchemaNode.enum_description",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_نوت_ضبط": "json_schema_for_humans.schema.schema_node.NotSet",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_يمبورتير_جلب_ستشيماس_إلى_ريندير": "json_schema_for_humans.schema.schema_importer.get_schemas_to_render",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_يمبورتير_جلب_نتيجة_اوتبوت": "json_schema_for_humans.schema.schema_importer.get_result_output",
    "جسون_ستشيما_فور_هومانس_ستشيما_ينتيرميديات_ريبريسينتاتيون_بويلد_ينتيرميديات_ريبريسينتاتيون": "json_schema_for_humans.schema.intermediate_representation.build_intermediate_representation",
    "جسون_ستشيما_فور_هومانس_كلي_جلب_ستشيماس_إلى_ريندير_فروم_كلي_ارجومينتس": "json_schema_for_humans.cli.get_schemas_to_render_from_cli_arguments",
    "جسون_ستشيما_فور_هومانس_كونست_دوكومينتاتيون_تيمبلات": "json_schema_for_humans.const.DocumentationTemplate",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_أول_سطر_ثابت": "json_schema_for_humans.md_template.first_line_fixed",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_اري_عناصر": "json_schema_for_humans.md_template.array_items",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_اري_عناصر_ريستريكتيونس": "json_schema_for_humans.md_template.array_items_restrictions",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_جلب_نوميريك_ماكسيموم_ريستريكتيون": "json_schema_for_humans.md_template.get_numeric_maximum_restriction",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_جلب_نوميريك_مينيموم_ريستريكتيون": "json_schema_for_humans.md_template.get_numeric_minimum_restriction",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_جينيرات_تابل": "json_schema_for_humans.md_template.generate_table",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ريستريكتيونس_تابل": "json_schema_for_humans.md_template.restrictions_table",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات": "json_schema_for_humans.md_template.MarkdownTemplate",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_اديتيونال_بروبيرتيس": "json_schema_for_humans.md_template.MarkdownTemplate.additional_properties",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_اري_ريستريكتيونس": "json_schema_for_humans.md_template.MarkdownTemplate.array_restrictions",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_بادج": "json_schema_for_humans.md_template.MarkdownTemplate.badge",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_بروبيرتيس_تابل": "json_schema_for_humans.md_template.MarkdownTemplate.properties_table",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_جلب_توك": "json_schema_for_humans.md_template.MarkdownTemplate.get_toc",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_ريجيستير_جينجا": "json_schema_for_humans.md_template.MarkdownTemplate.register_jinja",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_فورمات_لينك": "json_schema_for_humans.md_template.MarkdownTemplate.format_link",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_نوع_معلومات_تابل": "json_schema_for_humans.md_template.MarkdownTemplate.type_info_table",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_ماركدون_تيمبلات_هيدينج": "json_schema_for_humans.md_template.MarkdownTemplate.heading",
    "جسون_ستشيما_فور_هومانس_مد_تيمبلات_يسكاب_فور_تابل": "json_schema_for_humans.md_template.escape_for_table",
}

JSON_SCHEMA_FOR_HUMANS_CONSTS = {
    "جسون_ستشيما_فور_هومانس_تيمبلاتينج_وتيلس_TYPE_تشيكينج": "json_schema_for_humans.templating_utils.TYPE_CHECKING",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_SHORT_ديسكريبتيون_رقم_OF_LINES": "json_schema_for_humans.jinja_filters.SHORT_DESCRIPTION_NUMBER_OF_LINES",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_افتراضي_باتيرن": "json_schema_for_humans.jinja_filters.DEFAULT_PATTERN",
    "جسون_ستشيما_فور_هومانس_جينجا_فيلتيرس_ديبريكاتيد_ماركير": "json_schema_for_humans.jinja_filters.DEPRECATED_MARKER",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_إعداد_ديبريكاتيون_ميساج": "json_schema_for_humans.generation_configuration.CONFIG_DEPRECATION_MESSAGE",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_افتراضي_CSS_FILE_NAME": "json_schema_for_humans.generation_configuration.DEFAULT_CSS_FILE_NAME",
    "جسون_ستشيما_فور_هومانس_جينيراتيون_كونفيجوراتيون_افتراضي_JS_FILE_NAME": "json_schema_for_humans.generation_configuration.DEFAULT_JS_FILE_NAME",
    "جسون_ستشيما_فور_هومانس_ستشيما_ستشيما_نود_الويد_ID_CHARS": "json_schema_for_humans.schema.schema_node.ALLOWED_ID_CHARS",
    "جسون_ستشيما_فور_هومانس_ستشيما_ينتيرميديات_ريبريسينتاتيون_ROOT_ID": "json_schema_for_humans.schema.intermediate_representation.ROOT_ID",
    "جسون_ستشيما_فور_هومانس_كلي_افتراضي_CSS_FILE_NAME": "json_schema_for_humans.cli.DEFAULT_CSS_FILE_NAME",
    "جسون_ستشيما_فور_هومانس_كلي_افتراضي_JS_FILE_NAME": "json_schema_for_humans.cli.DEFAULT_JS_FILE_NAME",
    "جسون_ستشيما_فور_هومانس_كونست_ITEMS": "json_schema_for_humans.const.ITEMS",
    "جسون_ستشيما_فور_هومانس_كونست_LINE_WIDTH": "json_schema_for_humans.const.LINE_WIDTH",
    "جسون_ستشيما_فور_هومانس_كونست_REF": "json_schema_for_humans.const.REF",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE": "json_schema_for_humans.const.TYPE",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_ARRAY": "json_schema_for_humans.const.TYPE_ARRAY",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_CONST": "json_schema_for_humans.const.TYPE_CONST",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_ENUM": "json_schema_for_humans.const.TYPE_ENUM",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_NULL": "json_schema_for_humans.const.TYPE_NULL",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_بولين": "json_schema_for_humans.const.TYPE_BOOLEAN",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_رقم": "json_schema_for_humans.const.TYPE_NUMBER",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_نص": "json_schema_for_humans.const.TYPE_STRING",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_وبجيكت": "json_schema_for_humans.const.TYPE_OBJECT",
    "جسون_ستشيما_فور_هومانس_كونست_TYPE_ينتيجير": "json_schema_for_humans.const.TYPE_INTEGER",
    "جسون_ستشيما_فور_هومانس_كونست_افتراضي": "json_schema_for_humans.const.DEFAULT",
    "جسون_ستشيما_فور_هومانس_كونست_افتراضي_CSS_FILE_NAME": "json_schema_for_humans.const.DEFAULT_CSS_FILE_NAME",
    "جسون_ستشيما_فور_هومانس_كونست_افتراضي_JS_FILE_NAME": "json_schema_for_humans.const.DEFAULT_JS_FILE_NAME",
    "جسون_ستشيما_فور_هومانس_كونست_افتراضي_تيمبلات_FILE_NAME": "json_schema_for_humans.const.DEFAULT_TEMPLATE_FILE_NAME",
    "جسون_ستشيما_فور_هومانس_كونست_ديسكريبتيون": "json_schema_for_humans.const.DESCRIPTION",
    "جسون_ستشيما_فور_هومانس_كونست_فورمات": "json_schema_for_humans.const.FORMAT",
    "جسون_ستشيما_فور_هومانس_كونست_ماكسيموم": "json_schema_for_humans.const.MAXIMUM",
    "جسون_ستشيما_فور_هومانس_كونست_مولتيبل_OF": "json_schema_for_humans.const.MULTIPLE_OF",
    "جسون_ستشيما_فور_هومانس_كونست_مينيموم": "json_schema_for_humans.const.MINIMUM",
    "جسون_ستشيما_فور_هومانس_كونست_يكسامبليس": "json_schema_for_humans.const.EXAMPLES",
    "جسون_ستشيما_فور_هومانس_كونست_يكسكلوسيف_ماكسيموم": "json_schema_for_humans.const.EXCLUSIVE_MAXIMUM",
    "جسون_ستشيما_فور_هومانس_كونست_يكسكلوسيف_مينيموم": "json_schema_for_humans.const.EXCLUSIVE_MINIMUM",
}

IMPORT_MODULES = ['json_schema_for_humans', 'json_schema_for_humans.cli', 'json_schema_for_humans.const', 'json_schema_for_humans.generate', 'json_schema_for_humans.generation_configuration', 'json_schema_for_humans.jinja_filters', 'json_schema_for_humans.md_template', 'json_schema_for_humans.schema.intermediate_representation', 'json_schema_for_humans.schema.schema_importer', 'json_schema_for_humans.schema.schema_keyword', 'json_schema_for_humans.schema.schema_node', 'json_schema_for_humans.schema.schema_to_render', 'json_schema_for_humans.template_renderer', 'json_schema_for_humans.templating_utils']
IMPORT_CHECK = r"(?<![\w.])(?:json_schema_for_humans)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_SCHEMA_FOR_HUMANS_HELP = [
    "# json_schema_for_humans - مكتبة json_schema_for_humans للغة APL",
]

_JSON_SCHEMA_FOR_HUMANS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_schema_for_humans_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_SCHEMA_FOR_HUMANS_CONSTS:
        return JSON_SCHEMA_FOR_HUMANS_CONSTS[word]
    if word in JSON_SCHEMA_FOR_HUMANS_FUNCS:
        return JSON_SCHEMA_FOR_HUMANS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_SCHEMA_FOR_HUMANS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_SCHEMA_FOR_HUMANS_TOKEN.sub(_json_schema_for_humans_replace, text)
