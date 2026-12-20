from typing import TYPE_CHECKING

from fearModule import FearClient, Module

# Type checking needed because
# "ty" cannot resolve path starting with "."
# so we ignore "import not found" and adding
# type checking manually.
# For FearClient its necessary that imports of handlers start with "."

if TYPE_CHECKING:
    from handlers import example

from .handlers import example  # ty: ignore[import-not-found]


class Example(Module):
    name: str = "Example"
    version: str = "0.0.0"
    author: str = "Author"

    def __init__(self, client: FearClient) -> None:
        super().__init__(client)

    def on_load(self) -> None:
        self.add_commands([example.command])

    def on_unload(self) -> None:
        pass
