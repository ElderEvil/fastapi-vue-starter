from markupsafe import escape

from app.core.config import settings
from app.utils import (
    generate_new_account_email,
    generate_reset_password_email,
    generate_test_email,
)


def test_email_templates() -> None:
    address = "alex+mail@example.com"
    account = generate_new_account_email(address, "Alex & Sam", "A<b>&c").html_content
    assert "Alex &amp; Sam" in account
    assert "A&lt;b&gt;&amp;c" in account
    assert f'href="{settings.FRONTEND_HOST}"' in account

    reset = generate_reset_password_email(address, address, "abc.xyz-123").html_content
    link = f"{settings.FRONTEND_HOST}/reset-password?token=abc.xyz-123"
    assert reset.count(f'href="{link}"') == 2
    assert f">{link}</a>" in reset
    assert f"expires in {settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS} hours" in reset
    assert address in reset

    message = generate_test_email(address).html_content
    assert address in message
    for html in (account, reset, message):
        assert "{{" not in html
        assert str(escape(settings.PROJECT_NAME)) in html
