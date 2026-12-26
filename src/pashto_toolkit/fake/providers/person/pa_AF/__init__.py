"""Afghanistan Pashto locale (``pa_AF``).

Personal names in Pashto script: male and female given names, family names,
honorifics, plus Latin-transliterated pools used to build usernames and email
addresses.
"""

import re

from .. import Provider as PersonProvider
from ..en_AF import Provider as _Latin

#: Gender values username() understands, in either script and either
#: spelling of ی.
_FEMALE = ("F", "female", "ښځینه", "ښځينه")
_MALE = ("M", "male", "نارینه", "نارينه")


class Provider(PersonProvider):
    # ------------------------ PREFIXES ------------------------
    # Pashto honorifics / titles for male and female names
    # د نارینه او ښځینه نومونو لپاره پښتو لقبونه / احترامتي ټکي

    prefixes_male = [
        "مولوي", "الحاج", "قاري", "سردار", "خان", "حاجي",
        "ملا", "استاد", "سید", "ملک",
    ]

    # Pashto family-name endings, used by suffix(). Written separately here;
    # in a full name they are normally joined to the stem.
    suffixes = [
        "زی", "خېل", "وال", "زاده", "مل", "یار", "ګل", "الدین",
    ]

    prefixes_female = [
        "آغلې", "محترمه", "بي بي", "میرمن", "ډاکټرې",
    ]

    pashto_male_first_names = [
        "احمد", "محمد", "عبدالله", "نورالله", "خالد", "رحیم",
        "فرید", "ناصر", "جمال", "طارق", "ولي", "یوسف",
        "ظاهر", "بشیر", "داود", "فیصل", "ګل", "حمید",
        "اسماعیل", "جاوید", "کریم", "لطیف", "مسعود", "نور",
        "عمر", "قادر", "رشید", "صافي", "طالب", "واحد",
        "بریالی", "سپین", "تور", "زمرد", "وزیر", "میران",
        "سنجر", "امان الله", "عزیز", "احسان", "فهیم", "غلام",
        "حبیب", "ابراهیم", "جلال", "کبیر", "لطف الله", "منصور",
        "نعیم", "عبید", "پاچا", "قیس", "رحمت", "ستار",
        "تواب", "ویس", "یعقوب", "عطاالله", "بسم الله", "چمن",
        "دستګیر", "عزت", "فروز", "غوث", "حافظ", "عنایت",
        "جهان", "خلیل", "لال", "متین", "نظر", "قربان",
        "سامی", "طاهر", "وکیل", "یار", "زمان", "امین",
        "باز", "چنار", "احسان الله", "فضل", "ګلزار", "الیاس",
        "جمعه", "لاله", "نیک", "امید", "رحمن", "صادق",
        "وفادار", "یونس", "زبیر", "عاشق", "بدر", "چراغ",
        "دریا", "عید", "فیض", "ګوهر", "حکیم", "اقبال",
        "جمیل", "لیاقت", "مؤمن", "نواب", "عبیدالله", "پیمان",
        "قاسم", "رفیق", "تاج", "عثمان", "وطن", "زرداد",
        "اسد", "بهرام", "دوست", "ایباد", "فتح", "غوث الدین",
        "هدایت", "اسحاق", "جواد", "کمال", "پرویز", "قدرت",
        "رحیم الله", "صابر", "توفیق", "وداد", "وهاب", "یحیی",
        "زلمی", "ایمل", "بابر", "فرهاد", "ګلبدین", "عرفان",
        "جهانګیر", "رحمت الله", "ساحل", "وسیف", "ولي الله", "زکی",
        "عارف", "بلال", "چمن الله", "فضل الله", "جمشید", "خلیل الله",
        "لطیف الله", "نظیر", "سمیع الله", "تاج الدین", "وارث", "یاسین",
        "ذبیح", "اسلم", "خیرالله", "سپین ګل", "تور ګل", "سپین زر",
        "اباسین", "علي", "عالم", "عالم زیب", "امو", "اندام",
        "انګار", "ارمغان", "ارمان", "ارسلان", "آرین", "اسفند",
        "اسفندیار", "اتل", "اتڅک", "اورنګ", "اول میر", "ازلان",
        "ازمری", "بابک", "بابرک", "باچا", "بادام", "بهره مند",
        "بهرور", "بخت", "بخت روان", "ختور", "بلاڅ", "بلی",
        "برلاس", "بریال", "بصیر", "باټور", "بازګر", "بازیر",
        "بهروذ", "بېلتون", "چارګل", "ډګر", "دراب", "درمان",
        "دروېش", "دریاب", "دولت", "دوړ", "دیار", "دلاور",
        "درون", "ایلام", "فرهنګ", "فریدون", "ګهېز", "ګېډی",
        "غېرت", "غښتالی", "غمی", "غرڅنی", "غټول", "غزن",
        "غزین", "غورزنګ", "غونچه ګل", "غورغشت", "غوربت", "ګران",
        "ګلباز", "ګل جان", "ګل مست", "ګل رنګ", "ګل یار", "ګل زمان",
        "ګلاب", "هسک", "هېلمند", "هېواد", "حکم", "جانان",
        "جنت ګل", "جنډول", "کاکی", "کارمل", "کاروان", "ښایسته",
        "خاک", "خالو", "خاندور", "خیالی", "خوږ", "خوشال",
        "خوش دل", "خوزون", "خیبر", "کوچی", "کوشان", "لاجبر",
        "لښکر", "لعل", "لونګ", "لونګین", "لمر", "لېوال",
        "میړانی", "میوند", "ملنګ", "ملوک", "مالیار", "منان",
        "منګل", "مرغوز", "مرجان", "مړوند", "مشال", "مهتر",
        "منت بار", "میرویس", "میرزل", "موهمبر", "محمود", "ننګ",
        "ننګیالی", "نومیالی", "نفېل", "اولس", "اولس یار", "پېمان",
        "پامیر", "پاڅون", "پتنګ", "پاتمن", "پټوال", "پتیال",
        "پیوستون", "پېلابو", "پېرزو", "پور دل", "پونده", "سپرلی",
        "قجیر ګل", "قلندر", "رحم دل", "رنګین", "ړیدی", "ریشتین",
        "روشان", "روښان", "رستم", "سباون", "سادین", "سهیم",
        "سېفور", "سالار", "سمندر", "سمون", "سمسور", "سنګر",
        "سنګین", "سنګرېز", "سرابن", "سرباز", "سرتور", "سائل",
        "سیلاب", "سېلاني", "شاه سوار", "شاه زر", "شمال", "شمشاد",
        "شیر", "شیر دل", "شین ګل", "شیندي ګل", "شینو", "شپول",
        "شپون", "شجاع", "صبغت الله", "صفت", "سکندر", "سهراب",
        "سپېڅلی", "ستوری", "سور ګل", "سوئېل", "تعبان", "تنیم",
        "تړون", "طاووس", "ټیري", "طوفان", "ټولواک", "توریال",
        "توران", "توریالی", "ودان", "وېس", "واکدار", "واکمن",
        "یمه", "یون", "زعفران", "ځلان", "ځلاند", "زپران",
        "زر ګل", "زرولي", "زرک", "زرم", "زرنګ", "زربت",
        "زرداب", "زرګر", "زرغون", "زړور", "زړګی", "زرین",
        "زرکاڼی", "زرلېش", "زرمست", "زرنوش", "زریاب", "زوار",
        "ژور", "زیار", "زیار مل", "زیګر", "زمرک", "زمری",
        "زورک", "زورور", "ځواک", "ژوندون",
    ]

    pashto_female_first_names = [
        "مریم", "فاطمه", "زهرا", "لیلی", "نادیه", "صبرینه",
        "ثریا", "پروین", "شکریه", "فرشته", "هادیه", "جمیله",
        "کمیله", "نرګس", "رضیه", "صافیه", "تمنا", "وجیهه",
        "یاسمین", "زرمنه", "ګلالۍ", "سپین ګل", "تورپېکۍ", "وږمه",
        "شمسیه", "نغمه", "مشعل", "سنګه", "زرغونه", "عایشه",
        "چمن", "دل افروز", "ایمان", "فرحناز", "ګل", "هدیه",
        "ارم", "جهان آرا", "خدیجه", "لال زری", "مهناز", "نبیله",
        "عذرا", "پروانه", "قمر", "رحیله", "سحر", "تبسم",
        "عظمی", "ویدا", "وحیده", "یلدا", "زینب", "افسانه",
        "بخت", "دردانه", "فوزیه", "ګلشن", "حوا", "عفت",
        "کلثوم", "معصومه", "نجیبه", "پلوشه", "کبرا", "رحیمه",
        "سکینه", "طاهره", "عروج", "وجمه", "یاسره", "زرقا",
        "عقیله", "بشری", "چنار", "دل ربا", "ایشل", "فریال",
        "ګلنار", "هینا", "جوهره", "لمر", "منیره", "نسرین",
        "پریسا", "قدسیه", "صدف", "تسلیمه", "امیره", "وسیله",
        "وزیره", "یمنه", "ذبیحه", "انیسه", "بهار", "دریا",
        "الهام", "فرخنده", "ګلرخ", "حرا", "اقراء", "لیلمه",
        "مهره", "نازیه", "پری", "صائمه", "بانو", "چمن آرا",
        "دلشاد", "فرزانه", "ګلبانو", "هما", "جنت", "کشمله",
        "مهوش", "امیمه", "قمریه", "روشنه", "صغری", "تارا",
        "الفت", "عالیه", "دلبر", "فهیمه", "ګلبهار", "جویریه",
        "خالده", "مهیره", "نسیم", "امیده", "پری زاد", "رخساره",
        "صبا", "تسنیم", "عروسه", "وسیمه", "زارین", "امینه",
        "عنبرین", "انګېزه", "اریانه", "بدري", "بختوره", "بلبله",
        "بنفشه", "برساله", "روښانه", "بریښنا", "ډیوه", "درخانۍ",
        "ګبینه", "ګلۍ", "غټوله", "غوټۍ", "غونچه", "ګرانه",
        "بانو ګل", "لښته", "ګل مکۍ", "مینه", "ګل پاڼه", "څانګه",
        "ورین", "ګلچین", "هاله", "هیلۍ", "هلیه", "حنه",
        "هوسۍ", "کشماله", "ښایسته", "ښاپېرۍ", "ښارو", "خاټول",
        "ښکلې", "خوږه", "کونتره", "لیلۍ", "لیلومه", "لخته",
        "للمه", "زاري", "لمبه", "لونګه", "لیمه", "ماه جبین",
        "ماه نور", "نور ماه", "ځاله", "ملالۍ", "ملغلره", "مکۍ",
        "مرچکۍ", "مسکا", "ننګیالۍ", "نارنجه", "نتکۍ", "نازنینه",
        "نازدانه", "نازو", "نیازمینه", "اوربخته", "اورژاله", "پاڼه",
        "پرغونډه", "پشمینه", "پتاسه", "پېغره", "پرخه", "پوخله",
        "رڼا", "رایان", "ریښمینه", "ریښتینه", "روشینه", "سندره",
        "سنګینه", "سینزله", "لالۍ", "شمیره", "شمله", "شاندانه",
        "شانزۍ", "شاپېرۍ", "شاستۍ", "شازمینه", "شېرین", "شینکۍ",
        "شینوګۍ", "شوغله", "سیلۍ", "سپرغۍ", "سپوږمۍ", "ستورۍ",
        "تعبانه", "تلوسه", "اوګۍ", "ودانه", "وجیه", "ورده",
        "واورینه", "وړنګه", "ورېشمین", "زېن", "زېتونه", "زکیه",
        "ژاله", "ځالنده", "بي بي زره", "زره بي بي", "زرمینه", "زرورین",
        "زرینه", "زریش", "زرکه", "زرلښته", "زرسانګه", "زرتاج",
        "ژالۍ", "زحل", "انار", "آرا", "بله نشته", "بزیره",
        "بي بي روښانه", "غورشکه", "ګورګوره", "ګل بانو", "ګل غوټۍ", "ګل لښته",
        "ګل مینه", "ګل څانګه", "ګل ورین", "خوش بخته", "لال زاري", "ماه ځاله",
        "مینا", "منوره", "اوربله", "پریورش", "سلګۍ", "شاه لالۍ",
        "سپلمۍ", "سپېڅلې", "تل وسه", "تنیمه", "ځلوبه", "زر بي بي",
        "زر مسته", "زرشاله", "سحر ګل", "سنوبر",
    ]

    last_names = [
        "دراني", "پوپلزی", "بارکزی", "الکوزی", "اڅکزی", "غلجي",
        "هوتک", "توخي", "ناصر", "خروټي", "سلېمان خېل", "علي خېل",
        "ابراهیم خېل", "یوسفزی", "مومند", "افریدي", "شینواري", "محسود",
        "وزیر", "داور", "بانوڅي", "خټک", "اورکزی", "ترین",
        "کاکړ", "ماندر", "شرني", "منګل", "زدران", "چمکني",
        "تاني", "احمدزی", "نورزی", "لودهي", "مروټ", "نیازي",
        "سور", "اندړ", "ګګیاڼي", "خلیل", "داودزی", "بابي",
        "ګدون", "ملاګوري", "اتمان خېل", "توري", "بنګښ", "ساپي",
        "جاجي", "خوګیاڼي", "وتر", "پڼي", "ستوري", "مرکي",
        "لوني", "احمدي", "رحیمي", "عزیزي", "نورستاني", "زند",
        "اشرف", "کندهاري", "میر", "قریشي", "سعید", "ګل",
        "صافي", "شیراني", "کریم", "احمدزاده", "شاه", "بهادر",
        "حکیم", "جهانګیر", "ظاهر", "جلال", "لطیف", "بابر",
        "فاروق", "عمر", "قاسم", "جمال", "فرید", "لاله",
        "ګوهر", "ګلزار", "بشیر", "نور", "شیرزاد", "مومن",
        "طالب", "امین", "فقیر", "امیر", "زمان", "یوسف",
        "احمدشاه",
    ]

    # ================ Email section =====================
    # Usernames and email addresses are Latin, so they draw on the en_AF
    # transliterated pools rather than a copy of them.
    last_names_email = _Latin.last_names
    male_first_names = _Latin.pashto_male_first_names + _Latin.tajik_male_first_names
    female_first_names = _Latin.pashto_female_first_names + _Latin.tajik_female_first_names

    domains = [
        "gmail.com", "yahoo.com", "outlook.com", "afghanmail.com", "mail.com"
    ]

    # ---------- BASIC PARTS ----------
    def _slug_name(self, name):
        """``"Tahir Dawlatzai"`` -> ``"tahir.dawlatzai"``, or ``""``.

        Returns empty when the name has no Latin letters to work from, which
        is the case for a name in Pashto script.
        """
        if not name:
            return ""
        parts = [self._slug(part) for part in str(name).split()]
        parts = [p for p in parts if len(p) >= 2]
        if not parts:
            return ""
        return ".".join(parts[:2]) if len(parts) > 1 else parts[0]

    @staticmethod
    def _slug(value: str) -> str:
        """Strip a name down to the characters an address may contain.

        Several names are two words ("Bakht Awar"), which previously left a
        space inside the generated email address.
        """
        return re.sub(r"[^a-z0-9]+", "", value.lower())

    def username(self, gender=None, name=None):
        """Afghan-style username, transliterated so it is address-safe.

        ``name`` lets a caller tie the username to a person they already
        generated. It only works for a Latin name: a ``pa_AF`` display name is
        in Pashto script, which has no transliteration table here, so one is
        drawn from the Latin pools instead. See ``en_AF`` for names that do
        carry through.
        """
        from_name = self._slug_name(name)
        if from_name:
            return f"{from_name}{self.generator.random.randint(1, 999)}"

        if gender in _FEMALE:
            pool = self.female_first_names
        elif gender in _MALE:
            pool = self.male_first_names
        else:
            pool = self.male_first_names + self.female_first_names

        first = self._slug(self.generator.random.choice(pool))

        last = self._slug(self.generator.random.choice(self.last_names_email))
        number = str(self.generator.random.randint(1, 999))
        return f"{first}.{last}{number}"

    def user_name(self, gender=None, name=None):
        """Standard formatter name for :meth:`username`."""
        return self.username(gender, name)

    def email(self, gender=None, name=None):
        """Full email address. ``name`` ties it to a person already made."""
        return f"{self.username(gender, name)}@{self.generator.random.choice(self.domains)}"

        # =================End of the email section ==============

    def first_name_male(self):
        first = self.generator.random.choice(self.pashto_male_first_names)
        return first

    def first_name_female(self):
        firstFemale = self.generator.random.choice(self.pashto_female_first_names)
        return firstFemale

    def last_name(self):
        last = self.generator.random.choice(self.last_names)
        return last

    def first_name(self):
        if self.generator.random.random() < 0.5:
            return self.first_name_male()
        return self.first_name_female()

    # ---------- FULL NAME ----------

    #: Share of generated full names that carry an honorific.
    honorific_probability = 0.25

    def name(self):
        if self.generator.random.random() < 0.5:
            first, prefixes = self.first_name_male(), self.prefixes_male
        else:
            first, prefixes = self.first_name_female(), self.prefixes_female

        parts = []
        # Several words are both a title and a given name, so a name whose
        # given name is already a title must not take another one in front,
        # or it comes out as "بی بی بی بی ..." / "Agha Wazir ...".
        if self.generator.random.random() < self.honorific_probability and not self._is_honorific(first):
            parts.append(self.generator.random.choice(prefixes))
        parts += [first, self.last_name()]
        return " ".join(parts)

    def _is_honorific(self, name):
        """True when the given name is, or begins with, a title.

        Titles can be two words (``بي بي``), so a whole-word prefix match is
        used rather than comparing the first word alone.
        """
        titles = set(self.prefixes_male) | set(self.prefixes_female)
        return any(name == title or name.startswith(title + " ") for title in titles)

    def name_male(self):
        return f"{self.first_name_male()} {self.last_name()}"

    def name_female(self):
        return f"{self.first_name_female()} {self.last_name()}"
