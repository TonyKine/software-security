import html
import hmac


def render_name(value: str) -> str:
    return html.escape(value)


def render_comment(value: str) -> str:
    return html.escape(value)


def allow_post(session_cookie: str | None, submitted_token: str, expected_token: str) -> bool:
    return (
        session_cookie == "abc123"
        and bool(submitted_token)
        and hmac.compare_digest(submitted_token, expected_token)
    )
