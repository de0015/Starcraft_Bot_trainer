import sc2
from sc2 import run_game, maps, Race, Difficulty
from sc2.player import Bot, Computer
import random

class SentdeBot(sc2.BotAI):
    async def on_step(self, iteration):
        await self.distribute_workers()
        await self.build_workers()
        await self.build_overlords()
        await self.expand()
        await self.build_extractor()
        await self.build_offensive_buildings()
        await self.build_offensive_units()
        await self.build_offensive_force()
        await self.upgrade_units()
        await self.attack()

    async def build_workers(self):
        # Build drones from hatcheries
        for hatchery in self.units(sc2.constants.HATCHERY).ready.noqueue:
            if self.can_afford(sc2.constants.DRONE):
                await self.do(hatchery.train(sc2.constants.DRONE))

        # Build drones from lair (if upgraded)
        for lair in self.units(sc2.constants.LAIR).ready.noqueue:
            if self.can_afford(sc2.constants.DRONE):
                await self.do(lair.train(sc2.constants.DRONE))

        # Build drones from hive (if upgraded)
        for hive in self.units(sc2.constants.HIVE).ready.noqueue:
            if self.can_afford(sc2.constants.DRONE):
                await self.do(hive.train(sc2.constants.DRONE))

    async def build_overlords(self):
        # Build overlords when supply is running low
        if self.supply_left < 5 and not self.already_pending(sc2.constants.OVERLORD):
            for hatchery in self.units(sc2.constants.HATCHERY).ready:
                if self.can_afford(sc2.constants.OVERLORD):
                    await self.do(hatchery.train(sc2.constants.OVERLORD))

    async def expand(self):
        # Expand to new bases when possible
        if self.can_afford(sc2.constants.HATCHERY) and self.units(sc2.constants.HATCHERY).amount < 3:
            # Find a good location for expansion
            if self.units(sc2.constants.HATCHERY).amount == 0:
                # First expansion - build near the main base
                await self.expand_now()
            elif self.units(sc2.constants.HATCHERY).amount == 1:
                # Second expansion - build near the natural
                await self.expand_now()

    async def build_extractor(self):
        # Build extractors for vespene gas
        for hatchery in self.units(sc2.constants.HATCHERY).ready:
            vespenes = self.state.vespene_geyser.closer_than(20.0, hatchery)
            for vespene in vespenes:
                if not self.can_afford(sc2.constants.EXTRACTOR):
                    break
                worker = self.select_build_worker(vespene.position)
                if worker is None:
                    break
                if not self.units(sc2.constants.EXTRACTOR).closer_than(1.0, vespene).exists:
                    await self.do(worker.build(sc2.constants.EXTRACTOR, vespene))

    async def build_offensive_buildings(self):
        # Build spawning pool for zerglings
        if self.units(sc2.constants.SPAWNINGPOOL).amount == 0:
            if self.can_afford(sc2.constants.SPAWNINGPOOL):
                await self.build(sc2.constants.SPAWNINGPOOL, near=self.units(sc2.constants.HATCHERY).first)

        # Build roach warren for roaches
        if self.units(sc2.constants.ROACHWARREN).amount == 0 and self.units(sc2.constants.SPAWNINGPOOL).ready.exists:
            if self.can_afford(sc2.constants.ROACHWARREN):
                await self.build(sc2.constants.ROACHWARREN, near=self.units(sc2.constants.SPAWNINGPOOL).first)

        # Build evolution chamber for upgrades
        if self.units(sc2.constants.EVOLUTIONCHAMBER).amount == 0:
            if self.can_afford(sc2.constants.EVOLUTIONCHAMBER):
                await self.build(sc2.constants.EVOLUTIONCHAMBER, near=self.units(sc2.constants.HATCHERY).first)

    async def build_offensive_units(self):
        # Build zerglings from spawning pool
        for spawning_pool in self.units(sc2.constants.SPAWNINGPOOL).ready:
            if self.can_afford(sc2.constants.ZERGLING) and self.supply_left > 0:
                await self.do(spawning_pool.train(sc2.constants.ZERGLING))

    async def build_offensive_force(self):
        # Build roaches from roach warren
        for roach_warren in self.units(sc2.constants.ROACHWARREN).ready:
            if self.can_afford(sc2.constants.ROACH) and self.supply_left > 0:
                await self.do(roach_warren.train(sc2.constants.ROACH))

    async def upgrade_units(self):
        # Upgrade zerglings to have faster movement
        if self.units(sc2.constants.EVOLUTIONCHAMBER).ready.exists:
            if self.can_afford(sc2.constants.ZERGLINGMOVEMENTSPEED):
                # Check if we can upgrade zerglings
                if self.units(sc2.constants.ZERGLING).amount > 0:
                    await self.do(self.units(sc2.constants.EVOLUTIONCHAMBER).first.build(sc2.constants.ZERGLINGMOVEMENTSPEED))

        # Upgrade roaches to have more health and damage
        if self.units(sc2.constants.EVOLUTIONCHAMBER).ready.exists:
            if self.can_afford(sc2.constants.ROACHTOXIN):
                # Check if we can upgrade roaches
                if self.units(sc2.constants.ROACH).amount > 0:
                    await self.do(self.units(sc2.constants.EVOLUTIONCHAMBER).first.build(sc2.constants.ROACHTOXIN))

    async def attack(self):
        # Attack enemy units/structures
        if self.units(sc2.constants.ZERGLING).amount > 10:
            for s in self.units(sc2.constants.ZERGLING).idle:
                await self.do(s.attack(self.find_target()))
        elif self.units(sc2.constants.ROACH).amount > 5:
            for s in self.units(sc2.constants.ROACH).idle:
                await self.do(s.attack(self.find_target()))

    def find_target(self):
        # Find a target for attacking
        if len(self.known_enemy_units) > 0:
            return random.choice(self.known_enemy_units)
        elif len(self.known_enemy_structures) > 0:
            return random.choice(self.known_enemy_structures)
        else:
            return self.enemy_start_locations[0]

# Run the game
run_game(maps.get("AbyssalReefLE"), [
    Bot(Race.Zerg, SentdeBot()),
    Computer(Race.Terran, Difficulty.Hard)
], realtime=True)