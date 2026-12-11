"""مولّد تلقائياً — مكتبة mgraph_ai_serverless لـ APL.

مكتبة mgraph_ai_serverless للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mgraph_ai_serverless، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MGRAPH_AI_SERVERLESS_FUNCS = {
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_إيقاف": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.stop",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_بدء": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.start",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_بروسير_لاونتش_كوارجس": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.browser__launch_kwargs",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_بروسير_يكسيستس": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.browser__exists",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_بروسير_ينستال": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.browser__install",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_تشروم_مسار": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.chrome_path",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_جديد_باج": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.new_page",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_جوتو": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.goto",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_سكرينشوت_بايتات": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.screenshot_bytes",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_بليوريغت_سيرفيرليس_لاونتش": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.Playwright__Serverless.launch",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_ينستال_تشيك_بليوريغت_ينستال_تشيك": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Install_Check.Playwright__Install_Check",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_ينستال_تشيك_بليوريغت_ينستال_تشيك_بروسير_ينستال_تشيك": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Install_Check.Playwright__Install_Check.browser__install_check",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_افتح_ورل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.open_url",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_تشيك_إعداد": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.check_config",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_جديد_باج": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.new_page",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_شغّل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.run",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.flow_playwright__get_page_pdf",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_كابتور_بدف": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.capture_pdf",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_كونفيرت_إلى_أساس_64": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.convert_to_base64",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_بدف_فلو_بليوريغت_جلب_باج_بدف_لاونتش_بروسير": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf.Flow__Playwright__Get_Page_Pdf.launch_browser",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_افتح_ورل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.open_url",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_تشيك_إعداد": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.check_config",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_جديد_باج": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.new_page",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_شغّل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.run",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.flow_playwright__get_page_screenshot",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_كابتور_سكرينشوت": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.capture_screenshot",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_كونفيرت_إلى_أساس_64": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.convert_to_base64",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_لاونتش_بروسير": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.launch_browser",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_سكرينشوت_فلو_بليوريغت_جلب_باج_سكرينشوت_يكسيكوت_جس": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot.Flow__Playwright__Get_Page_Screenshot.execute_js",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل_افتح_ورل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html.open_url",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل_برينت_هتمل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html.print_html",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل_تشيك_إعداد": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html.check_config",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل_جديد_باج": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html.new_page",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل_شغّل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html.run",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html.flow_playwright__get_page_html",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_فلوس_فلو_بليوريغت_جلب_باج_هتمل_فلو_بليوريغت_جلب_باج_هتمل_لاونتش_بروسير": "mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html.Flow__Playwright__Get_Page_Html.launch_browser",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_موديلس_موديل_ريندير_ميرميد_موديل_ريندير_ميرميد": "mgraph_ai_serverless.graph_engines.playwright.models.Model__Render__Mermaid.Model__Render__Mermaid",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_ويب_روت_ويب_روت_ريندير_ويب_روت_ريندير": "mgraph_ai_serverless.graph_engines.playwright.web_root.Web_Root__Render.Web_Root__Render",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_ويب_روت_ويب_روت_ريندير_ويب_روت_ريندير_تارجيت_ورل": "mgraph_ai_serverless.graph_engines.playwright.web_root.Web_Root__Render.Web_Root__Render.target_url",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_ويب_روت_ويب_روت_ريندير_ويب_روت_ريندير_ريندير_باج": "mgraph_ai_serverless.graph_engines.playwright.web_root.Web_Root__Render.Web_Root__Render.render_page",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_ويب_روت_ويب_روت_ريندير_ويب_روت_ريندير_ريندير_سيتوسكاب": "mgraph_ai_serverless.graph_engines.playwright.web_root.Web_Root__Render.Web_Root__Render.render__cytoscape",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_ويب_روت_ويب_روت_ريندير_ويب_روت_ريندير_ريندير_ميرميد": "mgraph_ai_serverless.graph_engines.playwright.web_root.Web_Root__Render.Web_Root__Render.render__mermaid",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_جرافيز_جرافيز_ريندير_جرافيز_ريندير": "mgraph_ai_serverless.graph_engines.graphviz.Graphviz__Render.Graphviz__Render",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_جرافيز_جرافيز_ريندير_جرافيز_ريندير_ريندير_دوت": "mgraph_ai_serverless.graph_engines.graphviz.Graphviz__Render.Graphviz__Render.render_dot",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_جرافيز_موديلس_موديل_جرافيز_اوتبوت_فورمات_موديل_جرافيز_اوتبوت_فورمات": "mgraph_ai_serverless.graph_engines.graphviz.models.Model__Graphviz__Output_Format.Model__Graphviz__Output_Format",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_جرافيز_موديلس_موديل_جرافيز_ريندير_دوت_موديل_جرافيز_ريندير_دوت": "mgraph_ai_serverless.graph_engines.graphviz.models.Model__Graphviz__Render_Dot.Model__Graphviz__Render_Dot",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_ماتبلوتليب_موديلس_موديل_ماتبلوتليب_اوتبوت_فورمات_موديل_ماتبلوتليب_اوتبوت_فورمات": "mgraph_ai_serverless.graph_engines.matplotlib.models.Model__Matplotlib__Output_Format.Model__Matplotlib__Output_Format",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_ماتبلوتليب_موديلس_موديل_ماتبلوتليب_ريندير_موديل_ماتبلوتليب_ريندير": "mgraph_ai_serverless.graph_engines.matplotlib.models.Model__Matplotlib__Render.Model__Matplotlib__Render",
    "مجراف_ي_سيرفيرليس_وتيلس_فيرسيون_فيرسيون": "mgraph_ai_serverless.utils.Version.Version",
    "مجراف_ي_سيرفيرليس_وتيلس_فيرسيون_فيرسيون_قيمة": "mgraph_ai_serverless.utils.Version.Version.value",
    "مجراف_ي_سيرفيرليس_وتيلس_فيرسيون_فيرسيون_مسار_فيرسيون_ملف": "mgraph_ai_serverless.utils.Version.Version.path_version_file",
    "مجراف_ي_سيرفيرليس_وتيلس_فيرسيون_فيرسيون_مسار_كود_روت": "mgraph_ai_serverless.utils.Version.Version.path_code_root",
}

MGRAPH_AI_SERVERLESS_CONSTS = {
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_بليوريغت_سيرفيرليس_LINUX_بليوريغت_تشروم_PATH": "mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless.LINUX__PLAYWRIGHT__CHROME__PATH",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_موديلس_موديل_ريندير_ميرميد_ريندير_ميرميد_عينة_GRAPH_1": "mgraph_ai_serverless.graph_engines.playwright.models.Model__Render__Mermaid.RENDER__MERMAID__SAMPLE_GRAPH_1",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_بليوريغت_ويب_روت_ويب_روت_ريندير_URL_LOCAL_سيرفير": "mgraph_ai_serverless.graph_engines.playwright.web_root.Web_Root__Render.URL__LOCAL_SERVER",
    "مجراف_ي_سيرفيرليس_جراف_ينجينيس_جرافيز_موديلس_موديل_جرافيز_ريندير_دوت_جرافيز_DOT_عينة_GRAPH_1": "mgraph_ai_serverless.graph_engines.graphviz.models.Model__Graphviz__Render_Dot.GRAPHVIZ__DOT__SAMPLE_GRAPH_1",
    "مجراف_ي_سيرفيرليس_وتيلس_فيرسيون_فيرسيون_FILE_NAME_فيرسيون": "mgraph_ai_serverless.utils.Version.Version.FILE_NAME_VERSION",
}

IMPORT_MODULES = ['mgraph_ai_serverless', 'mgraph_ai_serverless.graph_engines.graphviz.Graphviz__Render', 'mgraph_ai_serverless.graph_engines.graphviz.models.Model__Graphviz__Output_Format', 'mgraph_ai_serverless.graph_engines.graphviz.models.Model__Graphviz__Render_Dot', 'mgraph_ai_serverless.graph_engines.matplotlib.models.Model__Matplotlib__Output_Format', 'mgraph_ai_serverless.graph_engines.matplotlib.models.Model__Matplotlib__Render', 'mgraph_ai_serverless.graph_engines.playwright.Playwright__Install_Check', 'mgraph_ai_serverless.graph_engines.playwright.Playwright__Serverless', 'mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Html', 'mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Pdf', 'mgraph_ai_serverless.graph_engines.playwright.flows.Flow__Playwright__Get_Page_Screenshot', 'mgraph_ai_serverless.graph_engines.playwright.models.Model__Render__Mermaid', 'mgraph_ai_serverless.graph_engines.playwright.web_root.Web_Root__Render', 'mgraph_ai_serverless.utils.Version']
IMPORT_CHECK = r"(?<![\w.])(?:mgraph_ai_serverless)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MGRAPH_AI_SERVERLESS_HELP = [
    "# mgraph_ai_serverless - مكتبة mgraph_ai_serverless للغة APL",
]

_MGRAPH_AI_SERVERLESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mgraph_ai_serverless_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MGRAPH_AI_SERVERLESS_CONSTS:
        return MGRAPH_AI_SERVERLESS_CONSTS[word]
    if word in MGRAPH_AI_SERVERLESS_FUNCS:
        return MGRAPH_AI_SERVERLESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MGRAPH_AI_SERVERLESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MGRAPH_AI_SERVERLESS_TOKEN.sub(_mgraph_ai_serverless_replace, text)
