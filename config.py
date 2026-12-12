# ==========================================
# DOR'S STORE TICKET BOT - CONFIG
# ==========================================


# ================= STORE ================= #

STORE_NAME = "Dor`s STORE"


# ================= STAFF ================= #

STAFF_ROLE_IDS = [
    1515801878749904927,  # Owner
    1515808352847007863,  # Mod
]


# ================= CHANNEL ================= #

# Channel tempat panel ticket dikirim
CHANNEL_PANEL_ID = 1515799628686032907

# Channel tempat private thread ticket dibuat
TICKET_PARENT_ID = 1515799628686032907

# Channel log ticket
CHANNEL_TICKET_LOG_ID = 1539794462090203287

# Channel vouch
VOUCH_CHANNEL_ID = 1515942022651973763


# ================= BRANDING ================= #

# Logo DOR HELPER
#
# Ganti URL di bawah dengan Media Link
# logo yang kamu upload ke Discord.
#
# Contoh:
# LOGO_URL = (
#     "https://cdn.discordapp.com/"
#     "attachments/"
#     "ID_CHANNEL/"
#     "ID_FILE/"
#     "dor-helper.png"
# )

LOGO_URL = "https://cdn.discordapp.com/attachments/1515821738263445585/1541804517035737098/ChatGPT_Image_25_Agu_2026_20.12.15.png?ex=6a8eecda&is=6a8d9b5a&hm=20b31dcae35a24b01e264be0dd23bac354deac2eb628371957f601f04720148e&"


# Banner DOR HELPER / Vouch
GIF_BANNER_URL = (
    "https://media.discordapp.net/"
    "attachments/"
    "1515821738263445585/"
    "1516284932912320572/"
    "standard.gif"
)


# ================= QRIS ================= #

QRIS_IMAGE_URL = (
    "https://cdn.discordapp.com/"
    "attachments/"
    "1515821738263445585/"
    "1516282658332741632/"
    "IMG_2417.jpg"
)


# Dropdown QRIS di menu Payment (satu QRIS per staff).
#
#   label       : nama di dropdown
#   description : keterangan kecil di bawah nama
#   emoji       : emoji di dropdown
#   url         : link gambar QRIS
#   file        : (opsional) nama file di folder "qris/".
#                 Kalau file ada, bot pakai file itu
#                 (tidak kena masalah link Discord kedaluwarsa).
#                 Kalau tidak ada, bot pakai url.
#
# Kalau QRIS_OPTIONS dikosongkan [], menu Payment
# kembali memakai QRIS_IMAGE_URL di atas.

QRIS_OPTIONS = [
    {
        "label": "QRIS Pikri",
        "description": "Bayar ke QRIS Pikri",
        "emoji": "💳",
        "file": "qris/pikri.jpg",
        "url": (
            "https://cdn.discordapp.com/"
            "attachments/"
            "1515821738263445585/"
            "1578814499132285089/"
            "IMG_2904.jpg"
            "?ex=6b159115"
            "&is=6b143f95"
            "&hm=d5f4ce75f2c19b2eaf0857fb1c3688985e28d2ce6f6608d8bce9e96eab17e321"
            "&"
        ),
    },
    {
        "label": "QRIS Pincen",
        "description": "Bayar ke QRIS Pincen",
        "emoji": "💳",
        "file": "qris/pincen.png",
        "url": (
            "https://cdn.discordapp.com/"
            "attachments/"
            "1515821738263445585/"
            "1578814401262260334/"
            "image.png"
            "?ex=6b1590fe"
            "&is=6b143f7e"
            "&hm=8ff0cead3b626439082c21fd5c7cd70d84659434735ca7f41ff15e0d59bc0673"
            "&"
        ),
    },
    {
        "label": "QRIS Epen",
        "description": "Bayar ke QRIS Epen",
        "emoji": "💳",
        "file": "qris/epen.jpg",
        "url": (
            "https://cdn.discordapp.com/"
            "attachments/"
            "1515821738263445585/"
            "1578814457306419230/"
            "51f6dd0d-9ba8-4e14-9da8-01878e3a9bba.jpg"
            "?ex=6b15910b"
            "&is=6b143f8b"
            "&hm=542205d7599f4b18a536dc56de96e059c28d6daca1dd15585e89be408223ebad"
            "&"
        ),
    },
    {
        "label": "QRIS Ken",
        "description": "Bayar ke QRIS Ken",
        "emoji": "💳",
        "file": "qris/ken.jpg",
        "url": (
            "https://cdn.discordapp.com/"
            "attachments/"
            "1562777566299951154/"
            "1580978739179950193/"
            "IMG_9263.jpg"
            "?ex=6b1e1970"
            "&is=6b1cc7f0"
            "&hm=3f125f9f587dbc2df1ddc8a8b5af9fe19356f34ef3d5678278c0560717f92cad"
            "&"
        ),
    },
]


# ================= TICKET SETTINGS ================= #

# Maksimal ticket aktif per customer
MAX_ACTIVE_TICKETS = 1


# ================= VOUCH SETTINGS ================= #

# Rating minimum dan maksimum
MIN_RATING = 1
MAX_RATING = 5
