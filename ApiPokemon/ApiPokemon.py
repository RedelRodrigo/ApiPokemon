"""Aplicación Pokémon con Reflex - Optimizada para rendimiento"""

import reflex as rx
from typing import List, Optional

from .models import PokemonData
from .services import PokemonService
from .components.ui import pokemon_card, loading_spinner, error_message, header


class PokemonState(rx.State):
    """Estado de la aplicación Pokémon."""

    pokemons: List[PokemonData] = []
    loading: bool = False
    error: Optional[str] = None
    current_page: int = 1
    pokemon_per_page: int = 20

    def load_pokemon_batch(
        self, start_id: int = 1, count: int = 20, replace: bool = False
    ):
        """Carga un lote de pokémon de forma síncrona."""
        self.loading = True
        self.error = None

        try:
            new_pokemons = PokemonService.fetch_pokemon_batch(start_id, count)

            # Actualizar estado
            if start_id == 1 or replace:
                self.pokemons = new_pokemons
            else:
                self.pokemons.extend(new_pokemons)

        except Exception as e:
            self.error = f"Error al cargar pokémon: {str(e)}"
        finally:
            self.loading = False

    def load_more_pokemon(self):
        """Carga más pokémon reemplazando los actuales."""
        self.current_page += 1
        start_id = (self.current_page - 1) * self.pokemon_per_page + 1
        self.load_pokemon_batch(start_id, self.pokemon_per_page, replace=True)
        # Desplazar hacia arriba
        return rx.scroll_to("head", align_to_top=True)

    def load_previous_pokemon(self):
        """Carga pokémon anteriores."""
        if self.current_page > 1:
            self.current_page -= 1
            start_id = (self.current_page - 1) * self.pokemon_per_page + 1
            self.load_pokemon_batch(start_id, self.pokemon_per_page, replace=True)
            # Desplazar hacia arriba
            return rx.scroll_to("head", align_to_top=True)

    def reload_pokemon(self):
        """Recarga los pokémon desde el inicio."""
        self.current_page = 1
        self.load_pokemon_batch(1, self.pokemon_per_page)
        # Desplazar hacia arriba
        return rx.scroll_to("head", align_to_top=True)


def pokemon_grid() -> rx.Component:
    """Grid de pokémon con carga condicional."""
    return rx.cond(
        PokemonState.loading,
        loading_spinner(),
        rx.cond(
            PokemonState.error,
            error_message(PokemonState.error),
            rx.vstack(
                # Grid de pokémon
                rx.grid(
                    rx.foreach(
                        PokemonState.pokemons,
                        pokemon_card,
                    ),
                    columns=rx.breakpoints(initial="1", sm="2", md="3", lg="4", xl="5"),
                    spacing="4",
                    width="100%",
                ),
                # Navegación de páginas
                rx.cond(
                    PokemonState.pokemons.length() > 0,
                    rx.vstack(
                        rx.text(
                            f"Página {PokemonState.current_page} - Pokémon {((PokemonState.current_page - 1) * PokemonState.pokemon_per_page) + 1} al {PokemonState.current_page * PokemonState.pokemon_per_page}",
                            size="2",
                            color="gray",
                            text_align="center",
                        ),
                        rx.hstack(
                            # Botón anterior
                            rx.cond(
                                PokemonState.current_page > 1,
                                rx.button(
                                    "← Anteriores",
                                    on_click=PokemonState.load_previous_pokemon,
                                    variant="outline",
                                    size="3",
                                    loading=PokemonState.loading,
                                ),
                                rx.box(),  # Espacio vacío cuando no hay botón anterior
                            ),
                            # Botón siguiente
                            rx.button(
                                "Siguientes →",
                                on_click=PokemonState.load_more_pokemon,
                                variant="outline",
                                size="3",
                                loading=PokemonState.loading,
                            ),
                            justify="between",
                            width="100%",
                            spacing="4",
                        ),
                        spacing="3",
                        width="100%",
                        padding="10px 0",
                    ),
                ),
                spacing="6",
                width="70vw",
            ),
        ),
    )


def index() -> rx.Component:
    """Página principal de la aplicación."""
    return rx.container(
        header(),
        rx.container(
            rx.vstack(
                rx.heading("PokéDex", size="8", text_align="center", margin_bottom="4"),
                rx.text(
                    "Explora el mundo de los Pokémon",
                    size="4",
                    text_align="center",
                    color="gray",
                    margin_bottom="6",
                ),
                rx.button(
                    "Cargar primeros Pokémon (1 - 20)",
                    on_click=PokemonState.reload_pokemon,
                    size="3",
                    variant="solid",
                    margin_bottom="6",
                ),
                pokemon_grid(),
                spacing="4",
                align="center",
            ),
            align_items="center",
            width="100%",
            margin="0 auto",
            padding="6",
        ),
        width="100%",
    )


# Configuración de la aplicación
app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
        "css/general.css",
    ],
)
app.add_page(index, title="PokéDex - Reflex")
