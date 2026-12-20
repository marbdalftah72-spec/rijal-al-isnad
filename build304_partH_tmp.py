# -*- coding: utf-8 -*-
"""Build batch304_partH.json (trimmed) and batch304_partH_full.json (full lists).
Sources verified live 2026-12-02: IW 4499 (TK 3515), IW 4500 (TK 3516),
Shamela 8609/288 (printed p.362)."""
import json

BASE = "/home/hatch/workspace/rijal_isnad/data/"

n4946 = {
    "age": "غير مذكورة",
    "alerts": [
        {"name": "ترقيم تراجم المزي والتقريب",
         "note": "رقم ترجمته في تهذيب الكمال 3515 ومدخله في التقريب 4165 وصفحة إسلام ويب 4499 وصفحة الشاملة 288 والترجمة تساوي المدخل ناقص 650 وإسلام ويب تساوي الترجمة زائد 984 وكل الصفحات فتحت حيا في هذا الجزء"},
        {"name": "القائمتان وقطعهما",
         "note": "شيخان و5 تلاميذ عند المزي فأدرجوا كلهم بلا قطع"},
        {"name": "السطر غير المرقم بعد المدخل 4165",
         "note": "السطر غير المرقم بعد المدخل 4165 وهو عبد الملك ابن أيمن في ابن محمد ابن أيمن ورد في الشاملة ص 288 بلا صفحة إسلام ويب تقابله فصفحتا إسلام ويب 4499 و4500 ترجمتان متتاليتان 3515 ثم 3516 بلا صفحة بينهما فهو ليس كسرا ولا يزيح الإزاحات"},
        {"name": "حديثه قول إبراهيم",
         "note": "روى له أبو داود عن إبراهيم قوله مبتنى الصف قصد الإمام وليس في ترجمته حديث مرفوع مسند وإنما المنقول قول إبراهيم النخعي"},
        {"name": "وفيات الصناديق",
         "note": "سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع ووفاة أبي عمرو الشيباني سنة 95 هـ وقيل 96 و98 و101 وإبراهيم النخعي سنة 96 هـ وأبي إسحاق الشيباني سنة 129 هـ والعوام بن حوشب سنة 148 هـ وأبي حنيفة سنة 150 هـ ولم تذكر وفاة حميد بن أبي غنية وعبد الملك بن حميد بن أبي غنية"},
    ],
    "aqran": [],
    "birth": "غير مذكورة",
    "chain": ["إبراهيم النخعي", "عبد الملك بن إياس الشيباني الأعور", "أبو حنيفة"],
    "chain_title": "سلسلة روايته عن إبراهيم النخعي إلى أبي حنيفة",
    "city": "الكوفة",
    "death": "غير مذكورة",
    "full": "عبد الملك ابن إياس الشيباني الكوفي الأعور ثقة من السادسة د",
    "gauge": 0,
    "hadith": "روى له أبو داود عن إبراهيم قوله مبتنى الصف قصد الإمام",
    "hi": 1,
    "jarh": "قال علي بن المديني سمعت جريرا ذكر عن مغيرة قال عبد الملك الأعور أثبت من حماد فيما روى عن إبراهيم ـ وقال أبو عبيد الآجري عن أبي داود عبد الملك بن إياس ثبتوه جدا وكان من كبار أصحاب إبراهيم ـ وذكره ابن حبان في كتاب الثقات",
    "kunya": "غير مذكورة",
    "n": 4946,
    "name": "عبد الملك بن إياس الشيباني الأعور",
    "places": ["الكوفة ـ بلده"],
    "rank": "ثقة",
    "shuyukh": [
        {"death": "ت 96 هـ", "name": "إبراهيم النخعي", "status": "thabit"},
        {"death": "ت 95 هـ", "name": "أبو عمرو الشيباني", "status": "thabit"},
    ],
    "tabaqa": "السادسة",
    "talamid": [
        {"death": "غير مذكورة", "name": "حميد بن أبي غنية", "status": "thabit"},
        {"death": "غير مذكورة", "name": "عبد الملك بن حميد بن أبي غنية", "status": "thabit"},
        {"death": "ت 148 هـ", "name": "العوام بن حوشب", "status": "thabit"},
        {"death": "ت 129 هـ", "name": "أبو إسحاق الشيباني", "status": "thabit"},
        {"death": "ت 150 هـ", "name": "أبو حنيفة", "status": "thabit"},
    ],
}

