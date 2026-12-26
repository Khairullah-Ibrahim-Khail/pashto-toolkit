import re

from .. import Provider as PersonProvider

"""
Afghanistan locale in English transliteration (en_AF)

This package provides Afghan Pashto and Tajik personal names written in English
transliteration, including support for male and female first names, last names,
prefixes, and suffixes.
"""


class Provider(PersonProvider):
    prefixes_male = [
        "Mir", "Sardar", "Malik", "Khan", "Haji", "Mullah",
        "Ustad", "Mawlawi", "Sheikh", "Mufti", "Qazi", "Hafiz",
        "Al-Haj", "Sayyid", "Mirza", "Pir", "Ghazi", "Sahib",
        "Agha",
    ]
    prefixes_female = [
        "Mairman", "Aghele", "Bibi", "Muhtarama",
    ]

    suffixes = [
        "zai", "khel", "wal", "dost", "ullah", "uddin",
        "bakhsh", "yar", "jan", "dad", "zada", "niaz",
        "mand", "baz", "war", "dil", "gul", "noor",
        "bahar", "shah", "khan", "malik", "sardar", "wazir",
        "amir",
    ]

    pashto_male_first_names = [
        "Ahmad", "Mohammad", "Abdullah", "Noorullah", "Khalid", "Rahim",
        "Farid", "Nasir", "Jamal", "Tariq", "Wali", "Yusuf",
        "Zahir", "Bashir", "Faisal", "Gul", "Hamid", "Ismail",
        "Javed", "Karim", "Latif", "Massoud", "Noor", "Omar",
        "Qadir", "Rashid", "Safi", "Talib", "Wahid", "Baryalai",
        "Spin", "Tor", "Zmarak", "Wazir", "Miran", "Sangar",
        "Amanullah", "Aziz", "Dawood", "Ehsan", "Fahim", "Ghulam",
        "Habib", "Ibrahim", "Jalal", "Kabeer", "Lutfullah", "Mansoor",
        "Naim", "Obaid", "Pacha", "Qais", "Rahmat", "Sattar",
        "Tawab", "Wais", "Yaqub", "Ataullah", "Bismillah", "Chaman",
        "Dastagir", "Ezat", "Farooz", "Ghaus", "Hafiz", "Inayat",
        "Jahan", "Khalil", "Lal", "Matin", "Nazar", "Qurban",
        "Sami", "Tahir", "Ubaid", "Vakil", "Yar", "Zaman",
        "Amin", "Baz", "Chinar", "Dilawar", "Ehsanullah", "Fazal",
        "Gulzar", "Ilyas", "Juma", "Lala", "Nek", "Omid",
        "Rahman", "Sadiq", "Vafadar", "Younis", "Zubair", "Aashiq",
        "Badar", "Chiragh", "Darya", "Eid", "Faiz", "Gohar",
        "Hakim", "Iqbal", "Jamil", "Liaqat", "Momin", "Nawab",
        "Obaidullah", "Paiman", "Qasim", "Rafiq", "Taj", "Usman",
        "Watan", "Zardad", "Asad", "Bahram", "Dost", "Ebad",
        "Fateh", "Ghausuddin", "Hidayat", "Ishaq", "Jawad", "Kamal",
        "Parwiz", "Qudrat", "Rahimullah", "Sabir", "Tawfiq", "Wahab",
        "Yahya", "Zalmai", "Aimal", "Babar", "Emal", "Farhad",
        "Gulbuddin", "Irfan", "Jahangir", "Rahmatullah", "Sahil", "Ubaidullah",
        "Vasef", "Waliullah", "Zaki", "Arif", "Bilal", "Chamanullah",
        "Fazlullah", "Jamshed", "Khalilullah", "Latifullah", "Nazir", "Samiullah",
        "Tajuddin", "Waris", "Yasin", "Zabih", "Aslam", "Hafizullah",
        "Inayatullah", "Aminullah", "Abasin", "Ali", "Alam", "Alamzeb",
        "Amail", "Amu", "Andam", "Angar", "Armaghan", "Arman",
        "Arsalan", "Aryan", "Asfand", "Asfandyar", "Atal", "Atsak",
        "Aurang", "Awalmir", "Azlan", "Azmaray", "Babak", "Babrak",
        "Bacha", "Badam", "Bahramand", "Bahrawar", "Bakht", "Bakht Rawan",
        "Bakht Awar", "Balach", "Balay", "Barlas", "Baryal", "Baseer",
        "Batoor", "Bazgar", "Bazir", "Behroz", "Beltoon", "Beroj",
        "Chargul", "Dagar", "Darab", "Darman", "Darwesh", "Daryab",
        "Daulat", "Dawar", "Diar", "Droon", "Elam", "Farhang",
        "Farihund", "Gahez", "Gedi", "Ghairat", "Ghakhtalay", "Ghamay",
        "Ghatool", "Ghazan", "Ghazin", "Ghorzang", "Ghurghusht", "Gorbat",
        "Gul Baz", "Gul Jan", "Gul Mast", "Gul Rang", "Gul Yar", "Gul Zaman",
        "Gulab", "Hask", "Helmand", "Hewand", "Hukam", "Janan",
        "Janat Gul", "Jandol", "Kakay", "Karmal", "Karwan", "Khaista",
        "Khak", "Khalo", "Khandawar", "Khog", "Khushal", "Khushdil",
        "Khwazun", "Khyber", "Kochai", "Kushan", "Lajbar", "Lashkar",
        "Lawang", "Lawangin", "Lmar", "Liwal", "Mairanay", "Maiwand",
        "Malang", "Malook", "Malyar", "Manan", "Mangal", "Marghoz",
        "Marjan", "Marwand", "Mashal", "Mehtar", "Minatbar", "Mirwais",
        "Mirzal", "Mohambar", "Nang", "Nangial", "Noomyalay", "Nufail",
        "Olas", "Olasyar", "Pamir", "Pasoon", "Patang", "Patman",
        "Patwal", "Patyal", "Paywastun", "Pelabo", "Perzo", "Pordal",
        "Psarlay", "Qajeer Gul", "Qalandar", "Rahamdil", "Rangeen", "Reday",
        "Reshteen", "Roshan", "Rustam", "Sabawoon", "Sadin", "Sahim",
        "Saifur", "Salar", "Samandar", "Samoon", "Samsor", "Sangin",
        "Sangrez", "Sarban", "Sarbaz", "Sartor", "Sayel", "Selab",
        "Selani", "Shahsawar", "Shahzar", "Shamal", "Shamshad", "Sher",
        "Sherdil", "Sherin", "Shin Gul", "Shindi Gul", "Shino", "Shpol",
        "Shpoon", "Shuja", "Sibghatullah", "Sifat", "Sikandar", "Sohrab",
        "Sparlay", "Spetselay", "Spin Gul", "Spinzar", "Storay", "Sur Gul",
        "Suweil", "Syal", "Taban", "Tanim", "Taroon", "Tawas",
        "Teri", "Tofan", "Tolwak", "Tor Gul", "Toryal", "Turan",
        "Turialai", "Wadaan", "Wakdar", "Wakman", "Yama", "Yaqut",
        "Yoon", "Zafran", "Zalaan", "Zaland", "Zapran", "Zar Gul",
        "Zarwali", "Zarak", "Zaram", "Zarang", "Zarbat", "Zardab",
        "Zargar", "Zarghun", "Zarhawar", "Zarhgay", "Zarin", "Zarkanay",
        "Zarlesh", "Zarmast", "Zarnosh", "Zaryab", "Zawar", "Zgard",
        "Ziar", "Ziarmal", "Zigar", "Zmaray", "Zorak", "Zorawar",
        "Zwak", "Zwandun", "Ugay",
    ]

    pashto_female_first_names = [
        "Mariam", "Fatima", "Zahra", "Laila", "Nadia", "Sabrina",
        "Soraya", "Parwin", "Shukria", "Fereshta", "Hadia", "Jamila",
        "Kamila", "Nargis", "Razia", "Safia", "Tamanna", "Wajiha",
        "Yasmin", "Zarmina", "Gulalai", "Torpekai", "Wazhma", "Shamsia",
        "Naghma", "Mishal", "Sanga", "Zarghuna", "Aisha", "Chaman",
        "Dilafroz", "Emaan", "Farahnaz", "Gul", "Iram", "Jahanara",
        "Khadija", "Lalzari", "Mahnaz", "Nabila", "Ozra", "Parwana",
        "Qamar", "Rahila", "Sahar", "Tabasum", "Uzma", "Vida",
        "Wahida", "Yalda", "Zainab", "Afsana", "Bakht", "Durdana",
        "Fauzia", "Gulshan", "Hawa", "Iffat", "Kalsoom", "Masooma",
        "Najiba", "Palwasha", "Kubra", "Rahima", "Sakina", "Tahira",
        "Urooj", "Wajma", "Yasira", "Zarqa", "Aqila", "Bushra",
        "Chinar", "Dilruba", "Eshal", "Faryal", "Gulnar", "Jawhara",
        "Lamar", "Munira", "Nasreen", "Parisa", "Qudsia", "Sadaf",
        "Taslima", "Umaira", "Vasila", "Wazira", "Yumna", "Zeba",
        "Anisa", "Bahar", "Darya", "Elham", "Farkhunda", "Gulrukh",
        "Hira", "Iqra", "Joya", "Lailuma", "Mahro", "Nazia",
        "Pari", "Saima", "Zulekha", "Arooj", "Bano", "Chamanara",
        "Dilshad", "Farzana", "Gulbanu", "Huma", "Jannat", "Kashmala",
        "Laili", "Mahwish", "Omaima", "Qamaria", "Roshna", "Sughra",
        "Tara", "Ulfat", "Zara", "Aalia", "Dilbar", "Fahima",
        "Gulbahar", "Hina", "Javeria", "Khalida", "Mahira", "Naseem",
        "Omaidah", "Parizad", "Rukhsana", "Saba", "Tasneem", "Uroosa",
        "Vasima", "Zareen", "Amina", "Afia", "Badrai", "Diwa",
        "Gabina", "Hala", "Mahjabin", "Orbakhta", "Ranrha", "Tabana",
        "Ugay", "Wadaana", "Gharsanay", "Ghunchagul", "Khagalay", "Khialay",
        "Powneda", "Sahar Gul", "Sanobar", "Ambrin", "Angeza", "Ara",
        "Aryana", "Bakht Awara", "Balbala", "Banafsha", "Barsala", "Bazira",
        "Benazira", "Bibi Rokhana", "Brekhna", "Durkhanai", "Galai", "Ghatola",
        "Ghorashka", "Ghotai", "Ghuncha", "Gorgora", "Grana", "Gul Bano",
        "Gul Ghotai", "Gul Lakhta", "Gul Makai", "Gul Mina", "Gul Panrha", "Gul Sangha",
        "Gul Warin", "Gulchin", "Helai", "Hila", "Husay", "Khaperai",
        "Khatol", "Khkulay", "Khush Bakhta", "Khwaga", "Kontara", "Lakhta",
        "Lalma", "Lamba", "Lawanga", "Lema", "Mahnur", "Mahzala",
        "Malalai", "Malghalara", "Mina", "Munawara", "Murchakai", "Muska",
        "Narenja", "Natkai", "Nazanina", "Nazdana", "Nazo", "Niazmina",
        "Orbala", "Orzala", "Panra", "Parghunda", "Pariwash", "Parkha",
        "Pashmina", "Patasa", "Peghra", "Perkha", "Pokha", "Rekhmina",
        "Reshtina", "Roshina", "Salgay", "Sandara", "Sangina", "Selai",
        "Senzela", "Shahay", "Shahlalai", "Shamla", "Shandana", "Shaperai",
        "Shastai", "Shazmina", "Shinkai", "Shinogai", "Shughla", "Spezala",
        "Spozmai", "Talwasa", "Tanima", "Tor Pikai", "Wagma", "Wajia",
        "Warda", "Wawrina", "Wranga", "Wreshmin", "Zaituna", "Zakia",
        "Zala", "Zalanda", "Zaloba", "Zamba", "Zar Bibi", "Zar Masta",
        "Zar Mina", "Zar Wareen", "Zarbaha", "Zareena", "Zareesh", "Zarka",
        "Zar Lakhta", "Zar Sanga", "Zarshala", "Zartaj", "Zhala", "Zhalai",
        "Zohal", "Shanzai", "Spalmay", "Sparghai", "Bala Nashta", "Anar",
    ]

    tajik_male_first_names = [
        "Babur", "Jamshid", "Nadir",
        "Hassan", "Jafar", "Mahdi", "Mustafa", "Said", "Samir",
        "Ghaffar", "Iskandar", "Kamran", "Nemat", "Safar", "Zafar",
        "Anwar", "Bakhtiar", "Firuz", "Hamza", "Karam", "Fayz",
        "Ghiyas", "Hadi", "Muhsin", "Nasim", "Rauf", "Sabur",
        "Tawhid", "Ubayd", "Wajid", "Zayn", "Hikmat", "Akbar",
    ]

    tajik_female_first_names = [
        "Shabnam", "Nahid", "Gohar", "Nafisa", "Mursal", "Habiba",
        "Saida",
    ]

    last_names = [
        "Khan", "Ahmadzai", "Mohammadi", "Karimi", "Hussaini", "Rahmani",
        "Sadiqi", "Yousafzai", "Popal", "Ghilzai", "Durrani", "Barakzai",
        "Noori", "Alkozai", "Stanikzai", "Zazai", "Wardak", "Kharoti",
        "Hotak", "Taraki", "Ahmadi", "Alami", "Balkhi", "Danish",
        "Ebrahimi", "Faruqi", "Ghani", "Hakimi", "Ibrahimi", "Jami",
        "Arsalai", "Atmar", "Azizi", "Bakhtari", "Charkhi", "Dost",
        "Ehsas", "Faqiri", "Gul", "Haidari", "Ismail", "Jabarkhel",
        "Kakar", "Lodin", "Mangal", "Niazi", "Omar", "Paktin",
        "Qaderi", "Rasuli", "Safi", "Tani", "Umar", "Wafa",
        "Yaftali", "Zadran", "Achakzai", "Babrakzai", "Chamkani", "Dawlatzai",
        "Esmat", "Fahim", "Ghafor", "Habibi", "Ishaqzai", "Jalalzai",
        "Kandahari", "Lakanwal", "Mahmood", "Nazar", "Obaidullah", "Parwani",
        "Rohani", "Sangin", "Tarakai", "Usmani", "Waziri", "Yaqubi",
        "Zabuli", "Afridi", "Bangash", "Daudzai", "Eid", "Farooz",
        "Ghalib", "Hassanzai", "Ibrahimkhel", "Khattak", "Lashkari", "Marwat",
        "Orakzai", "Qandahari", "Rahim", "Shinwari", "Turi", "Uthmanzai",
        "Wazir", "Yousuf", "Zakhil", "Amin", "Babar", "Chaman",
        "Dawood", "Farooq", "Ghaznavi", "Habibullah", "Ilyas", "Jamal",
        "Khalil", "Latif", "Miran", "Nek", "Obaid", "Pacha",
        "Qais", "Rahimullah", "Taj", "Ubaid", "Vakil", "Wali",
        "Yar", "Zaman", "Aminullah", "Baz", "Chinar", "Dilawar",
        "Ehsanullah", "Fazal", "Gulzar", "Juma", "Lala", "Omid",
        "Qader", "Rahman", "Sadiq", "Talib", "Vafadar", "Younis",
        "Zubair", "Aashiq", "Badar", "Chiragh", "Darya", "Faiz",
        "Gohar", "Hakim", "Iqbal", "Jamil", "Liaqat", "Momin",
        "Nawab", "Paiman", "Qasim", "Rafiq", "Usman", "Watan",
        "Zardad", "Asad", "Bahram", "Ebad", "Fateh", "Ghausuddin",
        "Hidayat", "Ishaq", "Jawad", "Kamal", "Nur", "Parwiz",
        "Qudrat", "Sabir", "Tawfiq", "Wahab", "Yahya", "Zalmai",
        "Aimal", "Emal", "Farhad", "Gulbuddin", "Irfan", "Jahangir",
        "Khalid", "Lal", "Rahmatullah", "Sahil", "Tahir", "Ubaidullah",
        "Vasef", "Waliullah", "Zaki", "Arif", "Bilal", "Chamanullah",
        "Daud", "Ehsan", "Fazlullah", "Ibrahim", "Jamshed", "Khalilullah",
        "Latifullah", "Nazir", "Qurban", "Samiullah", "Tajuddin", "Waris",
        "Yasin", "Zabih", "Aslam", "Bismillah", "Ghaus", "Hafizullah",
        "Inayatullah", "Jahan", "Matin", "Sami", "Herati", "Kabuli",
        "Nangarhari", "Panjshiri", "Wardaki", "Badakhshi", "Alavi", "Bahrami",
        "Emami", "Farahi", "Gulistani", "Hashemi", "Jafari", "Kazemi",
        "Nasiri", "Omidi", "Rahimi", "Wahidi", "Zamani", "Abidi",
        "Barani", "Gharibi", "Hosseini", "Jalali", "Nadiri", "Rashidi",
        "Wahdat", "Zahedi", "Abbasi", "Dehqani", "Fouladi", "Hamidi",
        "Mojaddedi", "Nabawi", "Ranjbar", "Saberi", "Waseqi", "Yasini",
        "Zand", "Ashna", "Bahar", "Khorasani", "Rostami", "Imani",
        "Nazari", "Safari", "Zarif", "Amini", "Eskandari", "Hekmat",
        "Javid", "Pouya", "Qahraman", "Rashid", "Sajjadi", "Wafai",
        "Akbari", "Fazeli", "Jalili", "Wafadar",
    ]

    # ================ Email section =====================
    domains = [
        "gmail.com", "yahoo.com", "outlook.com", "afghanmail.com", "mail.com"
    ]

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
        """Afghan-style username.

        ``name`` ties the username to a person already generated, so a record
        can be internally consistent: "Tahir Dawlatzai" gives
        ``tahir.dawlatzai42``. ``en_AF`` names are Latin, so this always works.
        """
        from_name = self._slug_name(name)
        if from_name:
            return f"{from_name}{self.generator.random.randint(1, 999)}"

        if gender in ("F", "female"):
            first = self._slug(self.generator.random.choice(self.pashto_female_first_names))
        elif gender in ("M", "male"):
            first = self._slug(self.generator.random.choice(self.pashto_male_first_names))
        else:
            pool = self.pashto_male_first_names + self.pashto_female_first_names
            first = self._slug(self.generator.random.choice(pool))

        last = self._slug(self.generator.random.choice(self.last_names))
        number = str(self.generator.random.randint(1, 999))
        return f"{first}.{last}{number}"

    def user_name(self, gender=None, name=None):
        """Standard formatter name for :meth:`username`."""
        return self.username(gender, name)

    def email(self, gender=None, name=None):
        """Full email address. ``name`` ties it to a person already made."""
        return f"{self.username(gender, name)}@{self.generator.random.choice(self.domains)}"

    # =================End of the email section ==============

    # ---------- BASIC PARTS ----------

    def first_name_male(self):
        return self.generator.random.choice(self.pashto_male_first_names + self.tajik_male_first_names)

    def first_name_female(self):
        return self.generator.random.choice(self.pashto_female_first_names + self.tajik_female_first_names)

    def last_name(self):
        return self.generator.random.choice(self.last_names)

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
