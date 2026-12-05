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


# ================= TICKET SETTINGS ================= #

# Maksimal ticket aktif per customer
MAX_ACTIVE_TICKETS = 1


# ================= VOUCH SETTINGS ================= #

# Rating minimum dan maksimum
MIN_RATING = 1
MAX_RATING = 5


# ================= COUNTER START ================= #
#
# Angka awal untuk hitungan +1 (Vouch No dan status bot).
#
# Contoh VOUCH_COUNTER_START = 127:
#   status bot langsung tampil 127 Vouches,
#   vouch berikutnya menjadi #128, lalu #129, dst.
#
# Bot hanya MENAIKKAN counter ke angka ini kalau
# counter masih lebih kecil. Aman dibiarkan terus
# di sini, restart tidak akan mengulang / mereset.

VOUCH_COUNTER_START = 127
PAYMENT_COUNTER_START = 200
