from telegram import *
from telegram.ext import *

import database
from config import *

# MENUS

menu = ReplyKeyboardMarkup([
["🛒 Comprar","👤 Mi Cuenta"],
["💰 Recargar","📜 Mis Compras"],
["🏆 Mi Rango","💬 Soporte"]
], resize_keyboard=True)

admin_menu = ReplyKeyboardMarkup([
["➕ Agregar Key"],
["💰 Agregar Saldo"],
["⬅️ Salir Admin"]
], resize_keyboard=True)

categorias = ReplyKeyboardMarkup([
["📱 Android Root"],
["📲 Android"],
["⬅️ Volver"]
], resize_keyboard=True)

android_root = ReplyKeyboardMarkup([
["🔥 Strick BR"],
["⚡ BR Mods"],
["⬅️ Volver"]
], resize_keyboard=True)

android_normal = ReplyKeyboardMarkup([
["💧 Drip client"],
["🎯 HG Cheat"],
["🇨🇺 Cuban mod"],
["⬅️ Volver"]
], resize_keyboard=True)

# ADMIN MENUS

admin_productos = ReplyKeyboardMarkup([
["STRICK","BRMOD"],
["DRIP","HG"],
["CUBAN"],
["⬅️ Cancelar"]
], resize_keyboard=True)

admin_dias = ReplyKeyboardMarkup([
["1D","7D"],
["10D","15D"],
["30D"],
["⬅️ Cancelar"]
], resize_keyboard=True)

admin_states = {}

# START

async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):

    user = update.message.from_user.id

    database.cursor.execute("INSERT OR IGNORE INTO users(id) VALUES(?)",(user,))
    database.conn.commit()

    await update.message.reply_text(
f"""
🎮 Bienvenido a {SHOP_NAME}

Ventas de key seguras.
""",
reply_markup=menu
)

# ADMIN PANEL

async def admin(update:Update, context:ContextTypes.DEFAULT_TYPE):

    if update.message.from_user.id != ADMIN_ID:
        return

    await update.message.reply_text(
    "👑 ADMIN PANEL",
    reply_markup=admin_menu
)

# MENU GENERAL

async def menu_handler(update:Update, context:ContextTypes.DEFAULT_TYPE):

    user = update.message.from_user.id
    text = update.message.text

# ================= ADMIN LOGICA =================

    if user == ADMIN_ID:

        if text == "➕ Agregar Key":

            admin_states[user] = {"step":"producto"}

            await update.message.reply_text(
            "Selecciona el producto",
            reply_markup=admin_productos
            )
            return

        if text == "💰 Agregar Saldo":

            admin_states[user] = {"step":"saldo"}

            await update.message.reply_text(
            "Envía: USERID CANTIDAD\n\nEjemplo:\n123456789 10"
            )
            return

        if text == "⬅️ Salir Admin":

            admin_states[user] = None

            await update.message.reply_text(
            "Menú normal",
            reply_markup=menu
            )
            return

        if user in admin_states and admin_states[user]:

            estado = admin_states[user]

            # PASO PRODUCTO

            if estado["step"] == "producto":

                if text == "⬅️ Cancelar":
                    admin_states[user] = None
                    await update.message.reply_text("Cancelado",reply_markup=admin_menu)
                    return

                estado["producto"] = text
                estado["step"] = "dias"

                await update.message.reply_text(
                "Selecciona duración",
                reply_markup=admin_dias
                )
                return

            # PASO DIAS

            if estado["step"] == "dias":

                if text == "⬅️ Cancelar":
                    admin_states[user] = None
                    await update.message.reply_text("Cancelado",reply_markup=admin_menu)
                    return

                estado["dias"] = text.replace("D","")
                estado["step"] = "key"

                await update.message.reply_text(
                "Ahora envía la KEY"
                )
                return

            # PASO KEY

            if estado["step"] == "key":

                producto = estado["producto"]
                dias = estado["dias"]
                key = text

                database.cursor.execute(
                "INSERT INTO keys(producto,dias,key,vendida) VALUES(?,?,?,0)",
                (producto,dias,key)
                )

                database.conn.commit()

                await update.message.reply_text(
f"""
✅ KEY AGREGADA

📦 Producto: {producto}
⏳ Duración: {dias} días
🔑 Key: {key}
""",
reply_markup=admin_menu
)

                admin_states[user] = None
                return

            # AGREGAR SALDO

            if estado["step"] == "saldo":

                try:

                    uid, saldo = text.split()

                    database.cursor.execute(
                    "UPDATE users SET saldo=saldo+? WHERE id=?",
                    (saldo,uid)
                    )

                    database.conn.commit()

                    await update.message.reply_text(
                    "✅ Saldo agregado",
                    reply_markup=admin_menu
                    )

                except:

                    await update.message.reply_text("Formato incorrecto")

                admin_states[user] = None
                return

# ================= CUENTA =================

    if text == "👤 Mi Cuenta":

        database.cursor.execute("SELECT saldo,rango FROM users WHERE id=?",(user,))
        data = database.cursor.fetchone()

        await update.message.reply_text(f"""
👤 TU CUENTA

💰 Saldo: ${data[0]}
🏆 Rango: {data[1]}
🆔 ID: {user}
""")

# ================= COMPRAR =================

    elif text == "🛒 Comprar":

        await update.message.reply_text(
        "🛒 Selecciona una categoría",
        reply_markup=categorias
        )

