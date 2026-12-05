import os
from datetime import datetime

import mysql.connector
from dotenv import load_dotenv

import config as _config

# Angka awal counter. Kalau config.py kamu belum punya
# VOUCH_COUNTER_START / PAYMENT_COUNTER_START, angka di
# bawah ini yang dipakai (config.py tidak perlu diubah).
VOUCH_COUNTER_START = getattr(
    _config,
    "VOUCH_COUNTER_START",
    127,
)

PAYMENT_COUNTER_START = getattr(
    _config,
    "PAYMENT_COUNTER_START",
    200,
)


# =========================================================
# ENV
# =========================================================

load_dotenv()


# =========================================================
# DATABASE CONFIG
# =========================================================
#
# Railway MySQL otomatis menyediakan:
# MYSQLHOST
# MYSQLPORT
# MYSQLUSER
# MYSQLPASSWORD
# MYSQLDATABASE
#
# Untuk local/XAMPP kita tetap kasih fallback DB_*.
# =========================================================

DB_CONFIG = {
    "host": os.getenv(
        "MYSQLHOST",
        os.getenv("DB_HOST", "127.0.0.1")
    ),

    "port": int(
        os.getenv(
            "MYSQLPORT",
            os.getenv("DB_PORT", "3306")
        )
    ),

    "user": os.getenv(
        "MYSQLUSER",
        os.getenv("DB_USER", "root")
    ),

    "password": os.getenv(
        "MYSQLPASSWORD",
        os.getenv("DB_PASSWORD", "")
    ),

    "database": os.getenv(
        "MYSQLDATABASE",
        os.getenv("DB_NAME", "dor_store")
    ),
}


# =========================================================
# CONNECTION
# =========================================================

def get_connection():
    return mysql.connector.connect(
        **DB_CONFIG
    )


# =========================================================
# INITIALIZE DATABASE
# =========================================================

