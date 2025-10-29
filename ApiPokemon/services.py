"""Servicios para interactuar con la API de Pokémon."""

import requests
import concurrent.futures
from typing import List
from .models import PokemonData


class PokemonService:
    """Servicio para obtener datos de pokémon de la API."""

    BASE_URL = "https://pokeapi.co/api/v2/pokemon"

    @staticmethod
    def fetch_pokemon(pokemon_id: int) -> PokemonData:
        """Obtiene datos de un pokémon específico."""
        try:
            response = requests.get(
                f"{PokemonService.BASE_URL}/{pokemon_id}", timeout=10.0
            )
            response.raise_for_status()
            data = response.json()

            return PokemonData(
                id=data["id"],
                name=data["name"].capitalize(),
                image=data["sprites"]["other"]["official-artwork"]["front_default"]
                or data["sprites"]["front_default"],
                height=data["height"],
                weight=data["weight"],
                types=[t["type"]["name"] for t in data["types"]],
            )
        except Exception as e:
            raise Exception(f"Error al obtener pokémon {pokemon_id}: {str(e)}")

    @staticmethod
    def fetch_pokemon_batch(start_id: int, count: int) -> List[PokemonData]:
        """Obtiene un lote de pokémon de forma concurrente."""
        pokemon_list = []

        # Usar ThreadPoolExecutor para paralelizar las peticiones
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            # Crear tareas para cada pokémon
            futures = []
            for pokemon_id in range(start_id, start_id + count):
                future = executor.submit(PokemonService.fetch_pokemon, pokemon_id)
                futures.append(future)

            # Procesar resultados
            for future in concurrent.futures.as_completed(futures):
                try:
                    pokemon = future.result()
                    pokemon_list.append(pokemon)
                except Exception as e:
                    print(f"Error cargando pokémon: {e}")

        # Ordenar por ID para mantener orden consistente
        pokemon_list.sort(key=lambda p: p.id)
        return pokemon_list
