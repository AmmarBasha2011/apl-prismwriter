"""مولّد تلقائياً — مكتبة prismwriter لـ APL.

مكتبة prismWriter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prismWriter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRISMWRITER_FUNCS = {
    "بريسم_وريتير_بريسم_وريتير_باكوب_بريسم_ملف": "prismWriter.prism_writer.backup_prism_file",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف": "prismWriter.prism_writer.PrismFile",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_ألحق_كسمل_تابل": "prismWriter.prism_writer.PrismFile.append_xml_table",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_إلى_داتافرام": "prismWriter.prism_writer.PrismFile.to_dataframe",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_احذف_تابل": "prismWriter.prism_writer.PrismFile.delete_table",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_اكتب": "prismWriter.prism_writer.PrismFile.write",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_بارس_تابل": "prismWriter.prism_writer.PrismFile.parse_table",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_بويلد_ينتيرنال_تابل_طبّق": "prismWriter.prism_writer.PrismFile.build_internal_table_map",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_جلب_تابل": "prismWriter.prism_writer.PrismFile.get_table",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_جلب_تابل_ناميس": "prismWriter.prism_writer.PrismFile.get_table_names",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_حمّل": "prismWriter.prism_writer.PrismFile.load",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_ساف": "prismWriter.prism_writer.PrismFile.save",
    "بريسم_وريتير_بريسم_وريتير_بريسم_ملف_ماك_جمّع_تابل": "prismWriter.prism_writer.PrismFile.make_group_table",
    "بريسم_وريتير_بريسم_وريتير_حمّل_بريسم_ملف": "prismWriter.prism_writer.load_prism_file",
    "بريسم_وريتير_بريسم_وريتير_ريجيستير_كل_ناميسباسيس": "prismWriter.prism_writer.register_all_namespaces",
    "بريسم_وريتير_بريسم_وريتير_يندينت": "prismWriter.prism_writer.indent",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI": "prismWriter.gui.PrismWriterGUI",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_إنشاء_بريفيو_سيكتيون": "prismWriter.gui.PrismWriterGUI.create_preview_section",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_إنشاء_بيانات_سيكتيون": "prismWriter.gui.PrismWriterGUI.create_data_section",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_إنشاء_تابل_كريتيون_سيكتيون": "prismWriter.gui.PrismWriterGUI.create_table_creation_section",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_إنشاء_جراوبينج_سيكتيون": "prismWriter.gui.PrismWriterGUI.create_grouping_section",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_إنشاء_جمّع_تابل": "prismWriter.gui.PrismWriterGUI.create_group_table",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_إنشاء_ريسولتس_سيكتيون": "prismWriter.gui.PrismWriterGUI.create_results_section",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_إنشاء_ملف_سيكتيون": "prismWriter.gui.PrismWriterGUI.create_file_section",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_احذف_تابل": "prismWriter.gui.PrismWriterGUI.delete_table",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_افتح_كسف": "prismWriter.gui.PrismWriterGUI.open_csv",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_امسح_بيانات_كولس": "prismWriter.gui.PrismWriterGUI.clear_data_cols",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_امسح_رو_جمّع": "prismWriter.gui.PrismWriterGUI.clear_row_group",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_امسح_سوب_جمّع": "prismWriter.gui.PrismWriterGUI.clear_sub_group",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_امسح_كل_سيليكتيونس": "prismWriter.gui.PrismWriterGUI.clear_all_selections",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_امسح_مين_جمّع": "prismWriter.gui.PrismWriterGUI.clear_main_group",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_جديد_ملف": "prismWriter.gui.PrismWriterGUI.new_file",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_جلب_سيليكتيد_كولومنس": "prismWriter.gui.PrismWriterGUI.get_selected_columns",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_جينيرات_ستروكتور_بريفيو": "prismWriter.gui.PrismWriterGUI.generate_structure_preview",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_حدّث_بريفيو": "prismWriter.gui.PrismWriterGUI.update_preview",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_حدّث_بيانات_بريفيو": "prismWriter.gui.PrismWriterGUI.update_data_preview",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_حدّث_جمّع_معلومات_لابيلس": "prismWriter.gui.PrismWriterGUI.update_group_info_labels",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_حدّث_فاليداتيون": "prismWriter.gui.PrismWriterGUI.update_validation",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_حدّث_كولومن_ليستس": "prismWriter.gui.PrismWriterGUI.update_column_lists",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_ساف_ملف": "prismWriter.gui.PrismWriterGUI.save_file",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_فاليدات_ينبوتس": "prismWriter.gui.PrismWriterGUI.validate_inputs",
    "بريسم_وريتير_جوي_بريسم_وريتير_GUI_ينيت_UI": "prismWriter.gui.PrismWriterGUI.initUI",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب": "prismWriter.gui.MultiSelectPopup",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_امسح_سيليكتيون": "prismWriter.gui.MultiSelectPopup.clear_selection",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_امسح_كل_تشيكبوكسيس": "prismWriter.gui.MultiSelectPopup.clear_all_checkboxes",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_جلب_سيليكتيد_عناصر": "prismWriter.gui.MultiSelectPopup.get_selected_items",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_حدّث_بوتون_نص": "prismWriter.gui.MultiSelectPopup.update_button_text",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_سيليكتيون_تشانجيد": "prismWriter.gui.MultiSelectPopup.selectionChanged",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_شو_بوبوب": "prismWriter.gui.MultiSelectPopup.show_popup",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_ضبط_سيليكتيد_عناصر": "prismWriter.gui.MultiSelectPopup.set_selected_items",
    "بريسم_وريتير_جوي_مولتي_سيليكت_بوبوب_ضبط_عناصر": "prismWriter.gui.MultiSelectPopup.set_items",
    "بريسم_وريتير_جوي_مين": "prismWriter.gui.main",
    "بريسم_وريتير_ستريمليت_اب_مين": "prismWriter.streamlit_app.main",
}

PRISMWRITER_CONSTS = {
}

IMPORT_MODULES = ['prismWriter', 'prismWriter.gui', 'prismWriter.prism_writer', 'prismWriter.streamlit_app']
IMPORT_CHECK = r"(?<![\w.])(?:prismWriter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRISMWRITER_HELP = [
    "# prismwriter - مكتبة prismWriter للغة APL",
]

_PRISMWRITER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prismwriter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRISMWRITER_CONSTS:
        return PRISMWRITER_CONSTS[word]
    if word in PRISMWRITER_FUNCS:
        return PRISMWRITER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRISMWRITER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRISMWRITER_TOKEN.sub(_prismwriter_replace, text)
