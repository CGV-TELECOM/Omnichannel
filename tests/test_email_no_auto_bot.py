"""Inbox email không tự giao AI Bot."""
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from app.services.v1.handle_chatwoot import chatbot


@pytest.mark.parametrize(
    ("payload", "expected"),
    [
        ({"channel": "Channel::Email"}, True),
        ({"inbox": {"channel_type": "Channel::Email"}}, True),
        ({"conversation": {"channel": "Channel::Email"}}, True),
        ({"channel": "Channel::WebWidget"}, False),
        ({"channel": "Channel::Api"}, False),
        ({}, False),
        (None, False),
    ],
)
def test_is_email_channel(payload, expected):
    assert chatbot.is_email_channel(payload) is expected


@pytest.mark.asyncio
async def test_email_conversation_not_auto_assigned():
    db = AsyncMock()
    ok, detail = await chatbot.maybe_auto_assign_ai_bot(
        db,
        tenant_id=uuid4(),
        account_id=1,
        conversation_id=1,
        conversation_payload={"id": 1, "channel": "Channel::Email"},
    )
    assert (ok, detail) == (False, "email_no_auto_bot")
    db.get.assert_not_called()