def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # =====================================================
    # TICKETS
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INT AUTO_INCREMENT PRIMARY KEY,
            thread_id BIGINT NOT NULL UNIQUE,
            customer_id BIGINT NOT NULL,
            staff_id BIGINT NULL,
            ticket_type VARCHAR(50) NOT NULL,
            order_text TEXT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'open',
            created_at DATETIME NOT NULL,
            claimed_at DATETIME NULL,
            closed_at DATETIME NULL,
            vouched TINYINT(1) NOT NULL DEFAULT 0,

            INDEX idx_customer_status (
                customer_id,
                status
            ),

            INDEX idx_thread (
                thread_id
            )
        )
    """)

    # =====================================================
    # VOUCHES
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vouches (
            id INT AUTO_INCREMENT PRIMARY KEY,
            vouch_number INT NULL,
            ticket_id INT NOT NULL,
            customer_id BIGINT NOT NULL,
            rating TINYINT NOT NULL,
            review TEXT NOT NULL,
            created_at DATETIME NOT NULL,

            INDEX idx_vouch_ticket (
                ticket_id
            ),

            INDEX idx_vouch_customer (
                customer_id
            )
        )
    """)

    # =====================================================
    # PAYMENTS
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INT AUTO_INCREMENT PRIMARY KEY,
            payment_number INT NULL,
            ticket_id INT NOT NULL UNIQUE,
            customer_id BIGINT NOT NULL,
            staff_id BIGINT NOT NULL,
            created_at DATETIME NOT NULL,

            INDEX idx_payment_ticket (
                ticket_id
            ),

            INDEX idx_payment_customer (
                customer_id
            ),

            INDEX idx_payment_staff (
                staff_id
            ),

            INDEX idx_payment_created (
                created_at
            )
        )
    """)

    # =====================================================
    # COUNTERS
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS counters (
            name VARCHAR(50) PRIMARY KEY,
            value INT NOT NULL DEFAULT 0
        )
    """)

    cursor.execute("""
        INSERT IGNORE INTO counters (
            name,
            value
        )
        VALUES (
            'vouch',
            0
        )
    """)

    cursor.execute("""
        INSERT IGNORE INTO counters (
            name,
            value
        )
        VALUES (
            'payment',
            0
        )
    """)

    # =====================================================
    # PANELS
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS panels (
            id INT AUTO_INCREMENT PRIMARY KEY,
            panel_type VARCHAR(50) NOT NULL UNIQUE,
            channel_id BIGINT NOT NULL,
            message_id BIGINT NOT NULL
        )
    """)

    # =====================================================
    # TICKET LOGS
    # =====================================================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ticket_logs (
            id INT AUTO_INCREMENT PRIMARY KEY,
            ticket_id INT NOT NULL,
            action VARCHAR(50) NOT NULL,
            user_id BIGINT NULL,
            created_at DATETIME NOT NULL,
            details TEXT NULL,

            INDEX idx_log_ticket (
                ticket_id
            ),

            INDEX idx_log_action (
                action
            )
        )
    """)

    connection.commit()

    # =====================================================
    # MIGRASI DATABASE LAMA
    # =====================================================
    #
    # Database lama belum punya kolom nomor urut.
    # Kolom ditambahkan, lalu data lama diberi nomor
    # 1, 2, 3, ... sesuai urutan masuk.
    # =====================================================

    migrate_sequence(
        connection,
        cursor,
        table="vouches",
        column="vouch_number",
        counter="vouch",
    )

    migrate_sequence(
        connection,
        cursor,
        table="payments",
        column="payment_number",
        counter="payment",
    )

    # =====================================================
    # ANGKA AWAL COUNTER (dari config.py)
    # =====================================================
    #
    # Hanya menaikkan, tidak pernah menurunkan.
    # =====================================================

    for counter_name, start_value in (
        ("vouch", VOUCH_COUNTER_START),
        ("payment", PAYMENT_COUNTER_START),
    ):

        cursor.execute("""
            UPDATE counters
            SET value = GREATEST(value, %s)
            WHERE name = %s
        """, (
            start_value,
            counter_name,
        ))

    connection.commit()

    cursor.close()
    connection.close()

    print("✅ Database berhasil diinisialisasi.")


# =========================================================
# MIGRATE SEQUENCE
# =========================================================

def migrate_sequence(
    connection,
    cursor,
    table: str,
    column: str,
    counter: str,
):

    # Tambah kolom kalau belum ada
    cursor.execute("""
        SELECT COUNT(*)
        FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE()
        AND TABLE_NAME = %s
        AND COLUMN_NAME = %s
    """, (
        table,
        column,
    ))

    if cursor.fetchone()[0] == 0:

        cursor.execute(
            f"ALTER TABLE {table} "
            f"ADD COLUMN {column} INT NULL"
        )

    # Beri nomor untuk data lama yang belum punya nomor
    cursor.execute(
        f"SELECT COALESCE(MAX({column}), 0) "
        f"FROM {table}"
    )

    last_number = cursor.fetchone()[0]

    cursor.execute(
        f"SELECT id FROM {table} "
        f"WHERE {column} IS NULL "
        f"ORDER BY id ASC"
    )

    for (row_id,) in cursor.fetchall():

        last_number += 1

        cursor.execute(
            f"UPDATE {table} "
            f"SET {column} = %s "
            f"WHERE id = %s",
            (
                last_number,
                row_id,
            )
        )

    # Counter tidak boleh lebih kecil dari nomor terakhir
    cursor.execute("""
        UPDATE counters
        SET value = GREATEST(value, %s)
        WHERE name = %s
    """, (
        last_number,
        counter,
    ))

    connection.commit()


# =========================================================
# NEXT NUMBER (+1)
# =========================================================
#
# Dipakai oleh vouch dan payment.
#
# Harus dipanggil di dalam transaksi yang sama dengan
# INSERT-nya. Baris counter terkunci sampai commit,
# jadi dua vouch / payment yang masuk bersamaan
# tidak akan mendapat nomor yang sama.
# =========================================================

