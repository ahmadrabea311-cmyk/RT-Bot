import discord
from discord.ext import commands
from discord.ui import Button, View

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


# =====================
# إعدادات الرومات
# =====================

INNER_ROOM = "ᴿᵀ┊﹣◜تـقـديـم・الـداخـلـيـة◞"
GANG_ROOM = "ᴿᵀ┊﹣◜تـقـديـم・الـعـصـابـات◞"


# =====================
# صلاحيات القبول
# =====================

INNER_OK = [
    "الشؤون العسكريه",
    "مدير الكليه",
    "مسئول الضباط",
    "CIA قائد",
    "نائب قـائـد الشرطة",
    "قـائـد الشرطة"
]

GANG_OK = [
    "بوس — عصابه",
    "الادارة — الاجـرامـيـة",
    "مستشار المافيا",
    "نائب المافيا",
    "رئيس المافيا"
]


# =====================
# الرتب
# =====================

POLICE_ROLES = [
    "◞ᴿᵀ◜وزاره الداخليه،",
    "◞ᴿᵀ◜جـندي",
    "◞ᴿᵀ◜ LSPD, ◞"
]

CIA_ROLES = [
    "ᴿᵀ - ◜ CIA ◞",
    "◞ᴿᵀ◜جـندي",
    "◞ᴿᵀ◜وزاره الداخليه،"
]


GANG_ROLES = [
    "ᴿᵀ - ◜عـضـو عصابة ◞",
    "ᴿᵀ - ◜ مـجـرم — مـبـتدئ ◞"
]


@bot.event
async def on_ready():
    print(f"{bot.user} Online")


# استقبال الإجابات في الخاص
async def question(user, text):
    await user.send(text)

    while True:
        msg = await bot.wait_for(
            "message",
            check=lambda m: m.author == user and isinstance(m.channel, discord.DMChannel)
        )

        if msg.content.strip():
            return msg.content
    return msg.content
    # =====================
# إعطاء الرتب
# =====================

async def give_roles(member, roles):
    for r in roles:
        role = discord.utils.get(member.guild.roles, name=r)
        if role:
            await member.add_roles(role)


# =====================
# أزرار القبول والرفض
# =====================

class ApplyView(View):
    def __init__(self, member, kind):
        super().__init__(timeout=None)
        self.member = member
        self.kind = kind

    @discord.ui.button(label="✅ قبول", style=discord.ButtonStyle.green)
    async def accept(self, interaction: discord.Interaction, button: Button):

        await interaction.response.defer(ephemeral=True)

        if self.kind == "داخلية":
            allowed = INNER_OK
            roles = POLICE_ROLES
        else:
            allowed = GANG_OK
            roles = GANG_ROLES

        if not any(r.name in allowed for r in interaction.user.roles):
            await interaction.followup.send(
                "❌ ليس لديك صلاحية قبول الطلبات",
                ephemeral=True
            )
            return

        await give_roles(self.member, roles)

        await self.member.send(
            "🎉 تم قبول طلبك في Respect Town\n\n"
            "يرجى التوجه إلى الدعم الفني لإكمال الإجراءات."
        )

        await interaction.followup.send(
            "✅ تم قبول الطلب وإعطاء الرتب.",
            ephemeral=True
        )

    @discord.ui.button(label="❌ رفض", style=discord.ButtonStyle.red)
    async def reject(self, interaction: discord.Interaction, button: Button):

        await interaction.response.defer(ephemeral=True)

        if self.kind == "داخلية":
            allowed = INNER_OK
        else:
            allowed = GANG_OK

        if not any(r.name in allowed for r in interaction.user.roles):
            await interaction.followup.send(
                "❌ ليس لديك صلاحية رفض الطلبات",
                ephemeral=True
            )
            return

        await self.member.send(
            "❌ تم رفض طلبك في Respect Town."
        )

        await interaction.followup.send(
            "❌ تم رفض الطلب.",
            ephemeral=True
        )


# =====================
# تقديم الداخلية
# =====================

@bot.command()
async def تقديم_الداخلية(ctx):

    await ctx.send("📩 تم إرسال الأسئلة في الخاص")

    sector = await question(
        ctx.author,
        "اختر القطاع:\n👮 الشرطة\n🕵️ CIA"
    )

    name = await question(ctx.author, "ما اسمك الثنائي؟")
    age = await question(ctx.author, "كم عمرك في الرول؟")
    exp = await question(ctx.author, "ما خبراتك العسكرية؟")
    ready = await question(
        ctx.author,
        "هل أنت مستعد للتضحية من أجل رؤسائك؟"
    )

    room = discord.utils.get(
        ctx.guild.text_channels,
        name=INNER_ROOM
    )

    embed = discord.Embed(
        title="📋 تقديم وزارة الداخلية",
        description=
        f"👤 المتقدم: {ctx.author.mention}\n\n"
        f"🏛️ القطاع: {sector}\n"
        f"الاسم: {name}\n"
        f"العمر: {age}\n"
        f"الخبرات: {exp}\n"
        f"التضحية: {ready}",
        color=0x00ff00
    )

    await room.send(
        embed=embed,
        view=ApplyView(ctx.author, "داخلية")
    )


# =====================
# تقديم العصابات
# =====================

@bot.command()
async def تقديم_العصابات(ctx):

    await ctx.send("📩 تم إرسال الأسئلة في الخاص")

    gang = await question(
        ctx.author,
        "ما العصابة المقدم عليها؟"
    )

    name = await question(ctx.author, "ما اسمك الثنائي؟")
    age = await question(ctx.author, "كم عمرك في الرول؟")
    exp = await question(ctx.author, "ما خبراتك الإجرامية؟")
    ready = await question(
        ctx.author,
        "هل أنت مستعد للتضحية من أجل رؤسائك؟"
    )

    room = discord.utils.get(
        ctx.guild.text_channels,
        name=GANG_ROOM
    )

    embed = discord.Embed(
        title="🔫 تقديم عصابة",
        description=
        f"👤 المتقدم: {ctx.author.mention}\n\n"
        f"العصابة: {gang}\n"
        f"الاسم: {name}\n"
        f"العمر: {age}\n"
        f"الخبرات: {exp}\n"
        f"التضحية: {ready}",
        color=0xff0000
    )

    await room.send(
        embed=embed,
        view=ApplyView(ctx.author, "عصابة")
    )


# ضع التوكن الجديد هنا
bot.run("MTUzMjY0NjQzMjUyNjU2NTQ0Ng.Gb2A6N.ue8tkVMSLo4u0QJa9lvsy2f0-MnVwQPRqxlwR8")