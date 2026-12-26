"""Afghanistan's provinces, their capitals and their districts.

One table serves both locales, so ``pa_AF`` and ``en_AF`` describe the same
districts in the same provinces: each entry carries the transliterated and
the Pashto name side by side.

The district lists follow Wikipedia's *Districts of Afghanistan* (the
administrative divisions in use since the 2005 reorganisation). A
province's first district is its centre, which carries the capital's name.
"""

from typing import Dict, List, Tuple

#: (province, capital, districts), every name an (en_AF, pa_AF) pair.
Name = Tuple[str, str]
PROVINCES: Tuple[Tuple[Name, Name, Tuple[Name, ...]], ...] = (
    (("Badakhshan", "بدخشان"), ("Fayzabad", "فیض آباد"), (
        ("Fayzabad", "فیض آباد"), ("Arghanj Khwa", "ارغنج خواه"), ("Argo", "ارګو"),
        ("Baharak", "بهارک"), ("Darayim", "درایم"), ("Ishkashim", "اشکاشم"),
        ("Jurm", "جرم"), ("Khash", "خاش"), ("Khwahan", "خواهان"), ("Kishim", "کشم"),
        ("Kohistan", "کوهستان"), ("Kuf Ab", "کوف آب"), ("Kuran wa Munjan", "کران و منجان"),
        ("Maimay", "میمی"), ("Nusay", "نسی"), ("Raghistan", "راغستان"),
        ("Shahr-e Buzurg", "شهر بزرګ"), ("Shighnan", "شغنان"), ("Shiki", "شکي"),
        ("Shuhada", "شهدا"), ("Tagab", "تګاب"), ("Tishkan", "تشکان"), ("Wakhan", "واخان"),
        ("Warduj", "وردوج"), ("Yaftal-e Sufla", "یفتل سفلی"), ("Yamgan", "یمګان"),
        ("Yawan", "یاوان"), ("Zebak", "زیباک"),
    )),
    (("Badghis", "بادغیس"), ("Qala-e Naw", "قلعه نو"), (
        ("Qala-e Naw", "قلعه نو"), ("Ab Kamari", "آب کمري"), ("Bala Murghab", "بالا مرغاب"),
        ("Ghormach", "غورماچ"), ("Jawand", "جوند"), ("Muqur", "مقر"), ("Qadis", "قادس"),
    )),
    (("Baghlan", "بغلان"), ("Pul-e Khumri", "پلخمري"), (
        ("Pul-e Khumri", "پلخمري"), ("Andarab", "اندراب"), ("Baghlan-e Jadid", "بغلان جدید"),
        ("Burka", "برکه"), ("Dahana-e Ghori", "دهنه غوري"), ("Deh Salah", "ده صلاح"),
        ("Doshi", "دوشي"), ("Farang wa Gharu", "فرنګ و غارو"), ("Guzargah-e Nur", "ګذرګاه نور"),
        ("Khinjan", "خنجان"), ("Khost wa Fereng", "خوست و فرنګ"), ("Khwaja Hijran", "خواجه هجران"),
        ("Nahrin", "نهرین"), ("Pul-e Hisar", "پل حصار"), ("Tala wa Barfak", "تاله و برفک"),
    )),
    (("Balkh", "بلخ"), ("Mazar-e Sharif", "مزار شریف"), (
        ("Mazar-e Sharif", "مزار شریف"), ("Balkh", "بلخ"), ("Charbolak", "چاربولک"),
        ("Charkint", "چارکنت"), ("Chimtal", "چمتال"), ("Dawlatabad", "دولت آباد"),
        ("Dehdadi", "دهدادي"), ("Kaldar", "کلدار"), ("Khulm", "خلم"), ("Kishindih", "کشنده"),
        ("Marmul", "مارمل"), ("Nahr-e Shahi", "نهر شاهي"), ("Sholgara", "شولګره"),
        ("Shortepa", "شورتپه"), ("Zari", "زاري"),
    )),
    (("Bamyan", "بامیان"), ("Bamyan", "بامیان"), (
        ("Bamyan", "بامیان"), ("Kahmard", "کهمرد"), ("Panjab", "پنجاب"), ("Sayghan", "سیغان"),
        ("Shibar", "شیبر"), ("Waras", "ورس"), ("Yakawlang", "یکاولنګ"),
    )),
    (("Daykundi", "دایکندي"), ("Nili", "نیلي"), (
        ("Nili", "نیلي"), ("Ishtarlay", "اشترلی"), ("Khedir", "خدیر"), ("Kiti", "کیتي"),
        ("Kijran", "کجران"), ("Gizab", "ګیزاب"), ("Miramor", "میرامور"), ("Sang-e Takht", "سنګ تخت"),
        ("Shahristan", "شهرستان"),
    )),
    (("Farah", "فراه"), ("Farah", "فراه"), (
        ("Farah", "فراه"), ("Anar Dara", "انار دره"), ("Bakwa", "بکوا"), ("Bala Buluk", "بالا بلوک"),
        ("Gulistan", "ګلستان"), ("Khak-e Safed", "خاک سفید"), ("Lash wa Juwayn", "لاش و جوین"),
        ("Pur Chaman", "پرچمن"), ("Pusht Rod", "پشت رود"), ("Qala-e Kah", "قلعه کاه"),
        ("Shib Koh", "شیب کوه"),
    )),
    (("Faryab", "فاریاب"), ("Maymana", "میمنه"), (
        ("Maymana", "میمنه"), ("Almar", "المار"), ("Andkhoy", "اندخوی"), ("Bilchiragh", "بلچراغ"),
        ("Dawlatabad", "دولت آباد"), ("Gurziwan", "ګرزیوان"), ("Khan-e Char Bagh", "خان چارباغ"),
        ("Khwaja Sabz Posh", "خواجه سبزپوش"), ("Kohistan", "کوهستان"), ("Pashtun Kot", "پښتون کوټ"),
        ("Qaramqol", "قرم قول"), ("Qaysar", "قیصار"), ("Qurghan", "قرغان"),
        ("Shirin Tagab", "شیرین تګاب"),
    )),
    (("Ghazni", "غزني"), ("Ghazni", "غزني"), (
        ("Ghazni", "غزني"), ("Ab Band", "آب بند"), ("Ajristan", "اجرستان"), ("Andar", "اندړ"),
        ("Deh Yak", "ده یک"), ("Gelan", "ګیلان"), ("Giro", "ګیرو"), ("Jaghatu", "جغتو"),
        ("Jaghori", "جاغوري"), ("Khogyani", "خوګیاڼي"), ("Khwaja Umari", "خواجه عمري"),
        ("Malistan", "مالستان"), ("Muqur", "مقر"), ("Nawa", "ناوه"), ("Nawur", "ناور"),
        ("Qarabagh", "قره باغ"), ("Rashidan", "رشیدان"), ("Waghaz", "واغظ"),
        ("Zana Khan", "زنه خان"),
    )),
    (("Ghor", "غور"), ("Chaghcharan", "چغچران"), (
        ("Chaghcharan", "چغچران"), ("Charsada", "چارسده"), ("Dawlat Yar", "دولت یار"),
        ("Du Layna", "دولینه"), ("Lal wa Sarjangal", "لعل و سرجنګل"), ("Murghab", "مرغاب"),
        ("Pasaband", "پسابند"), ("Saghar", "ساغر"), ("Shahrak", "شهرک"), ("Taywara", "تیوره"),
        ("Tulak", "تولک"),
    )),
    (("Helmand", "هلمند"), ("Lashkargah", "لښکرګاه"), (
        ("Lashkargah", "لښکرګاه"), ("Baghran", "باغران"), ("Dishu", "دیشو"),
        ("Garmsir", "ګرمسیر"), ("Kajaki", "کجکي"), ("Marjah", "مارجه"), ("Musa Qala", "موسی کلا"),
        ("Nad Ali", "ناد علي"), ("Nahr-e Saraj", "نهر سراج"), ("Nawa-e Barakzai", "ناوه بارکزی"),
        ("Nawzad", "نوزاد"), ("Reg", "ریګ"), ("Sangin", "سنګین"), ("Washir", "واشیر"),
    )),
    (("Herat", "هرات"), ("Herat", "هرات"), (
        ("Herat", "هرات"), ("Adraskan", "ادرسکن"), ("Chisht-e Sharif", "چشت شریف"),
        ("Farsi", "فارسي"), ("Ghoryan", "غوریان"), ("Gulran", "ګلران"), ("Guzara", "ګذره"),
        ("Injil", "انجیل"), ("Karukh", "کرخ"), ("Kohsan", "کهسان"), ("Kushk", "کشک"),
        ("Kushk-e Kuhna", "کشک کهنه"), ("Obe", "اوبه"), ("Pashtun Zarghun", "پښتون زرغون"),
        ("Shindand", "شینډنډ"), ("Zinda Jan", "زنده جان"),
    )),
    (("Jowzjan", "جوزجان"), ("Sheberghan", "شبرغان"), (
        ("Sheberghan", "شبرغان"), ("Aqcha", "آقچه"), ("Darzab", "درزاب"), ("Fayzabad", "فیض آباد"),
        ("Khamyab", "خمیاب"), ("Khaniqa", "خانقاه"), ("Khwaja Du Koh", "خواجه دوکوه"),
        ("Mardyan", "مردیان"), ("Mingajik", "منګجک"), ("Qarqin", "قرقین"), ("Qush Tepa", "قوش تپه"),
    )),
    (("Kabul", "کابل"), ("Kabul", "کابل"), (
        ("Kabul", "کابل"), ("Bagrami", "بګرامي"), ("Chahar Asyab", "چهارآسیاب"),
        ("Deh Sabz", "ده سبز"), ("Farza", "فرزه"), ("Guldara", "ګلدره"), ("Istalif", "استالف"),
        ("Kalakan", "کلکان"), ("Khak-e Jabbar", "خاک جبار"), ("Mir Bacha Kot", "میربچه کوټ"),
        ("Musahi", "موسهي"), ("Paghman", "پغمان"), ("Qarabagh", "قره باغ"),
        ("Shakardara", "شکردره"), ("Surobi", "سروبي"),
    )),
    (("Kandahar", "کندهار"), ("Kandahar", "کندهار"), (
        ("Kandahar", "کندهار"), ("Arghandab", "ارغنداب"), ("Arghistan", "ارغستان"),
        ("Daman", "دامان"), ("Dand", "ډنډ"), ("Ghorak", "غورک"), ("Khakrez", "خاکریز"),
        ("Maruf", "معروف"), ("Maiwand", "میوند"), ("Miyanishin", "میانشین"), ("Nesh", "نېش"),
        ("Panjwayi", "پنجوایي"), ("Reg", "ریګ"), ("Shah Wali Kot", "شاه ولي کوټ"),
        ("Shorabak", "شورابک"), ("Spin Boldak", "سپین بولدک"), ("Zhari", "ژړۍ"),
    )),
    (("Kapisa", "کاپیسا"), ("Mahmud Raqi", "محمود راقي"), (
        ("Mahmud Raqi", "محمود راقي"), ("Alasay", "اله سای"), ("Hisa-e Awal-e Kohistan", "حصه اول کوهستان"),
        ("Hisa-e Duwum-e Kohistan", "حصه دوم کوهستان"), ("Koh Band", "کوه بند"), ("Nijrab", "نجراب"),
        ("Tagab", "تګاب"),
    )),
    (("Khost", "خوست"), ("Khost", "خوست"), (
        ("Khost", "خوست"), ("Bak", "باک"), ("Gurbuz", "ګربز"), ("Jaji Maidan", "جاجي میدان"),
        ("Mandozai", "منډوزی"), ("Musa Khel", "موسی خېل"), ("Nadir Shah Kot", "نادرشاه کوټ"),
        ("Qalandar", "قلندر"), ("Sabari", "صبري"), ("Shamal", "شمل"), ("Spera", "سپېره"),
        ("Tani", "تڼي"), ("Tere Zayi", "تېره زی"),
    )),
    (("Kunar", "کونړ"), ("Asadabad", "اسدآباد"), (
        ("Asadabad", "اسدآباد"), ("Bar Kunar", "بر کونړ"), ("Chapa Dara", "چپه دره"),
        ("Chawkay", "چوکۍ"), ("Dangam", "ډانګام"), ("Dara-e Pech", "دره پیچ"),
        ("Ghaziabad", "غازي آباد"), ("Khas Kunar", "خاص کونړ"), ("Marawara", "مروره"),
        ("Narang wa Badil", "نرنګ و بادیل"), ("Nari", "ناړي"), ("Nurgal", "نورګل"),
        ("Shigal", "شیګل"), ("Sheltan", "شلتن"), ("Sirkanay", "سرکانی"), ("Watapur", "واټاپور"),
    )),
    (("Kunduz", "کندز"), ("Kunduz", "کندز"), (
        ("Kunduz", "کندز"), ("Aliabad", "علي آباد"), ("Archi", "ارچي"), ("Chahar Dara", "چهاردره"),
        ("Imam Sahib", "امام صاحب"), ("Khanabad", "خان آباد"), ("Qala-e Zal", "قلعه زال"),
    )),
    (("Laghman", "لغمان"), ("Mihtarlam", "مهترلام"), (
        ("Mihtarlam", "مهترلام"), ("Alingar", "النګار"), ("Alishing", "علیشنګ"),
        ("Bad Pakh", "بادپښ"), ("Dawlat Shah", "دولت شاه"), ("Qarghayi", "قرغه یي"),
    )),
    (("Logar", "لوګر"), ("Pul-e Alam", "پل علم"), (
        ("Pul-e Alam", "پل علم"), ("Azra", "ازره"), ("Baraki Barak", "برکي برک"), ("Charkh", "چرخ"),
        ("Kharwar", "خروار"), ("Khoshi", "خوشي"), ("Mohammad Agha", "محمد آغه"),
    )),
    (("Maidan Wardak", "میدان وردک"), ("Maidan Shahr", "میدان ښار"), (
        ("Maidan Shahr", "میدان ښار"), ("Chak", "چک"), ("Day Mirdad", "دای میرداد"),
        ("Hisa-e Awal-e Behsud", "حصه اول بهسود"), ("Jaghatu", "جغتو"), ("Jalrez", "جلریز"),
        ("Markaz-e Behsud", "مرکز بهسود"), ("Nirkh", "نرخ"), ("Saydabad", "سیدآباد"),
    )),
    (("Nangarhar", "ننګرهار"), ("Jalalabad", "جلال آباد"), (
        ("Jalalabad", "جلال آباد"), ("Achin", "اچین"), ("Bati Kot", "بټي کوټ"), ("Behsud", "بهسود"),
        ("Chaparhar", "چپرهار"), ("Dara-e Nur", "دره نور"), ("Deh Bala", "ده بالا"),
        ("Dur Baba", "دربابا"), ("Goshta", "ګوشته"), ("Hisarak", "حصارک"), ("Kama", "کامه"),
        ("Khogyani", "خوګیاڼي"), ("Kot", "کوټ"), ("Kuz Kunar", "کوز کونړ"), ("Lal Pur", "لعل پور"),
        ("Mohmand Dara", "مومند دره"), ("Nazyan", "نازیان"), ("Pachir wa Agam", "پچیر و اګام"),
        ("Rodat", "رودات"), ("Sherzad", "شېرزاد"), ("Shinwar", "شینوار"), ("Surkh Rod", "سرخ رود"),
    )),
    (("Nimroz", "نیمروز"), ("Zaranj", "زرنج"), (
        ("Zaranj", "زرنج"), ("Chahar Burjak", "چهاربرجک"), ("Chakhansur", "چخانسور"),
        ("Kang", "کنګ"), ("Khash Rod", "خاشرود"),
    )),
    (("Nuristan", "نورستان"), ("Parun", "پارون"), (
        ("Parun", "پارون"), ("Barg-e Matal", "برګ متال"), ("Du Ab", "دوآب"), ("Kamdesh", "کامدیش"),
        ("Mandol", "مندول"), ("Nurgaram", "نورګرام"), ("Wama", "وامه"), ("Waygal", "وایګل"),
    )),
    (("Paktia", "پکتیا"), ("Gardez", "ګردیز"), (
        ("Gardez", "ګردیز"), ("Ahmadabad", "احمدآباد"), ("Ahmad Khel", "احمدخېل"),
        ("Chamkani", "څمکني"), ("Dand wa Patan", "ډنډ و پټان"), ("Gerda Serai", "ګرده سیری"),
        ("Jani Khel", "جاني خېل"), ("Laja Mangal", "لېجه منګل"), ("Mirzaka", "میرزکه"),
        ("Rohani Baba", "روحاني بابا"), ("Sayyid Karam", "سید کرم"), ("Shwak", "شواک"),
        ("Zadran", "زدران"), ("Zazi", "زاځي"), ("Zurmat", "زرمت"),
    )),
    (("Paktika", "پکتیکا"), ("Sharan", "شرنه"), (
        ("Sharan", "شرنه"), ("Barmal", "برمل"), ("Dila", "دیله"), ("Gayan", "ګیان"), ("Gomal", "ګومل"),
        ("Jani Khel", "جاني خېل"), ("Mata Khan", "متاخان"), ("Nika", "نکه"), ("Omna", "اومنه"),
        ("Sar Hawza", "سرحوضه"), ("Surobi", "سروبي"), ("Turwo", "تروو"), ("Urgun", "ارګون"),
        ("Wazakhwa", "وازه خوا"), ("Wor Mamay", "ورمامی"), ("Yahya Khel", "یحیی خېل"),
        ("Yusuf Khel", "یوسف خېل"), ("Zarghun Shahr", "زرغون ښار"), ("Ziruk", "زیړوک"),
    )),
    (("Panjshir", "پنجشېر"), ("Bazarak", "بازارک"), (
        ("Bazarak", "بازارک"), ("Abshar", "آبشار"), ("Anaba", "عنابه"), ("Dara", "دره"),
        ("Khenj", "خنج"), ("Paryan", "پریان"), ("Rukha", "رخه"), ("Shutul", "شتل"),
    )),
    (("Parwan", "پروان"), ("Charikar", "چاریکار"), (
        ("Charikar", "چاریکار"), ("Bagram", "بګرام"), ("Ghorband", "غوربند"),
        ("Jabal Saraj", "جبل السراج"), ("Koh-e Safi", "کوه صافي"), ("Salang", "سالنګ"),
        ("Sayed Khel", "سید خېل"), ("Sheikh Ali", "شیخ علي"), ("Shinwari", "شینواري"),
        ("Surkh-e Parsa", "سرخ پارسا"),
    )),
    (("Samangan", "سمنګان"), ("Aybak", "ایبک"), (
        ("Aybak", "ایبک"), ("Dara-e Suf-e Bala", "دره صوف بالا"), ("Dara-e Suf-e Payin", "دره صوف پایین"),
        ("Feroz Nakhchir", "فیروز نخچیر"), ("Hazrat-e Sultan", "حضرت سلطان"),
        ("Khuram wa Sarbagh", "خرم و سارباغ"), ("Ruyi Du Ab", "روی دوآب"),
    )),
    (("Sar-e Pol", "سرپل"), ("Sar-e Pol", "سرپل"), (
        ("Sar-e Pol", "سرپل"), ("Balkhab", "بلخاب"), ("Gosfandi", "ګوسفندي"),
        ("Kohistanat", "کوهستانات"), ("Sangcharak", "سانچارک"), ("Sayyad", "سیاد"),
        ("Sozma Qala", "سوزمه قلعه"),
    )),
    (("Takhar", "تخار"), ("Taloqan", "تالقان"), (
        ("Taloqan", "تالقان"), ("Baharak", "بهارک"), ("Bangi", "بنګي"), ("Chah Ab", "چاه آب"),
        ("Chal", "چال"), ("Darqad", "درقد"), ("Dasht-e Qala", "دشت قلعه"), ("Farkhar", "فرخار"),
        ("Hazar Sumuch", "هزار سموچ"), ("Ishkamish", "اشکمش"), ("Kalafgan", "کلفګان"),
        ("Khwaja Bahauddin", "خواجه بهاءالدین"), ("Khwaja Ghar", "خواجه غار"), ("Namak Ab", "نمک آب"),
        ("Rustaq", "رستاق"), ("Warsaj", "ورسج"), ("Yangi Qala", "ینګي قلعه"),
    )),
    (("Uruzgan", "اروزګان"), ("Tarinkot", "ترینکوټ"), (
        ("Tarinkot", "ترینکوټ"), ("Chora", "چوره"), ("Dehrawud", "دهراوود"),
        ("Khas Uruzgan", "خاص اروزګان"), ("Shahid-e Hassas", "شهید حساس"),
    )),
    (("Zabul", "زابل"), ("Qalat", "قلات"), (
        ("Qalat", "قلات"), ("Arghandab", "ارغنداب"), ("Atghar", "اتغر"), ("Daychopan", "دایچوپان"),
        ("Kakar", "کاکړ"), ("Mizan", "میزان"), ("Naw Bahar", "نوبهار"), ("Shah Joy", "شاجوی"),
        ("Shamulzayi", "شمولزی"), ("Shinkay", "شینکی"), ("Suri", "سوري"),
        ("Tarnak wa Jaldak", "ترنک و جلدک"),
    )),
)

