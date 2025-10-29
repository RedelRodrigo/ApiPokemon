# PokéDex - Aplicación Pokémon con Reflex

Una aplicación web moderna y optimizada que muestra información de Pokémon utilizando la PokéAPI.

## Características

- **Interfaz moderna**: Diseño clean y responsive con cards atractivas
- **Carga optimizada**: Peticiones asíncronas en paralelo para máximo rendimiento
- **Paginación inteligente**: Carga inicial de 20 pokémon con botón "Cargar más"
- **Información completa**: Nombre, ID, imagen, tipos, altura y peso de cada pokémon
- **Tipos con colores**: Badges de tipos con esquema de colores temático
- **Responsive**: Se adapta a diferentes tamaños de pantalla
- **Modo oscuro**: Soporte para tema claro y oscuro

## Tecnologías utilizadas

- **Reflex**: Framework web moderno para Python
- **httpx**: Cliente HTTP asíncrono para máxima performance
- **PokéAPI**: API REST para obtener datos de pokémon
- **Tailwind**: Framework CSS para estilos

## Estructura del proyecto

```
ApiPokemon/
├── ApiPokemon/
│   ├── components/
│   │   ├── __init__.py
│   │   └── ui.py              # Componentes de interfaz
│   ├── models.py              # Modelos de datos
│   ├── services.py            # Servicios para API
│   └── ApiPokemon.py          # Aplicación principal
├── requirements.txt
└── rxconfig.py
```

## Instalación y ejecución

1. **Instalar dependencias**:

   ```bash
   pip install -r requirements.txt
   ```

2. **Ejecutar la aplicación**:

   ```bash
   reflex run
   ```

3. **Abrir en el navegador**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8001

## Uso

1. Al abrir la aplicación, verás el título "PokéDex"
2. Haz clic en el botón "Cargar Pokémon" para obtener los primeros 20 pokémon
3. Observa las tarjetas con información detallada de cada pokémon
4. Usa el botón "Cargar más Pokémon" para obtener más datos
5. Cambia entre modo claro y oscuro con el botón en la esquina superior

## Optimizaciones implementadas

- **Carga paralela**: Múltiples peticiones HTTP simultáneas
- **Lazy loading**: Imágenes se cargan solo cuando son necesarias
- **Estado reactivo**: Actualizaciones eficientes de la interfaz
- **Manejo de errores**: Gestión robusta de fallos de conexión
- **Responsive design**: Grid adaptativo según tamaño de pantalla

## API utilizada

La aplicación consume la [PokéAPI](https://pokeapi.co/) para obtener:

- Datos básicos del pokémon (nombre, ID, altura, peso)
- Imágenes oficiales de alta calidad
- Tipos de pokémon con información de categorías

## Desarrollo

Para extender la aplicación:

1. **Agregar nuevos componentes**: Crear en `components/`
2. **Nuevos servicios**: Añadir en `services.py`
3. **Modelos de datos**: Definir en `models.py`
4. **Estados**: Modificar `PokemonState` en `ApiPokemon.py`

La aplicación está diseñada para ser fácilmente extensible y mantenible.
