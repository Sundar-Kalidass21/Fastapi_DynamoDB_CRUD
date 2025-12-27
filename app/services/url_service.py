from datetime import datetime, timedelta
from dynamodb import table
from utils.short_code import generate_short_code

def create_short_url(original_url: str, expiry_days: int):
    short_code = generate_short_code()

    expires_at = int(
        (datetime.utcnow() + timedelta(days=expiry_days)).timestamp()
    )

    table.put_item(
        Item={
            "short_code": short_code,
            "original_url": original_url,
            "created_at": datetime.utcnow().isoformat(),
            "click_count": 0,
            "expires_at": expires_at,
        }
    )
    return short_code


def resolve_short_url(short_code: str):
    response = table.get_item(Key={"short_code": short_code})
    return response.get("Item")
