"""数据验证工具"""

import re
from typing import Tuple


def validate_phone(phone: str) -> Tuple[bool, str]:
    """验证电话号码

    Args:
        phone: 电话号码

    Returns:
        Tuple[bool, str]: (是否有效, 错误信息)
    """
    pattern = r"^1[3-9]\d{9}$"
    if re.match(pattern, phone):
        return True, ""
    return False, "Invalid phone number format"


def validate_id_card(id_card: str) -> Tuple[bool, str]:
    """验证身份证号

    Args:
        id_card: 身份证号

    Returns:
        Tuple[bool, str]: (是否有效, 错误信息)
    """
    if len(id_card) not in [18, 15]:
        return False, "ID card length must be 15 or 18"

    if len(id_card) == 18:
        pattern = r"^[1-9]\d{5}(18|19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]$"
    else:
        pattern = r"^[1-9]\d{5}\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{2}$"

    if re.match(pattern, id_card):
        return True, ""
    return False, "Invalid ID card format"


def validate_email(email: str) -> Tuple[bool, str]:
    """验证邮箱

    Args:
        email: 邮箱地址

    Returns:
        Tuple[bool, str]: (是否有效, 错误信息)
    """
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if re.match(pattern, email):
        return True, ""
    return False, "Invalid email format"
