"""aethon-template-pattern — Template Method pattern with setup/execute/teardown guarantee."""

from .async_base import AsyncTemplateMethod
from .base import TemplateMethod

__all__ = ["AsyncTemplateMethod", "TemplateMethod"]