# ANDROID ROOT

    elif text == "📱 Android Root":

        await update.message.reply_text(
        "📱 Productos Android Root",
        reply_markup=android_root
        )

# ANDROID

    elif text == "📲 Android":

        await update.message.reply_text(
        "📲 Productos Android",
        reply_markup=android_normal
        )

# STRICK

    elif text == "🔥 Strick BR":

        keyboard = ReplyKeyboardMarkup([
        ["STRICK 1D $1"],
        ["STRICK 7D $4"],
        ["STRICK 15D $7"],
        ["STRICK 30D $9"],
        ["⬅️ Volver"]
        ], resize_keyboard=True)

        await update.message.reply_text(
        "🔥 Strick BR\nSelecciona duración:",
        reply_markup=keyboard
        )

# BRMOD

    elif text == "⚡ BR Mods":

        keyboard = ReplyKeyboardMarkup([
        ["BRMOD 1D $1"],
        ["BRMOD 7D $4"],
        ["BRMOD 15D $7"],
        ["BRMOD 30D $9"],
        ["⬅️ Volver"]
        ], resize_keyboard=True)

        await update.message.reply_text(
        "⚡ BR Mods\nSelecciona duración:",
        reply_markup=keyboard
        )

# DRIP

    elif text == "💧 Drip client":

        keyboard = ReplyKeyboardMarkup([
        ["DRIP 1D $2"],
        ["DRIP 7D $5"],
        ["DRIP 15D $8"],
        ["DRIP 30D $10"],
        ["⬅️ Volver"]
        ], resize_keyboard=True)

        await update.message.reply_text(
        "💧 Drip Client\nSelecciona duración:",
        reply_markup=keyboard
        )

# HG

    elif text == "🎯 HG Cheat":

        keyboard = ReplyKeyboardMarkup([
        ["HG 1D $2"],
        ["HG 10D $7"],
        ["HG 30D $10"],
        ["⬅️ Volver"]
        ], resize_keyboard=True)

        await update.message.reply_text(
        "🎯 HG Cheat\nSelecciona duración:",
        reply_markup=keyboard
        )

# CUBAN

    elif text == "🇨🇺 Cuban mod":

        keyboard = ReplyKeyboardMarkup([
        ["CUBAN 1D $2"],
        ["CUBAN 10D $7"],
        ["CUBAN 30D $10"],
        ["⬅️ Volver"]
        ], resize_keyboard=True)

        await update.message.reply_text(
        "🇨🇺 Cuban Mod\nSelecciona duración:",
        reply_markup=keyboard
        )

# ================= COMPRA =================

    elif "D $" in text:

        try:

            partes = text.split()

            producto = partes[0]
            dias = partes[1].replace("D","")
            precio = int(text.split("$")[1])

            database.cursor.execute("SELECT saldo FROM users WHERE id=?",(user,))
            saldo = database.cursor.fetchone()[0]

            if saldo < precio:
                await update.message.reply_text("❌ No tienes saldo suficiente")
                return

            database.cursor.execute(
            "SELECT id,key FROM keys WHERE producto=? AND dias=? AND vendida=0 LIMIT 1",
            (producto,dias)
            )

            key = database.cursor.fetchone()

            if not key:
                await update.message.reply_text("❌ No hay stock para esta duración")
                return

            key_id = key[0]
            codigo = key[1]

            database.cursor.execute("UPDATE users SET saldo=saldo-? WHERE id=?",(precio,user))
            database.cursor.execute("UPDATE keys SET vendida=1 WHERE id=?",(key_id,))

            database.conn.commit()

            await update.message.reply_text(f"""
✅ COMPRA EXITOSA

🔑 KEY:
{codigo}
""")

        except:

            await update.message.reply_text("Error en la compra")

# ================= HISTORIAL =================

    elif text == "📜 Mis Compras":

        database.cursor.execute("SELECT producto,key FROM compras WHERE user_id=?",(user,))
        compras = database.cursor.fetchall()

        if not compras:
            await update.message.reply_text("No tienes compras")
            return

        msg="📜 Tus compras:\n\n"

        for c in compras:
            msg+=f"{c[0]} | {c[1]}\n"

        await update.message.reply_text(msg)

# ================= RECARGAR =================

    elif text == "💰 Recargar":

        await update.message.reply_text("""
💰 Para recargar saldo contacta al admin

📞 +1 (849) 481-7514
📞 +1 (829) 849-3035
""")

# ================= RANGO =================

    elif text == "🏆 Mi Rango":

        database.cursor.execute("SELECT rango FROM users WHERE id=?",(user,))
        rango = database.cursor.fetchone()[0]

        await update.message.reply_text(f"🏆 Tu rango: {rango}")

# ================= SOPORTE =================

    elif text == "💬 Soporte":

        await update.message.reply_text(f"Soporte: {SUPPORT}")

# ================= VOLVER =================

    elif text == "⬅️ Volver":

        await update.message.reply_text(
        "Menú principal",
        reply_markup=menu
        )

# MAIN

def main():

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start",start))
    app.add_handler(CommandHandler("admin",admin))

    app.add_handler(MessageHandler(filters.TEXT,menu_handler))

    print("BOT TIENDA ONLINE")

    app.run_polling()

main()