from types import ModuleType

import pytest

from hitl_research_agent import pdf


@pytest.fixture(scope="session")
def prep() -> ModuleType:
    return pdf