#: Streets for any town or village: plain descriptive names that do not
#: claim a particular real street.
STREETS: Tuple[Name, ...] = (
    ("Main Road", "اصلي سړک"), ("Bazaar Road", "بازار سړک"),
    ("School Road", "ښوونځي سړک"), ("Mosque Road", "جومات سړک"),
    ("District Road", "د ولسوالۍ سړک"), ("Bazaar Lane", "بازار کوڅه"),
    ("Street 1", "لومړۍ کوڅه"), ("Street 2", "دویمه کوڅه"), ("Street 3", "درېیمه کوڅه"),
    ("Martyrs Street", "شهیدانو کوڅه"),
)

#: Extra streets for a provincial capital, which has these institutions.
CITY_STREETS: Tuple[Name, ...] = (
    ("University Road", "پوهنتون سړک"), ("Hospital Road", "روغتون سړک"),
    ("Maidan Road", "میدان سړک"), ("Flower Sellers Lane", "ګل پلورونکو کوڅه"),
)

#: Real streets of Kabul city, each found under this name in OpenStreetMap
#: (December 2026). They are used only for addresses in Kabul city.
KABUL_STREETS: Tuple[Name, ...] = (
    ("Maiwand Wat", "میوند واټ"), ("Darulaman Road", "دارالامان سړک"),
    ("Jalalabad Road", "جلال آباد سړک"), ("Wazir Akbar Khan Road", "وزیر اکبر خان سړک"),
    ("Microrayan Road", "مکروریان سړک"), ("Company Road", "کمپنۍ سړک"),
    ("Nadir Shah Road", "نادرشاه سړک"), ("Kart-e Naw Road", "د کارته نو سړک"),
    ("Airport Road", "د هوایي ډګر سړک"),
)

