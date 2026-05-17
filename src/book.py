from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    id: int
    author: str
    title: str
