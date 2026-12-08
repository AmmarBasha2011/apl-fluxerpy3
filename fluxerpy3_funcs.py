"""مولّد تلقائياً — مكتبة fluxerpy3 لـ APL.

مكتبة fluxerpy3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fluxerpy3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLUXERPY3_FUNCS = {
    "فلوكسيربي_3_جاتيوي_جاتيوي_كلينت": "fluxerpy3.gateway.GatewayClient",
    "فلوكسيربي_3_جاتيوي_جاتيوي_كلينت_أغلق": "fluxerpy3.gateway.GatewayClient.close",
    "فلوكسيربي_3_جاتيوي_جاتيوي_كلينت_حدّث_بريسينك": "fluxerpy3.gateway.GatewayClient.update_presence",
    "فلوكسيربي_3_جاتيوي_جاتيوي_كلينت_عند": "fluxerpy3.gateway.GatewayClient.on",
    "فلوكسيربي_3_جاتيوي_جاتيوي_كلينت_كونيكت": "fluxerpy3.gateway.GatewayClient.connect",
    "فلوكسيربي_3_جاتيوي_وبكود": "fluxerpy3.gateway.Opcode",
    "فلوكسيربي_3_جاتيوي_ينتينتس": "fluxerpy3.gateway.Intents",
    "فلوكسيربي_3_كلينت_كلينت": "fluxerpy3.client.Client",
    "فلوكسيربي_3_كلينت_كلينت_أضف_ريكتيون": "fluxerpy3.client.Client.add_reaction",
    "فلوكسيربي_3_كلينت_كلينت_أغلق": "fluxerpy3.client.Client.close",
    "فلوكسيربي_3_كلينت_كلينت_إنشاء_تشانيل": "fluxerpy3.client.Client.create_channel",
    "فلوكسيربي_3_كلينت_كلينت_إنشاء_جاتيوي_كلينت": "fluxerpy3.client.Client.create_gateway_client",
    "فلوكسيربي_3_كلينت_كلينت_احذف_تشانيل": "fluxerpy3.client.Client.delete_channel",
    "فلوكسيربي_3_كلينت_كلينت_احذف_ريكتيون": "fluxerpy3.client.Client.remove_reaction",
    "فلوكسيربي_3_كلينت_كلينت_احذف_ميساج": "fluxerpy3.client.Client.delete_message",
    "فلوكسيربي_3_كلينت_كلينت_بان_ميمبير": "fluxerpy3.client.Client.ban_member",
    "فلوكسيربي_3_كلينت_كلينت_بدء": "fluxerpy3.client.Client.start",
    "فلوكسيربي_3_كلينت_كلينت_جلب_تشانيل": "fluxerpy3.client.Client.get_channel",
    "فلوكسيربي_3_كلينت_كلينت_جلب_تشانيل_ميساجيس": "fluxerpy3.client.Client.get_channel_messages",
    "فلوكسيربي_3_كلينت_كلينت_جلب_جاتيوي_ورل": "fluxerpy3.client.Client.get_gateway_url",
    "فلوكسيربي_3_كلينت_كلينت_جلب_جويلد": "fluxerpy3.client.Client.get_guild",
    "فلوكسيربي_3_كلينت_كلينت_جلب_جويلد_تشانيلس": "fluxerpy3.client.Client.get_guild_channels",
    "فلوكسيربي_3_كلينت_كلينت_جلب_جويلد_روليس": "fluxerpy3.client.Client.get_guild_roles",
    "فلوكسيربي_3_كلينت_كلينت_جلب_جويلد_ميمبير": "fluxerpy3.client.Client.get_guild_member",
    "فلوكسيربي_3_كلينت_كلينت_جلب_جويلد_ميمبيرس": "fluxerpy3.client.Client.get_guild_members",
    "فلوكسيربي_3_كلينت_كلينت_جلب_جويلدس": "fluxerpy3.client.Client.get_guilds",
    "فلوكسيربي_3_كلينت_كلينت_جلب_مي": "fluxerpy3.client.Client.get_me",
    "فلوكسيربي_3_كلينت_كلينت_جلب_ميساج": "fluxerpy3.client.Client.get_message",
    "فلوكسيربي_3_كلينت_كلينت_جلب_وسير": "fluxerpy3.client.Client.get_user",
    "فلوكسيربي_3_كلينت_كلينت_جلب_وسير_حسب_وسيرنام": "fluxerpy3.client.Client.get_user_by_username",
    "فلوكسيربي_3_كلينت_كلينت_ديسباتش": "fluxerpy3.client.Client.dispatch",
    "فلوكسيربي_3_كلينت_كلينت_سيند_ميساج": "fluxerpy3.client.Client.send_message",
    "فلوكسيربي_3_كلينت_كلينت_كيك_ميمبير": "fluxerpy3.client.Client.kick_member",
    "فلوكسيربي_3_كلينت_كلينت_ونبان_ميمبير": "fluxerpy3.client.Client.unban_member",
    "فلوكسيربي_3_كلينت_كلينت_يديت_ميساج": "fluxerpy3.client.Client.edit_message",
    "فلوكسيربي_3_كلينت_كلينت_يفينت": "fluxerpy3.client.Client.event",
    "فلوكسيربي_3_موديلس_أساس_موديل": "fluxerpy3.models.BaseModel",
    "فلوكسيربي_3_موديلس_تشانيل": "fluxerpy3.models.Channel",
    "فلوكسيربي_3_موديلس_تشانيل_احذف": "fluxerpy3.models.Channel.delete",
    "فلوكسيربي_3_موديلس_تشانيل_جلب_ميساجيس": "fluxerpy3.models.Channel.get_messages",
    "فلوكسيربي_3_موديلس_تشانيل_سيند": "fluxerpy3.models.Channel.send",
    "فلوكسيربي_3_موديلس_جويلد": "fluxerpy3.models.Guild",
    "فلوكسيربي_3_موديلس_جويلد_بان_ميمبير": "fluxerpy3.models.Guild.ban_member",
    "فلوكسيربي_3_موديلس_جويلد_جلب_تشانيلس": "fluxerpy3.models.Guild.get_channels",
    "فلوكسيربي_3_موديلس_جويلد_جلب_روليس": "fluxerpy3.models.Guild.get_roles",
    "فلوكسيربي_3_موديلس_جويلد_جلب_ميمبير": "fluxerpy3.models.Guild.get_member",
    "فلوكسيربي_3_موديلس_جويلد_جلب_ميمبيرس": "fluxerpy3.models.Guild.get_members",
    "فلوكسيربي_3_موديلس_جويلد_ونبان_ميمبير": "fluxerpy3.models.Guild.unban_member",
    "فلوكسيربي_3_موديلس_رول": "fluxerpy3.models.Role",
    "فلوكسيربي_3_موديلس_ريكتيون": "fluxerpy3.models.Reaction",
    "فلوكسيربي_3_موديلس_ميساج": "fluxerpy3.models.Message",
    "فلوكسيربي_3_موديلس_ميساج_أضف_ريكتيون": "fluxerpy3.models.Message.add_reaction",
    "فلوكسيربي_3_موديلس_ميساج_احذف": "fluxerpy3.models.Message.delete",
    "فلوكسيربي_3_موديلس_ميساج_احذف_ريكتيون": "fluxerpy3.models.Message.remove_reaction",
    "فلوكسيربي_3_موديلس_ميساج_ريبلي": "fluxerpy3.models.Message.reply",
    "فلوكسيربي_3_موديلس_ميساج_يديت": "fluxerpy3.models.Message.edit",
    "فلوكسيربي_3_موديلس_ميمبير": "fluxerpy3.models.Member",
    "فلوكسيربي_3_موديلس_ميمبير_بان": "fluxerpy3.models.Member.ban",
    "فلوكسيربي_3_موديلس_ميمبير_كيك": "fluxerpy3.models.Member.kick",
    "فلوكسيربي_3_موديلس_وسير": "fluxerpy3.models.User",
    "فلوكسيربي_3_هتب_HTTP_كلينت": "fluxerpy3.http.HTTPClient",
    "فلوكسيربي_3_هتب_HTTP_كلينت_أغلق": "fluxerpy3.http.HTTPClient.close",
    "فلوكسيربي_3_هتب_HTTP_كلينت_احذف": "fluxerpy3.http.HTTPClient.delete",
    "فلوكسيربي_3_هتب_HTTP_كلينت_باتش": "fluxerpy3.http.HTTPClient.patch",
    "فلوكسيربي_3_هتب_HTTP_كلينت_بدء": "fluxerpy3.http.HTTPClient.start",
    "فلوكسيربي_3_هتب_HTTP_كلينت_بوت": "fluxerpy3.http.HTTPClient.put",
    "فلوكسيربي_3_هتب_HTTP_كلينت_بوست": "fluxerpy3.http.HTTPClient.post",
    "فلوكسيربي_3_هتب_HTTP_كلينت_جلب": "fluxerpy3.http.HTTPClient.get",
    "فلوكسيربي_3_هتب_HTTP_كلينت_ريكويست": "fluxerpy3.http.HTTPClient.request",
    "فلوكسيربي_3_يرورس_API_خطأ": "fluxerpy3.errors.APIError",
    "فلوكسيربي_3_يرورس_اوثينتيكاتيون_خطأ": "fluxerpy3.errors.AuthenticationError",
    "فلوكسيربي_3_يرورس_فلوكسير_استثناء": "fluxerpy3.errors.FluxerException",
    "فلوكسيربي_3_يرورس_معدل_حد_خطأ": "fluxerpy3.errors.RateLimitError",
    "فلوكسيربي_3_يرورس_نوت_فاوند_خطأ": "fluxerpy3.errors.NotFoundError",
}

FLUXERPY3_CONSTS = {
    "فلوكسيربي_3_جاتيوي_وبكود_HELLO": "fluxerpy3.gateway.Opcode.HELLO",
    "فلوكسيربي_3_جاتيوي_وبكود_بريسينك_حدّث": "fluxerpy3.gateway.Opcode.PRESENCE_UPDATE",
    "فلوكسيربي_3_جاتيوي_وبكود_ديسباتش": "fluxerpy3.gateway.Opcode.DISPATCH",
    "فلوكسيربي_3_جاتيوي_وبكود_ريسوم": "fluxerpy3.gateway.Opcode.RESUME",
    "فلوكسيربي_3_جاتيوي_وبكود_ريكونيكت": "fluxerpy3.gateway.Opcode.RECONNECT",
    "فلوكسيربي_3_جاتيوي_وبكود_هيرتبيت": "fluxerpy3.gateway.Opcode.HEARTBEAT",
    "فلوكسيربي_3_جاتيوي_وبكود_هيرتبيت_ACK": "fluxerpy3.gateway.Opcode.HEARTBEAT_ACK",
    "فلوكسيربي_3_جاتيوي_وبكود_يدينتيفي": "fluxerpy3.gateway.Opcode.IDENTIFY",
    "فلوكسيربي_3_جاتيوي_وبكود_ينفاليد_سيسيون": "fluxerpy3.gateway.Opcode.INVALID_SESSION",
    "فلوكسيربي_3_جاتيوي_ينتينتس_GUILD_ميساجيس": "fluxerpy3.gateway.Intents.GUILD_MESSAGES",
    "فلوكسيربي_3_جاتيوي_ينتينتس_GUILD_ميمبيرس": "fluxerpy3.gateway.Intents.GUILD_MEMBERS",
    "فلوكسيربي_3_جاتيوي_ينتينتس_افتراضي": "fluxerpy3.gateway.Intents.DEFAULT",
    "فلوكسيربي_3_جاتيوي_ينتينتس_جويلدس": "fluxerpy3.gateway.Intents.GUILDS",
    "فلوكسيربي_3_جاتيوي_ينتينتس_ميساج_كونتينت": "fluxerpy3.gateway.Intents.MESSAGE_CONTENT",
    "فلوكسيربي_3_موديلس_تشانيل_DM": "fluxerpy3.models.Channel.DM",
    "فلوكسيربي_3_موديلس_تشانيل_GUILD_TEXT": "fluxerpy3.models.Channel.GUILD_TEXT",
    "فلوكسيربي_3_موديلس_تشانيل_GUILD_VOICE": "fluxerpy3.models.Channel.GUILD_VOICE",
    "فلوكسيربي_3_موديلس_تشانيل_GUILD_اناونسيمينت": "fluxerpy3.models.Channel.GUILD_ANNOUNCEMENT",
    "فلوكسيربي_3_موديلس_تشانيل_GUILD_كاتيجوري": "fluxerpy3.models.Channel.GUILD_CATEGORY",
}

IMPORT_MODULES = ['fluxerpy3', 'fluxerpy3.client', 'fluxerpy3.errors', 'fluxerpy3.gateway', 'fluxerpy3.http', 'fluxerpy3.models']
IMPORT_CHECK = r"(?<![\w.])(?:fluxerpy3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLUXERPY3_HELP = [
    "# fluxerpy3 - مكتبة fluxerpy3 للغة APL",
]

_FLUXERPY3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fluxerpy3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLUXERPY3_CONSTS:
        return FLUXERPY3_CONSTS[word]
    if word in FLUXERPY3_FUNCS:
        return FLUXERPY3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLUXERPY3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLUXERPY3_TOKEN.sub(_fluxerpy3_replace, text)