_INDEX = {"en_AF": 0, "pa_AF": 1}


def streets(locale: str, table: Tuple[Name, ...] = STREETS) -> List[str]:
    """The street names of ``table`` in ``locale``'s script."""
    return [street[_INDEX[locale]] for street in table]


def tables(locale: str) -> Tuple[List[str], Dict[str, str], Dict[str, List[str]]]:
    """``(provinces, capitals by province, districts by province)`` for ``locale``."""
    i = _INDEX[locale]
    provinces = [province[i] for province, _, _ in PROVINCES]
    capitals = {province[i]: capital[i] for province, capital, _ in PROVINCES}
    districts = {province[i]: [d[i] for d in ds] for province, _, ds in PROVINCES}
    return provinces, capitals, districts


def postcode_tables(locale: str) -> Tuple[Dict[str, Tuple[str, ...]], Dict[Tuple[str, str], Tuple[str, ...]]]:
    """Official postcodes, keyed by names in ``locale``'s script.

    Returns ``(city, district)``: the postcodes of each province's capital,
    by province, and those of each rural district, by (province, district).
    A district with no confirmed official postcode is absent.
    """
    from .postcodes import CITY, DISTRICT

    i = _INDEX[locale]
    city = {province[i]: CITY[province[0]] for province, _, _ in PROVINCES}
    district = {
        (province[i], d[i]): DISTRICT[(province[0], d[0])]
        for province, _, ds in PROVINCES for d in ds[1:]
        if (province[0], d[0]) in DISTRICT
    }
    return city, district
