"""Modelos de datos para la aplicación Pokémon."""

import reflex as rx
from typing import List


class PokemonData(rx.Base):
    """Modelo de datos para un pokémon."""

    id: int
    name: str
    image: str
    height: int
    weight: int
    types: List[str]
