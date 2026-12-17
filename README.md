# Penguin Mod (Fabric 1.21.1)

Agrega:
- **Pingüino** (modelo y textura propios, cría, se alimenta/reproduce con pescado, drop de pluma, huevo generador).
- **Bioma Costa Helada** (`penguinmod:frozen_coast`) con colores propios de cielo, agua y pasto, y parches de **Hielo glacial**.
- **Bloques**: Hielo glacial y Ladrillos de hielo (texturas propias).
- **Estructuras** (Colonia de pingüinos): cabaña iglú, aguja glaciar y estanque helado. Generan pingüinos.
- Spawn natural en Costa Helada, Llanuras nevadas y Playa nevada.

## Compilar
Requisitos: JDK 21 y Gradle 8.8+ (o copia el `gradlew` de la plantilla oficial de Fabric).

    gradle wrapper --gradle-version 8.8   # solo la primera vez
    ./gradlew build                        # el .jar queda en build/libs/

Pon el jar (sin `-sources`) y Fabric API 0.105.0+1.21.1 en la carpeta `mods` de un perfil Fabric 1.21.1.

## Probar
    /locate biome penguinmod:frozen_coast
    /locate structure penguinmod:penguin_colony
    /give @s penguinmod:penguin_spawn_egg

## Regenerar texturas/estructuras
`python3 tools/generate_assets.py` (solo librería estándar). Edita ese script para cambiar colores o diseños.

## Compilar sin instalar nada (GitHub Actions)
1. Sube esta carpeta a un repositorio nuevo de GitHub.
2. Pestaña **Actions** → workflow **build** → espera a que termine (verde).
3. Abre la ejecución y descarga el artefacto **penguinmod-jar** (zip con el .jar dentro).
