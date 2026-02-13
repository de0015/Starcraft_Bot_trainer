# StarCraft II Zerg Bot

A StarCraft II bot written in Python using the Python-SC2 library. This bot plays as Zerg and implements a basic macro and micro management system.

## Features

- **Resource Management**: Builds drones to gather minerals and vespene gas
- **Base Expansion**: Expands to multiple bases for resource efficiency
- **Military Building Construction**: Builds spawning pool, roach warren, and evolution chamber
- **Unit Production**: Trains zerglings and roaches based on available supply
- **Unit Upgrades**: Applies upgrades to improve unit performance
- **Combat Logic**: Attacks enemy units and structures with idle units

## Requirements

- Python 3.7+
- StarCraft II with API enabled
- Python-SC2 library

## Installation

1. Install the Python-SC2 library:
   ```
   pip install sc2
   ```

2. Ensure StarCraft II is installed with the API enabled

## Running the Bot

To run the bot:
```
python "Starcraft 2 Bot.py"
```

The bot will automatically start a game against a Terran computer opponent on the "AbyssalReefLE" map in real-time mode.

## Code Structure

The bot is structured as a single class `SentdeBot` that inherits from `sc2.BotAI`. Key methods include:

- `build_workers()` - Manages drone production
- `build_overlords()` - Ensures adequate supply
- `expand()` - Handles base expansion
- `build_extractor()` - Builds vespene gas extractors
- `build_offensive_buildings()` - Constructs military buildings
- `build_offensive_units()` - Trains zerglings
- `build_offensive_force()` - Trains roaches
- `upgrade_units()` - Upgrades unit capabilities
- `attack()` - Implements combat logic
- `find_target()` - Determines targets for attacking units

## Strategy

The bot implements a basic Zerg strategy that:
1. Prioritizes resource gathering through drone production
2. Expands to multiple bases for resource efficiency
3. Builds extractors to gather vespene gas
4. Constructs military buildings in sequence
5. Trains zerglings and roaches in response to available supply
6. Upgrades units for better performance
7. Attacks with idle units when sufficient force is available

## License

This project is created for educational purposes and is not affiliated with Blizzard Entertainment or the StarCraft II game.