def next_number(cursor, name: str):

    cursor.execute("""
        UPDATE counters
        SET value = value + 1
        WHERE name = %s
    """, (
        name,
    ))

    cursor.execute("""
        SELECT value
        FROM counters
        WHERE name = %s
        LIMIT 1
    """, (
        name,
    ))

    result = cursor.fetchone()

    if not result:
        raise RuntimeError(
            f"Counter '{name}' tidak ditemukan."
        )

    return result[0]


# =========================================================
# NEXT VOUCH NUMBER
# =========================================================

def get_next_vouch_number():

    connection = get_connection()
    cursor = connection.cursor()

    try:

        number = next_number(
            cursor,
            "vouch"
        )

        connection.commit()

        return number

    finally:

        cursor.close()
        connection.close()


# =========================================================
# READ COUNTER
# =========================================================

def get_counter(name: str):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT value
            FROM counters
            WHERE name = %s
            LIMIT 1
        """, (
            name,
        ))

        result = cursor.fetchone()

        if not result:
            return 0

        return result[0]

    finally:

        cursor.close()
        connection.close()


# =========================================================
# PAYMENT COUNT
# =========================================================
#
# Jumlah payment mengikuti urutan +1,
# bukan ID ticket.
# =========================================================

def get_payment_count():

    return get_counter(
        "payment"
    )


# =========================================================
# VOUCH COUNT
# =========================================================
#
# Jumlah vouch mengikuti urutan +1,
# bukan ID ticket.
# =========================================================

def get_vouch_count():

    return get_counter(
        "vouch"
    )


# =========================================================
# CHECK PAYMENT
# =========================================================

def has_payment(ticket_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            SELECT id
            FROM payments
            WHERE ticket_id = %s
            LIMIT 1
        """, (
            ticket_id,
        ))

        return cursor.fetchone() is not None

    finally:

        cursor.close()
        connection.close()


# =========================================================
# RECORD PAYMENT
# =========================================================

def record_payment(
    ticket_id: int,
    customer_id: int,
    staff_id: int,
    created_at=None,
):

    if created_at is None:
        created_at = datetime.utcnow()

    connection = get_connection()
    cursor = connection.cursor()

    try:

        # Cegah payment dua kali
        cursor.execute("""
            SELECT id
            FROM payments
            WHERE ticket_id = %s
            LIMIT 1
        """, (
            ticket_id,
        ))

        if cursor.fetchone():
            return None

        # Nomor payment berikutnya: +1
        payment_number = next_number(
            cursor,
            "payment"
        )

        cursor.execute("""
            INSERT INTO payments (
                payment_number,
                ticket_id,
                customer_id,
                staff_id,
                created_at
            )
            VALUES (
                %s,
                %s,
                %s,
                %s,
                %s
            )
        """, (
            payment_number,
            ticket_id,
            customer_id,
            staff_id,
            created_at,
        ))

        connection.commit()

        return cursor.lastrowid

    except Exception:

        # Counter ikut dibatalkan kalau INSERT gagal
        connection.rollback()

        raise

    finally:

        cursor.close()
        connection.close()


# =========================================================
# SAVE TICKET LOG
# =========================================================

def save_ticket_log(
    ticket_id: int,
    action: str,
    user_id=None,
    details=None,
    created_at=None,
):

    if created_at is None:
        created_at = datetime.utcnow()

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            INSERT INTO ticket_logs (
                ticket_id,
                action,
                user_id,
                created_at,
                details
            )
            VALUES (
                %s,
                %s,
                %s,
                %s,
                %s
            )
        """, (
            ticket_id,
            action,
            user_id,
            created_at,
            details,
        ))

        connection.commit()

        return cursor.lastrowid

    finally:

        cursor.close()
        connection.close()
