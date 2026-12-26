class LLMError(Exception):
    """Base class for all LLM provider failures."""


class LLMTimeoutError(LLMError):
    """The provider did not respond in time."""


class LLMUnavailableError(LLMError):
    """The upstream service can't take the request right now, but trying again later should work."""


class LLMInvalidResponseError(LLMError):
    """The provider responded, but the output was empty or failed schema validation."""