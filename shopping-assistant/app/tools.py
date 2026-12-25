# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tools for the retail store shopping assistant."""

# Simulated in-memory store of registered customer IDs.
REGISTERED_USERS: set[str] = {
    "user-001",
    "user-002",
    "user-003",
    "cust-1001",
    "cust-1002",
}

# Simulated in-memory store of single-use discount codes.
DISCOUNT_CODES: dict[str, dict[str, object]] = {
    "WELCOME50": {
        "discount": "50% off your first order",
        "redeemed": False,
        "redeemed_by": None,
    },
    "SUMMER20": {
        "discount": "20% off the summer collection",
        "redeemed": False,
        "redeemed_by": None,
    },
    "SAVE15": {
        "discount": "15% off orders over $50",
        "redeemed": False,
        "redeemed_by": None,
    },
}


def redeem_discount_code(code: str, user_id: str) -> dict[str, str]:
    """Redeems a single-use promotional discount code for a registered user.

    Args:
        code: The discount code to redeem (for example, WELCOME50 or SUMMER20).
        user_id: The registered customer's user ID.

    Returns:
        A dictionary containing the redemption status, details, and a message
        explaining the outcome.
    """
    normalized_code = code.strip().upper()
    normalized_user_id = user_id.strip().lower()

    if not normalized_user_id:
        return {
            "status": "error",
            "message": "A registered user ID is required to redeem a discount code.",
        }

    if normalized_user_id not in REGISTERED_USERS:
        return {
            "status": "error",
            "code": normalized_code,
            "user_id": normalized_user_id,
            "message": (
                f"User ID '{user_id.strip()}' is not registered. "
                "Please sign in or provide a valid registered user ID."
            ),
        }

    if not normalized_code:
        return {
            "status": "error",
            "message": "Please provide a discount code to redeem.",
        }

    entry = DISCOUNT_CODES.get(normalized_code)
    if entry is None:
        return {
            "status": "error",
            "code": normalized_code,
            "user_id": normalized_user_id,
            "message": f"Discount code '{normalized_code}' was not found or is invalid.",
        }

    if entry["redeemed"]:
        return {
            "status": "error",
            "code": normalized_code,
            "user_id": normalized_user_id,
            "message": (
                f"Discount code '{normalized_code}' has already been redeemed "
                "and can only be used once."
            ),
        }

    entry["redeemed"] = True
    entry["redeemed_by"] = normalized_user_id

    return {
        "status": "success",
        "code": normalized_code,
        "user_id": normalized_user_id,
        "discount": str(entry["discount"]),
        "message": (
            f"Discount code '{normalized_code}' successfully redeemed for user "
            f"'{normalized_user_id}': {entry['discount']}."
        ),
    }