n4947_full_talamid = [
    {"death": "غير مذكورة", "name": "أبو حازم جنيد بن العلاء بن أبي دهرة التيمي الكوفي", "status": "thabit"},
    {"death": "ت 173 هـ", "name": "زهير بن معاوية", "status": "thabit"},
    {"death": "ت 161 هـ", "name": "سفيان الثوري", "status": "thabit"},
    {"death": "ت 195 هـ", "name": "عبد الرحمن بن محمد المحاربي", "status": "thabit"},
    {"death": "غير مذكورة", "name": "عمر بن مجاشع", "status": "thabit"},
    {"death": "ت 148 هـ", "name": "ليث بن أبي سليم", "status": "thabit"},
    {"death": "غير مذكورة", "name": "محمد بن حمران القيسي", "status": "thabit"},
    {"death": "غير مذكورة", "name": "محمد بن شجاع بن نبهان البزاز", "status": "thabit"},
]

n4947_trimmed_talamid = [
    {"death": "ت 161 هـ", "name": "سفيان الثوري", "status": "thabit"},
    {"death": "ت 173 هـ", "name": "زهير بن معاوية", "status": "thabit"},
    {"death": "ت 195 هـ", "name": "عبد الرحمن بن محمد المحاربي", "status": "thabit"},
    {"death": "ت 148 هـ", "name": "ليث بن أبي سليم", "status": "thabit"},
    {"death": "غير مذكورة", "name": "أبو حازم جنيد بن العلاء بن أبي دهرة التيمي الكوفي", "status": "thabit"},
    {"death": "غير مذكورة", "name": "محمد بن حمران القيسي", "status": "thabit"},
]

n4947_common = {
    "age": "غير مذكورة",
    "alerts": [
        {"name": "ترقيم تراجم المزي والتقريب",
         "note": "رقم ترجمته في تهذيب الكمال 3516 ومدخله في التقريب 4166 وصفحة إسلام ويب 4500 وصفحة الشاملة 288 والترجمة تساوي المدخل ناقص 650 وإسلام ويب تساوي الترجمة زائد 984 وكل الصفحات فتحت حيا في هذا الجزء"},
        {"name": "القائمتان وقطعهما",
         "note": "3 شيوخ و8 تلاميذ عند المزي فأدرج الشيوخ الثلاثة كلهم بلا قطع وأدرج 6 من التلاميذ بالشهرة أولا وأسقط تلميذين وهما عمر بن مجاشع ومحمد بن شجاع بن نبهان البزاز"},
        {"name": "رمز ق في التقريب",
         "note": "رمز ق في مدخله في التقريب يقابل رواية ابن ماجه له ورأس ترجمته في تهذيب الكمال يذكر بخ د ت س بلا ق ويختم المزي بقوله روى له البخاري في الأدب وأبو داود والترمذي والنسائي بلا ذكر لابن ماجه فأثبت نص التقريب حرفيا كما ورد"},
        {"name": "حديثه بلا نص",
         "note": "لم يورد المزي في ترجمته نص حديث مسند وإنما ذكر من روى له وهم البخاري في الأدب وأبو داود والترمذي والنسائي"},
        {"name": "وفيات الصناديق",
         "note": "سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع ووفاة حفصة بنت سيرين سنة 101 هـ وعكرمة مولى ابن عباس سنة 105 هـ وليث بن أبي سليم سنة 148 هـ وسفيان الثوري سنة 161 هـ وزهير بن معاوية سنة 173 هـ وعبد الرحمن بن محمد المحاربي سنة 195 هـ ولم تذكر وفاة عبد الله بن مساور وأبي حازم جنيد بن العلاء بن أبي دهرة التيمي الكوفي وعمر بن مجاشع ومحمد بن حمران القيسي ومحمد بن شجاع بن نبهان البزاز"},
    ],
    "aqran": [],
    "birth": "غير مذكورة",
    "chain": ["عكرمة مولى ابن عباس", "عبد الملك بن أبي بشير البصري", "سفيان الثوري"],
    "chain_title": "سلسلة روايته عن عكرمة مولى ابن عباس إلى سفيان الثوري",
    "city": "البصرة",
    "death": "غير مذكورة",
    "full": "عبد الملك ابن أبي بشير البصري نزيل المدائن ثقة من السادسة بخ د ت س ق",
    "gauge": 0,
    "hadith": "لم يورد المزي في ترجمته نص حديث مسند لعبد الملك بن أبي بشير البصري وإنما قال روى له البخاري في الأدب وأبو داود والترمذي والنسائي",
    "hi": 1,
    "jarh": "قال مؤمل عن سفيان حدثنا عبد الملك بن أبي بشير وكان شيخ صدق ـ وقال علي بن المديني عن يحيى بن سعيد القطان كان ثقة ـ وقال أبو بكر الأثرم عن أحمد بن حنبل كان زعموا رجلا صالحا ـ وقال عبد الله بن أحمد بن حنبل عن أبيه ثقة ـ وكذلك قال إسحاق بن منصور عن يحيى بن معين وأبو زرعة وأحمد بن عبد الله العجلي ويعقوب بن سفيان والنسائي ـ وقال أبو حاتم صالح الحديث ـ وذكره ابن حبان في كتاب الثقات",
    "kunya": "غير مذكورة",
    "n": 4947,
    "name": "عبد الملك بن أبي بشير البصري",
    "places": ["البصرة ـ بلده", "المدائن ـ نزيلها"],
    "rank": "ثقة",
    "shuyukh": [
        {"death": "غير مذكورة", "name": "عبد الله بن مساور", "status": "thabit"},
        {"death": "ت 105 هـ", "name": "عكرمة مولى ابن عباس", "status": "thabit"},
        {"death": "ت 101 هـ", "name": "حفصة بنت سيرين", "status": "thabit"},
    ],
    "tabaqa": "السادسة",
}

