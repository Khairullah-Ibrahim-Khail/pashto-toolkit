from collections import OrderedDict

from .. import Provider as ColorProvider


class Provider(ColorProvider):
    """Implement color provider for Pashto locale."""

    all_colors = OrderedDict((
        ("آسماني محو", "#F0F8FF"),  # Alice Blue
        ("تک بېژ", "#FAEBD7"),  # Antique White
        ("فیروزي", "#00FFFF"),  # Aqua
        ("آبي فیروزي", "#7FFFD4"),  # Aquamarine
        ("لاجوردي", "#F0FFFF"),  # Azure
        ("بېژ", "#F5F5DC"),  # Beige
        ("کرم", "#FFE4C4"),  # Bisque
        ("تور", "#000000"),  # Black
        ("کاهګلي", "#FFEBCD"),  # Blanched Almond
        ("آسماني", "#0000FF"),  # Blue
        ("آبي بنفش", "#8A2BE2"),  # Blue Violet
        ("قهوه‌اي", "#A52A2A"),  # Brown
        ("خاکي", "#DEB887"),  # Burly Wood
        ("خړ آبي", "#5F9EA0"),  # Cadet Blue
        ("ځلانده زرغون", "#7FFF00"),  # Chartreuse
        ("چاکلیټي", "#D2691E"),  # Chocolate
        ("مرجاني", "#FF7F50"),  # Coral
        ("آبي ذرتي", "#6495ED"),  # Cornflower Blue
        ("کاهي", "#FFF8DC"),  # Cornsilk
        ("زرشکي", "#DC143C"),  # Crimson
        ("تک فیروزي", "#00CED1"),  # Dark Turquoise
        ("تک آبي", "#00008B"),  # Dark Blue
        ("تک زرغون کبریتي", "#008B8B"),  # Dark Cyan
        ("تک ماشي", "#B8860B"),  # Dark Goldenrod
        ("تک خاکستري", "#A9A9A9"),  # Dark Gray
        ("تک زرغون", "#006400"),  # Dark Green
        ("ماشي", "#BDB76B"),  # Dark Khaki
        ("تک ارغواني", "#8B008B"),  # Dark Magenta
        ("تک زیتوني", "#556B2F"),  # Dark Olive Green
        ("تک نارنجي", "#FF8C00"),  # Dark Orange
        ("ارکیده بنفش", "#9932CC"),  # Dark Orchid
        ("تک سور", "#8B0000"),  # Dark Red
        ("قهوه‌اي حنایي", "#E9967A"),  # Dark Salmon
        ("تک زرغون دریایي", "#8FBC8F"),  # Dark Sea Green
        ("آبي دودي", "#483D8B"),  # Dark Slate Blue
        ("تک لجنی", "#2F4F4F"),  # Dark Slate Gray
        ("بنفش باز", "#9400D3"),  # Dark Violet
        ("شفقي", "#FF1493"),  # Deep Pink
        ("آبي کمرنګ", "#00BFFF"),  # Deep Sky Blue
        ("دودي", "#696969"),  # Dim Gray
        ("آبي", "#1E90FF"),  # Dodger Blue
        ("شرابي", "#B22222"),  # Firebrick
        ("پوست پیازي", "#FFFAF0"),  # Floral White
        ("شویدي", "#228B22"),  # Forest Green
        ("سرخابي", "#FF00FF"),  # Fuchsia
        ("خاکستري مات", "#DCDCDC"),  # Gainsboro
        ("سفید بنفشه", "#F8F8FF"),  # Ghost White
        ("کهربایي", "#FFD700"),  # Gold
        ("خردلي", "#DAA520"),  # Goldenrod
        ("خاکستري", "#808080"),  # Gray
        ("زرغون", "#008000"),  # Green
        ("شین پستې", "#ADFF2F"),  # Green Yellow
        ("شین محو", "#F0FFF0"),  # Honeydew
        ("روڼ سرخابي", "#FF69B4"),  # Hot Pink
        ("جګري", "#CD5C5C"),  # Indian Red
        ("تک نیلي", "#4B0082"),  # Indigo
        ("استخواني", "#FFFFF0"),  # Ivory
        ("روڼ خاکي", "#F0E68C"),  # Khaki
        ("نیلي کمرنګ", "#E6E6FA"),  # Lavender
        ("صورتي مات", "#FFF0F5"),  # Lavender Blush
        ("شین چمني", "#7CFC00"),  # Lawn Green
        ("شیرشکري", "#FFFACD"),  # Lemon Chiffon
        ("آبي کبریتي", "#ADD8E6"),  # Light Blue
        ("روڼ مرجاني", "#F08080"),  # Light Coral
        ("روڼ فیروزي", "#E0FFFF"),  # Light Cyan
        ("روڼ لیمویي", "#FAFAD2"),  # Light Goldenrod Yellow
        ("روڼ خاکستري", "#D3D3D3"),  # Light Gray
        ("روڼ زرغون", "#90EE90"),  # Light Green
        ("روڼ صورتي", "#FFB6C1"),  # Light Pink
        ("نارنجي کرم", "#FFA07A"),  # Light Salmon
        ("روڼ زرغون کبریتي", "#20B2AA"),  # Light Sea Green
        ("روڼ آبي آسماني", "#87CEFA"),  # Light Sky Blue
        ("سربي", "#778899"),  # Light Slate Gray
        ("بنفش مایل به آبي", "#B0C4DE"),  # Light Steel Blue
        ("شیري", "#FFFFE0"),  # Light Yellow
        ("روڼ شین", "#00FF00"),  # Lime
        ("زرغون چمني", "#32CD32"),  # Lime Green
        ("کتانی", "#FAF0E6"),  # Linen
        ("بنفش", "#FF00FF"),  # Magenta
        ("عنابي", "#800000"),  # Maroon
        ("زرغون دریایي", "#66CDAA"),  # Medium Aquamarine
        ("منځنی آبي", "#0000CD"),  # Medium Blue
        ("ارکیده", "#BA55D3"),  # Medium Orchid
        ("منځنی بنفش", "#9370DB"),  # Medium Purple
        ("خزه‌اي", "#3CB371"),  # Medium Sea Green
        ("آبي متالیک", "#7B68EE"),  # Medium Slate Blue
        ("شین دریایي", "#00FA9A"),  # Medium Spring Green
        ("منځنی فیروزي", "#48D1CC"),  # Medium Turquoise
        ("ارغواني", "#C71585"),  # Medium Violet Red
        ("آبي نفتي", "#191970"),  # Midnight Blue
        ("سفید نعناعي", "#F5FFFA"),  # Mint Cream
        ("بېژ صورتي", "#FFE4E1"),  # Misty Rose
        ("روڼ هلویي", "#FFE4B5"),  # Moccasin
        ("تک کرم", "#FFDEAD"),  # Navajo White
        ("سرمه‌اي", "#000080"),  # Navy
        ("روڼ بېژ", "#FDF5E6"),  # Old Lace
        ("زیتوني", "#808000"),  # Olive
        ("زرغون ارتشي", "#6B8E23"),  # Olive Drab
        ("نارنجي", "#FFA500"),  # Orange
        ("قرمز نارنجي", "#FF4500"),  # Orange Red
        ("روڼ ارکیده", "#DA70D6"),  # Orchid
        ("نخودي", "#EEE8AA"),  # Pale Goldenrod
        ("زرغون کمرنګ", "#98FB98"),  # Pale Green
        ("فیروزي کمرنګ", "#AFEEEE"),  # Pale Turquoise
        ("روڼ شرابي", "#DB7093"),  # Pale Violet Red
        ("پپیتایي", "#FFEFD5"),  # Papaya Whip
        ("هلویي", "#FFDAB9"),  # Peach Puff
        ("تک بادامي", "#CD853F"),  # Peru
        ("صورتي", "#FFC0CB"),  # Pink
        ("بنفش کمرنګ", "#DDA0DD"),  # Plum
        ("روڼ آبي کبریتي", "#B0E0E6"),  # Powder Blue
        ("بنفش متوسط", "#800080"),  # Purple
        ("سور", "#FF0000"),  # Red
        ("بادمجاني", "#BC8F8F"),  # Rosy Brown
        ("آبي سلطنتي", "#4169E1"),  # Royal Blue
        ("کاکائویي", "#8B4513"),  # Saddle Brown
        ("روڼ سالمون", "#FA8072"),  # Salmon
        ("تک هلویي", "#F4A460"),  # Sandy Brown
        ("تک خزه‌اي", "#2E8B57"),  # Sea Green
        ("صدفي", "#FFF5EE"),  # Seashell
        ("قهوه‌اي متوسط", "#A0522D"),  # Sienna
        ("طوسي", "#C0C0C0"),  # Silver
        ("آبي آسماني", "#87CEEB"),  # Sky Blue
        ("تک آبي فولادي", "#6A5ACD"),  # Slate Blue
        ("تک سربي", "#708090"),  # Slate Gray
        ("صورتي محو", "#FFFAFA"),  # Snow
        ("شین بهاري", "#00FF7F"),  # Spring Green
        ("آبي فولادي", "#4682B4"),  # Steel Blue
        ("برنزه", "#D2B48C"),  # Tan
        ("زرغون دودي", "#008080"),  # Teal
        ("روڼ بادمجاني", "#D8BFD8"),  # Thistle
        ("قرمز ګوجه‌اي", "#FF6347"),  # Tomato
        ("فیروزه رنګ", "#40E0D0"),  # Turquoise
        ("روڼ بنفش", "#EE82EE"),  # Violet
        ("ګندمي", "#F5DEB3"),  # Wheat
        ("سپین", "#FFFFFF"),  # White
        ("خاکستري محو", "#F5F5F5"),  # White Smoke
        ("ژېړ", "#FFFF00"),  # Yellow
        ("شین زیتوني", "#9ACD32"),  # Yellow Green
    ))

    safe_colors = (
        "تور", "عنابي", "زرغون", "آسماني", "زیتوني", "بنفش",
        "زرغون دودي", "روڼ شین", "آبي", "طوسي", "خاکستري", "ژېړ",
        "ارغواني", "فیروزي", "سپین",
    )
