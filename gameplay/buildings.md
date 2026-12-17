# Buildings

Patch: EU5 1.4.10 (build 27086590).

## File location

Buildings live in `in_game/common/buildings/` and use UTF-8 with BOM. Production methods live in `in_game/common/production_methods/`.

## Structure

Example from the Building modding page:

```paradox
zz_mymod_palace = {
    is_foreign = no
    pop_type = nobles
    max_levels = 1
    employment_size = noble_cultural_employment
    category = cultural_category
    town = yes
    city = yes
    expensive = yes
    build_time = cultural_building_time

    country_potential = {
        always = no
    }

    allow = {
        always = no
    }

    modifier = {
        local_cultural_tradition = 0.33
        local_cultural_influence = 0.33
        local_crown_estate_power = 0.25
    }

    possible_production_methods = {
        capital_building_maintenance
    }

    custom_tags = {
        unique_palace
    }

    construction_demand = capital_building_construction
}
```

## Fields

- `is_foreign`: whether the building can be built by a foreign country.
- `pop_type`: the pop type that works in the building.
- `max_levels`: maximum building levels.
- `employment_size`: the employment system key.
- `category`: building category.
- `town`, `city`: whether the building can be built in a town or city.
- `expensive`: whether the building is expensive.
- `build_time`: build time value.
- `country_potential`: trigger block for the country.
- `allow`: trigger block for the location.
- `modifier`: location modifier.
- `possible_production_methods`: list of production method keys.
- `custom_tags`: custom tags for the building.
- `construction_demand`: construction demand key.

## Modifier blocks

The Building modding page lists these modifier blocks:

- `modifier`
- `raw_modifier`
- `market_center_modifier`
- `capital_modifier`
- `capital_country_modifier`
- `foreign_country_modifier`

Use the block that matches the scope of the effect. Confirm the exact scope of each block in `script_docs`.

## Production methods

Production methods are defined in `common/production_methods`. Reference them by key in `possible_production_methods`.

## Employment systems

`employment_size` references an employment system key. Confirm the key in `script_docs`.

## AI fields

The Building modding page lists these AI fields:

- `important_for_AI`
- `AI_ignore_available_worker_flag`
- `AI_optimization_flag_coastal`
- `ai_foreign_ignore_naval_range`

## Road types

Road types are a separate building-related system. Confirm the road type definition and fields in `script_docs` before adding one.

## Anti-patterns

- Using a building key without a unique prefix.
- Using a production method key that does not exist.
- Using an employment system key that does not exist.
- Using a modifier block for the wrong scope.
- Forgetting `country_potential` or `allow` and making the building always available.
- Using an unconfirmed AI field.
- Editing a base game building file directly.

Orientation: buildings are not a counted surface in the linked list pages. The v1.4.10 pack covers 1,662 effects and 73 define groups that buildings interact with. Confirm building syntax against script_docs for the target patch.
