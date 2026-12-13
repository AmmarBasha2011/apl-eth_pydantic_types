"""مولّد تلقائياً — مكتبة eth_pydantic_types لـ APL.

مكتبة eth_pydantic_types للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eth_pydantic_types، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ETH_PYDANTIC_TYPES_FUNCS = {
    "يث_بيدانتيك_أنواع_ابي_بايتات_1": "eth_pydantic_types.abi.bytes1",
    "يث_بيدانتيك_أنواع_ابي_بايتات_10": "eth_pydantic_types.abi.bytes10",
    "يث_بيدانتيك_أنواع_ابي_بايتات_11": "eth_pydantic_types.abi.bytes11",
    "يث_بيدانتيك_أنواع_ابي_بايتات_12": "eth_pydantic_types.abi.bytes12",
    "يث_بيدانتيك_أنواع_ابي_بايتات_13": "eth_pydantic_types.abi.bytes13",
    "يث_بيدانتيك_أنواع_ابي_بايتات_14": "eth_pydantic_types.abi.bytes14",
    "يث_بيدانتيك_أنواع_ابي_بايتات_15": "eth_pydantic_types.abi.bytes15",
    "يث_بيدانتيك_أنواع_ابي_بايتات_16": "eth_pydantic_types.abi.bytes16",
    "يث_بيدانتيك_أنواع_ابي_بايتات_17": "eth_pydantic_types.abi.bytes17",
    "يث_بيدانتيك_أنواع_ابي_بايتات_18": "eth_pydantic_types.abi.bytes18",
    "يث_بيدانتيك_أنواع_ابي_بايتات_19": "eth_pydantic_types.abi.bytes19",
    "يث_بيدانتيك_أنواع_ابي_بايتات_2": "eth_pydantic_types.abi.bytes2",
    "يث_بيدانتيك_أنواع_ابي_بايتات_20": "eth_pydantic_types.abi.bytes20",
    "يث_بيدانتيك_أنواع_ابي_بايتات_21": "eth_pydantic_types.abi.bytes21",
    "يث_بيدانتيك_أنواع_ابي_بايتات_22": "eth_pydantic_types.abi.bytes22",
    "يث_بيدانتيك_أنواع_ابي_بايتات_23": "eth_pydantic_types.abi.bytes23",
    "يث_بيدانتيك_أنواع_ابي_بايتات_24": "eth_pydantic_types.abi.bytes24",
    "يث_بيدانتيك_أنواع_ابي_بايتات_25": "eth_pydantic_types.abi.bytes25",
    "يث_بيدانتيك_أنواع_ابي_بايتات_26": "eth_pydantic_types.abi.bytes26",
    "يث_بيدانتيك_أنواع_ابي_بايتات_27": "eth_pydantic_types.abi.bytes27",
    "يث_بيدانتيك_أنواع_ابي_بايتات_28": "eth_pydantic_types.abi.bytes28",
    "يث_بيدانتيك_أنواع_ابي_بايتات_29": "eth_pydantic_types.abi.bytes29",
    "يث_بيدانتيك_أنواع_ابي_بايتات_3": "eth_pydantic_types.abi.bytes3",
    "يث_بيدانتيك_أنواع_ابي_بايتات_30": "eth_pydantic_types.abi.bytes30",
    "يث_بيدانتيك_أنواع_ابي_بايتات_31": "eth_pydantic_types.abi.bytes31",
    "يث_بيدانتيك_أنواع_ابي_بايتات_32": "eth_pydantic_types.abi.bytes32",
    "يث_بيدانتيك_أنواع_ابي_بايتات_4": "eth_pydantic_types.abi.bytes4",
    "يث_بيدانتيك_أنواع_ابي_بايتات_5": "eth_pydantic_types.abi.bytes5",
    "يث_بيدانتيك_أنواع_ابي_بايتات_6": "eth_pydantic_types.abi.bytes6",
    "يث_بيدانتيك_أنواع_ابي_بايتات_7": "eth_pydantic_types.abi.bytes7",
    "يث_بيدانتيك_أنواع_ابي_بايتات_8": "eth_pydantic_types.abi.bytes8",
    "يث_بيدانتيك_أنواع_ابي_بايتات_9": "eth_pydantic_types.abi.bytes9",
    "يث_بيدانتيك_أنواع_ادريس_ادريس": "eth_pydantic_types.address.Address",
    "يث_بيدانتيك_أنواع_ادريس_ادريس_إلى_تشيكسوم_ادريس": "eth_pydantic_types.address.Address.to_checksum_address",
    "يث_بيدانتيك_أنواع_ادريس_ادريس_حدّث_ستشيما": "eth_pydantic_types.address.Address.update_schema",
    "يث_بيدانتيك_أنواع_ادريس_ادريس_ستشيما": "eth_pydantic_types.address.address_schema",
    "يث_بيدانتيك_أنواع_بيب_122_بيب_122_وري": "eth_pydantic_types.bip122.Bip122Uri",
    "يث_بيدانتيك_أنواع_بيب_122_بيب_122_وري_بارس": "eth_pydantic_types.bip122.Bip122Uri.parse",
    "يث_بيدانتيك_أنواع_بيب_122_بيب_122_وري_بارسيد": "eth_pydantic_types.bip122.Bip122Uri.parsed",
    "يث_بيدانتيك_أنواع_بيب_122_بيب_122_وري_نوع": "eth_pydantic_types.bip122.Bip122UriType",
    "يث_بيدانتيك_أنواع_سيرياليزيرس_إنشاء_هيكس_سيرياليزير": "eth_pydantic_types.serializers.create_hex_serializer",
    "يث_بيدانتيك_أنواع_سيرياليزيرس_سيرياليز_هيكس": "eth_pydantic_types.serializers.serialize_hex",
    "يث_بيدانتيك_أنواع_هيكس_أساس_أساس_هيكس": "eth_pydantic_types.hex.base.BaseHex",
    "يث_بيدانتيك_أنواع_هيكس_أساس_أساس_هيكس_حدّث_ستشيما": "eth_pydantic_types.hex.base.BaseHex.update_schema",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_باوند_هيكس_بايتات": "eth_pydantic_types.hex.bytes.BoundHexBytes",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_باوند_هيكس_بايتات_حدّث_ستشيما": "eth_pydantic_types.hex.bytes.BoundHexBytes.update_schema",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_باوند_هيكس_بايتات_فاليدات_حجم": "eth_pydantic_types.hex.bytes.BoundHexBytes.validate_size",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_هيكس_بايتات": "eth_pydantic_types.hex.bytes.HexBytes",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_هيكس_بايتات_20": "eth_pydantic_types.hex.bytes.HexBytes20",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_هيكس_بايتات_فاليدات_حجم": "eth_pydantic_types.hex.bytes.HexBytes.validate_size",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_هيكس_بايتات_فرومهيكس": "eth_pydantic_types.hex.bytes.HexBytes.fromhex",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_أساس_هيكس_صحيح": "eth_pydantic_types.hex.int.BaseHexInt",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_أساس_هيكس_صحيح_فاليدات_هيكس": "eth_pydantic_types.hex.int.BaseHexInt.validate_hex",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_أساس_هيكس_صحيح_فروم_بايتات": "eth_pydantic_types.hex.int.BaseHexInt.from_bytes",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_باوند_هيكس_صحيح": "eth_pydantic_types.hex.int.BoundHexInt",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_باوند_هيكس_صحيح_حدّث_ستشيما": "eth_pydantic_types.hex.int.BoundHexInt.update_schema",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_باوند_هيكس_صحيح_فاليدات_حجم": "eth_pydantic_types.hex.int.BoundHexInt.validate_size",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_هيكس_صحيح": "eth_pydantic_types.hex.int.HexInt",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_هيكس_صحيح_32": "eth_pydantic_types.hex.int.HexInt32",
    "يث_بيدانتيك_أنواع_هيكس_نص_أساس_هيكس_نص": "eth_pydantic_types.hex.str.BaseHexStr",
    "يث_بيدانتيك_أنواع_هيكس_نص_أساس_هيكس_نص_فاليدات_هيكس": "eth_pydantic_types.hex.str.BaseHexStr.validate_hex",
    "يث_بيدانتيك_أنواع_هيكس_نص_أساس_هيكس_نص_فروم_بايتات": "eth_pydantic_types.hex.str.BaseHexStr.from_bytes",
    "يث_بيدانتيك_أنواع_هيكس_نص_باوند_هيكس_نص": "eth_pydantic_types.hex.str.BoundHexStr",
    "يث_بيدانتيك_أنواع_هيكس_نص_باوند_هيكس_نص_حدّث_ستشيما": "eth_pydantic_types.hex.str.BoundHexStr.update_schema",
    "يث_بيدانتيك_أنواع_هيكس_نص_باوند_هيكس_نص_فاليدات_حجم": "eth_pydantic_types.hex.str.BoundHexStr.validate_size",
    "يث_بيدانتيك_أنواع_هيكس_نص_هيكس_نص": "eth_pydantic_types.hex.str.HexStr",
    "يث_بيدانتيك_أنواع_هيكس_نص_هيكس_نص_20": "eth_pydantic_types.hex.str.HexStr20",
    "يث_بيدانتيك_أنواع_هيكس_نص_هيكس_نص_فروم_بايتات": "eth_pydantic_types.hex.str.HexStr.from_bytes",
    "يث_بيدانتيك_أنواع_وتيلس_جلب_هاش_باتيرن": "eth_pydantic_types.utils.get_hash_pattern",
    "يث_بيدانتيك_أنواع_وتيلس_جلب_هاش_يكسامبليس": "eth_pydantic_types.utils.get_hash_examples",
    "يث_بيدانتيك_أنواع_وتيلس_حشو_ديريكتيون": "eth_pydantic_types.utils.PadDirection",
    "يث_بيدانتيك_أنواع_وتيلس_فاليدات_ادريس_حجم": "eth_pydantic_types.utils.validate_address_size",
    "يث_بيدانتيك_أنواع_وتيلس_فاليدات_بايتات_حجم": "eth_pydantic_types.utils.validate_bytes_size",
    "يث_بيدانتيك_أنواع_وتيلس_فاليدات_حجم": "eth_pydantic_types.utils.validate_size",
    "يث_بيدانتيك_أنواع_وتيلس_فاليدات_صحيح_حجم": "eth_pydantic_types.utils.validate_int_size",
    "يث_بيدانتيك_أنواع_وتيلس_فاليدات_نص_حجم": "eth_pydantic_types.utils.validate_str_size",
    "يث_بيدانتيك_أنواع_وتيلس_فاليدات_هيكس_نص": "eth_pydantic_types.utils.validate_hex_str",
    "يث_بيدانتيك_أنواع_وتيلس_فاليدات_ين_مدى": "eth_pydantic_types.utils.validate_in_range",
}

ETH_PYDANTIC_TYPES_CONSTS = {
    "يث_بيدانتيك_أنواع_ادريس_TYPE_تشيكينج": "eth_pydantic_types.address.TYPE_CHECKING",
    "يث_بيدانتيك_أنواع_ادريس_ادريس_باتيرن": "eth_pydantic_types.address.ADDRESS_PATTERN",
    "يث_بيدانتيك_أنواع_بيب_122_TYPE_تشيكينج": "eth_pydantic_types.bip122.TYPE_CHECKING",
    "يث_بيدانتيك_أنواع_هيكس_بايتات_TYPE_تشيكينج": "eth_pydantic_types.hex.bytes.TYPE_CHECKING",
    "يث_بيدانتيك_أنواع_هيكس_صحيح_TYPE_تشيكينج": "eth_pydantic_types.hex.int.TYPE_CHECKING",
    "يث_بيدانتيك_أنواع_هيكس_نص_TYPE_تشيكينج": "eth_pydantic_types.hex.str.TYPE_CHECKING",
    "يث_بيدانتيك_أنواع_وتيلس_TYPE_تشيكينج": "eth_pydantic_types.utils.TYPE_CHECKING",
    "يث_بيدانتيك_أنواع_وتيلس_حشو_ديريكتيون_LEFT": "eth_pydantic_types.utils.PadDirection.LEFT",
    "يث_بيدانتيك_أنواع_وتيلس_حشو_ديريكتيون_RIGHT": "eth_pydantic_types.utils.PadDirection.RIGHT",
}

IMPORT_MODULES = ['eth_pydantic_types', 'eth_pydantic_types.abi', 'eth_pydantic_types.address', 'eth_pydantic_types.bip122', 'eth_pydantic_types.hex.base', 'eth_pydantic_types.hex.bytes', 'eth_pydantic_types.hex.int', 'eth_pydantic_types.hex.str', 'eth_pydantic_types.serializers', 'eth_pydantic_types.utils']
IMPORT_CHECK = r"(?<![\w.])(?:eth_pydantic_types)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ETH_PYDANTIC_TYPES_HELP = [
    "# eth_pydantic_types - مكتبة eth_pydantic_types للغة APL",
]

_ETH_PYDANTIC_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eth_pydantic_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ETH_PYDANTIC_TYPES_CONSTS:
        return ETH_PYDANTIC_TYPES_CONSTS[word]
    if word in ETH_PYDANTIC_TYPES_FUNCS:
        return ETH_PYDANTIC_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ETH_PYDANTIC_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ETH_PYDANTIC_TYPES_TOKEN.sub(_eth_pydantic_types_replace, text)