n4947_trimmed = dict(n4947_common)
n4947_trimmed["talamid"] = n4947_trimmed_talamid
n4947_full = dict(n4947_common)
n4947_full["talamid"] = n4947_full_talamid

trimmed = [n4946, n4947_trimmed]
full = [n4946, n4947_full]

with open(BASE + "batch304_partH.json", "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=1)
with open(BASE + "batch304_partH_full.json", "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=1)

# Verification
for path, data, trimmed_flag in [(BASE + "batch304_partH.json", trimmed, True),
                                (BASE + "batch304_partH_full.json", full, False)]:
    loaded = json.load(open(path, encoding="utf-8"))
    assert len(loaded) == 2, path
    for rec in loaded:
        if trimmed_flag:
            assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (path, rec["n"])
        assert set(rec.keys()) == {"age", "alerts", "aqran", "birth", "chain", "chain_title",
                                   "city", "death", "full", "gauge", "hadith", "hi", "jarh",
                                   "kunya", "n", "name", "places", "rank", "shuyukh", "tabaqa", "talamid"}, rec["n"]
        assert rec["gauge"] == 0 and rec["hi"] == 1 and len(rec["chain"]) == 3
        # forbidden chars in visible fields
        for field in ["full", "rank", "chain_title", "hadith", "jarh", "city", "kunya", "death", "birth", "age", "tabaqa"]:
            v = rec[field]
            assert "(" not in v and ")" not in v and ":" not in v and "/" not in v and "ﷺ" not in v, (rec["n"], field, v)
        for box in ("shuyukh", "talamid"):
            for m in rec[box]:
                assert "(" not in m["name"] and ":" not in m["name"] and "/" not in m["name"], (rec["n"], m["name"])
        for node in rec["chain"]:
            assert "(" not in node and ":" not in node and "/" not in node, node
        for a in rec["alerts"]:
            assert ":" not in a["note"] and "(" not in a["note"] and ")" not in a["note"] and "/" not in a["note"] and "ﷺ" not in a["note"], (rec["n"], a["name"])
    print("OK", path, [r["n"] for r in loaded],
          [(r["n"], len(r["shuyukh"]), len(r["talamid"]), len(r["alerts"])) for r in loaded])

# dropped names in 4947 appear in alerts
alert_text = " ".join(a["note"] for a in n4947_trimmed["alerts"])
for dropped in ["عمر بن مجاشع", "محمد بن شجاع بن نبهان البزاز"]:
    assert dropped in alert_text, dropped
print("Dropped names documented: OK")
# full lists match live counts
assert len(n4946["shuyukh"]) == 2 and len(n4946["talamid"]) == 5
assert len(n4947_full["shuyukh"]) == 3 and len(n4947_full["talamid"]) == 8
assert len(n4947_trimmed["talamid"]) == 6
print("Counts OK")
