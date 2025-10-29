"""Componentes UI para la aplicación Pokémon."""

import reflex as rx
from ..models import PokemonData


def pokemon_type_badge(type_name) -> rx.Component:
    """Badge para un tipo de pokémon."""
    # Diccionario de colores específicos para tipos de Pokémon
    type_colors = {
        "normal": "#A8A878",
        "fire": "#F08030",
        "water": "#6890F0",
        "electric": "#F8D030",
        "grass": "#78C850",
        "ice": "#98D8D8",
        "fighting": "#C03028",
        "poison": "#A040A0",
        "ground": "#E0C068",
        "flying": "#A890F0",
        "psychic": "#F85888",
        "bug": "#A8B820",
        "rock": "#B8A038",
        "ghost": "#705898",
        "dragon": "#7038F8",
        "dark": "#705848",
        "steel": "#B8B8D0",
        "fairy": "#EE99AC",
    }

    return rx.box(
        rx.text(
            type_name.capitalize(),
            font_size="12px",
            font_weight="500",
            text_align="center",
            color=rx.cond(
                type_name.lower().contains("electric")
                | type_name.lower().contains("ice")
                | type_name.lower().contains("ground")
                | type_name.lower().contains("steel")
                | type_name.lower().contains("fairy"),
                "black",
                "white",
            ),
        ),
        bg=rx.match(
            type_name.lower(),
            ("normal", type_colors["normal"]),
            ("fire", type_colors["fire"]),
            ("water", type_colors["water"]),
            ("electric", type_colors["electric"]),
            ("grass", type_colors["grass"]),
            ("ice", type_colors["ice"]),
            ("fighting", type_colors["fighting"]),
            ("poison", type_colors["poison"]),
            ("ground", type_colors["ground"]),
            ("flying", type_colors["flying"]),
            ("psychic", type_colors["psychic"]),
            ("bug", type_colors["bug"]),
            ("rock", type_colors["rock"]),
            ("ghost", type_colors["ghost"]),
            ("dragon", type_colors["dragon"]),
            ("dark", type_colors["dark"]),
            ("steel", type_colors["steel"]),
            ("fairy", type_colors["fairy"]),
            "#68D391",  # default color
        ),
        padding="4px 8px",
        border_radius="12px",
        display="inline-block",
        min_width="40px",
    )


def pokemon_card(pokemon: PokemonData) -> rx.Component:
    """Componente de tarjeta de pokémon optimizado."""
    return rx.card(
        rx.vstack(
            # Imagen del pokémon
            rx.image(
                src=pokemon.image,
                alt=f"Imagen de {pokemon.name}",
                width="150px",
                height="150px",
                object_fit="contain",
                loading="lazy",  # Carga perezosa para optimización
            ),
            # Información del pokémon
            rx.vstack(
                rx.heading(pokemon.name, size="4", weight="bold"),
                rx.text(f"ID: #{pokemon.id}", size="2", color="gray"),
                rx.hstack(
                    rx.foreach(
                        pokemon.types,
                        pokemon_type_badge,
                    ),
                    spacing="2",
                ),
                rx.text("Altura: " + pokemon.height.to(str) + "0cm", size="1"),
                rx.text("Peso: " + pokemon.weight.to(str) + "00g", size="1"),
                spacing="2",
                align="center",
            ),
            spacing="3",
            align="center",
            padding="4",
        ),
        width="280px",
        height="400px",
        variant="surface",
        style={
            "transition": "transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out",
            "_hover": {
                "transform": "translateY(-30px)",
                "box_shadow": "0 10px 25px rgba(255,255,0,.2)",
            },
        },
    )


def loading_spinner() -> rx.Component:
    """Spinner de carga optimizado."""
    return rx.center(
        rx.vstack(
            rx.spinner(size="3"),
            rx.text("Cargando pokémon...", size="2", color="gray"),
            spacing="3",
        ),
        height="200px",
    )


def error_message(error: str) -> rx.Component:
    """Mensaje de error."""
    return rx.center(
        rx.callout(
            error,
            icon="triangle-alert",
            color_scheme="red",
            variant="soft",
        ),
        height="200px",
    )


def header() -> rx.Component:
    """Header de la aplicación."""
    return rx.hstack(
        rx.hstack(
            rx.image(
                src="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/items/poke-ball.png",
                width="40px",
                height="40px",
            ),
            rx.heading("PokéDex", size="6", weight="bold"),
            spacing="2",
            align="center",
        ),
        rx.hstack(
            rx.color_mode.button(position="static"),
            spacing="2",
        ),
        justify="between",
        align="center",
        width="100%",
        padding="4",
        border_bottom="1px solid var(--accent-6)",
        id="head",
    )
