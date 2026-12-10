from datetime import timedelta

import environ

env = environ.Env()

# JWT configuration
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(
        days=env.int(
            "ACCESS_TOKEN_LIFETIME_DAYS",
            default=1,
        ),
    ),

    "REFRESH_TOKEN_LIFETIME": timedelta(
        days=env.int(
            "REFRESH_TOKEN_LIFETIME_DAYS",
            default=1,
        ),
    ),

    "ROTATE_REFRESH_TOKENS": env.bool(
        "ROTATE_REFRESH_TOKENS",
        default=False,
    ),

    "BLACKLIST_AFTER_ROTATION": env.bool(
        "BLACKLIST_AFTER_ROTATION",
        default=False,
    ),

    "AUTH_HEADER_TYPES": (
        env.str(
            "AUTH_HEADER_TYPES",
            default="Bearer",
        ),
    ),
}
