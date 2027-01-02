"""Gen 3 VGC finalists for the Teams app's "Orre Cup Finals" page: both teams from the final
of each Orre Cup, as registered on the event's open teamsheets.

Official VGC only began in 2009, on Gen 4. Orre Colosseum is the format today's players use as
"Gen 3 VGC": doubles, bring six and pick four, Gen 1-3 Pokémon only. The Orre Cup is its main
tournament series.

Each Pokémon is "Name | Item | Ability | move, move, move, move". The sheets don't list natures
or EVs. These are real tournament teams, so they are never edited to fit this hack:
generate_guide.member_builder() marks anything the hack does differently.

Sources: orrecolosseum.wordpress.com/tournaments (results and teamsheets, Orre Cup 13-20) and
play.limitlesstcg.com (Orre Cup 11 and 12). Cups before 11 published no text teamsheets.
"""

# Ruleset -> what it allows, shown on the page.
FORMATS = {
    'Standard': 'Standard Orre Colosseum rules: no box legendaries (Mewtwo, Lugia, Ho-Oh, Kyogre, Groudon, Rayquaza) and no mythicals.',
    'PL2005': 'Pokémon League 2005 rules: the Standard rules played at level 50, as in the official 2005 Japanese circuit.',
    'Limited': 'Limited rules: no legendary Pokémon at all.',
    'GS Cup': 'GS Cup rules: up to two box legendaries per team, like the official VGC 2010, 2016, 2019 and 2022 rules.',
    'Realgam': 'Realgam rules: up to two box legendaries or mythicals per team.',
    'Under': 'Under rules: the strongest and most common Pokémon are banned.',
    'JAA 2006': 'Journey Across America rules, from the official 2006 US Video Game National Championships: box legendaries allowed without a limit, no mythicals.',
}

# (cup number, date, ruleset, [(champion, team), (runner-up, team)]), newest first
FINALS = [
    (20, '2026-07-12', 'Standard', [
        ('Josh M&S', [
            'Smeargle | Salac Berry | Own Tempo | Fake Out, Super Fang, Spore, Helping Hand',
            'Raikou | Lum Berry | Pressure | Thunderbolt, Crunch, Calm Mind, Protect',
            'Latias | Cheri Berry | Levitate | Dragon Claw, Reflect, Thunder Wave, Protect',
            'Zapdos | Magnet | Pressure | Thunderbolt, Hidden Power [Grass], Substitute, Protect',
            'Arcanine | White Herb | Intimidate | Overheat, Extreme Speed, Charm, Protect',
            'Snorlax | Leftovers | Thick Fat | Return, Earthquake, Curse, Protect',
        ]),
        ('Tepigace', [
            'Latias | Cheri Berry | Levitate | Dragon Claw, Icy Wind, Helping Hand, Protect',
            'Latios | Lum Berry | Levitate | Dragon Claw, Thunderbolt, Calm Mind, Protect',
            'Tauros | Choice Band | Intimidate | Double-Edge, Return, Earthquake, Hidden Power [Ghost]',
            'Medicham | White Herb | Pure Power | Fake Out, Brick Break, Shadow Ball, Detect',
            'Swampert | Leftovers | Torrent | Earthquake, Hydro Pump, Ice Beam, Protect',
            'Moltres | Charcoal | Pressure | Flamethrower, Hidden Power [Grass], Substitute, Protect',
        ]),
    ]),
    (19, '2025-12-14', 'Realgam', [
        ('Charliezard', [
            'Articuno | Petaya Berry | Pressure | Agility, Substitute, Ice Beam, Protect',
            'Zapdos | Magnet | Pressure | Thunder, Hidden Power [Ice], Thunder Wave, Detect',
            'Groudon | Choice Band | Drought | Earthquake, Ancient Power, Hidden Power [Ghost], Sleep Talk',
            'Kyogre | Mystic Water | Drizzle | Hydro Pump, Thunder, Calm Mind, Protect',
            'Registeel | Chesto Berry | Clear Body | Amnesia, Rest, Thunder Wave, Seismic Toss',
            'Snorlax | Quick Claw | Thick Fat | Self-Destruct, Return, Earthquake, Protect',
        ]),
        ('Tepigace', [
            'Ludicolo | Leftovers | Swift Swim | Fake Out, Sunny Day, Giga Drain, Ice Beam',
            'Latias | Bright Powder | Levitate | Thunder, Ice Beam, Thunder Wave, Protect',
            'Snorlax | Quick Claw | Thick Fat | Body Slam, Shadow Ball, Self-Destruct, Protect',
            'Mewtwo | Lum Berry | Pressure | Psychic, Self-Destruct, Light Screen, Protect',
            'Groudon | Salac Berry | Drought | Earthquake, Hidden Power [Ghost], Swords Dance, Endure',
            'Gengar | Silk Scarf | Levitate | Curse, Explosion, Shadow Ball, Protect',
        ]),
    ]),
    (18, '2025-08-24', 'PL2005', [
        ('oopsgtg', [
            'Metagross | Sitrus Berry | Clear Body | Meteor Mash, Earthquake, Explosion, Protect',
            'Latias | Lum Berry | Levitate | Dragon Claw, Reflect, Thunder Wave, Protect',
            'Zapdos | Salac Berry | Pressure | Thunderbolt, Hidden Power [Ice], Substitute, Detect',
            'Snorlax | Choice Band | Thick Fat | Double-Edge, Self-Destruct, Earthquake, Shadow Ball',
            'Arcanine | White Herb | Intimidate | Overheat, Helping Hand, Charm, Protect',
            'Latios | Leftovers | Levitate | Dragon Claw, Calm Mind, Substitute, Protect',
        ]),
        ('oktimok', [
            'Starmie | Never-Melt Ice | Natural Cure | Hydro Pump, Ice Beam, Psychic, Protect',
            'Arcanine | White Herb | Intimidate | Overheat, Extreme Speed, Helping Hand, Protect',
            'Latias | Cheri Berry | Levitate | Dragon Claw, Icy Wind, Light Screen, Protect',
            'Snorlax | Leftovers | Thick Fat | Frustration, Earthquake, Curse, Protect',
            'Zapdos | Magnet | Pressure | Thunderbolt, Hidden Power [Grass], Substitute, Detect',
            'Metagross | Lum Berry | Clear Body | Meteor Mash, Earthquake, Explosion, Protect',
        ]),
    ]),
    (17, '2025-06-08', 'Limited', [
        ('oopsgtg', [
            'Metagross | Choice Band | Clear Body | Meteor Mash, Earthquake, Explosion, Sludge Bomb',
            'Salamence | Salac Berry | Intimidate | Dragon Claw, Flamethrower, Hidden Power [Grass], Protect',
            'Snorlax | White Herb | Thick Fat | Double-Edge, Self-Destruct, Shadow Ball, Protect',
            'Swampert | Leftovers | Torrent | Earthquake, Hydro Pump, Icy Wind, Protect',
            'Jolteon | Petaya Berry | Volt Absorb | Thunderbolt, Hidden Power [Ice], Substitute, Protect',
            'Gengar | Lum Berry | Levitate | Thunderbolt, Giga Drain, Will-O-Wisp, Protect',
        ]),
        ('MunchVGC', [
            'Snorlax | Choice Band | Thick Fat | Return, Body Slam, Earthquake, Shadow Ball',
            'Metagross | Lum Berry | Clear Body | Meteor Mash, Earthquake, Explosion, Protect',
            'Gyarados | Leftovers | Intimidate | Hidden Power [Flying], Earthquake, Dragon Dance, Protect',
            'Marowak | Thick Club | Lightning Rod | Bonemerang, Earthquake, Hidden Power [Rock], Protect',
            'Starmie | Bright Powder | Natural Cure | Hydro Pump, Psychic, Icy Wind, Protect',
            'Gengar | White Herb | Levitate | Explosion, Thunderbolt, Substitute, Protect',
        ]),
    ]),
    (16, '2025-03-29', 'Standard', [
        ('MISSINGNO', [
            'Snorlax | Leftovers | Thick Fat | Return, Earthquake, Curse, Protect',
            'Metagross | Lum Berry | Clear Body | Meteor Mash, Earthquake, Protect, Explosion',
            'Zapdos | Salac Berry | Pressure | Thunderbolt, Hidden Power [Ice], Substitute, Detect',
            'Gengar | White Herb | Levitate | Giga Drain, Fire Punch, Will-O-Wisp, Shadow Ball',
            'Latias | Cheri Berry | Levitate | Dragon Breath, Light Screen, Reflect, Swagger',
            'Swampert | Quick Claw | Torrent | Hydro Pump, Earthquake, Ice Beam, Protect',
        ]),
        ('ADV_Fella', [
            'Starmie | Leftovers | Natural Cure | Hydro Pump, Ice Beam, Substitute, Protect',
            'Aerodactyl | Choice Band | Rock Head | Rock Slide, Double-Edge, Earthquake, Hidden Power [Rock]',
            'Hariyama | Iapapa Berry | Guts | Brick Break, Hidden Power [Ghost], Fake Out, Helping Hand',
            'Raikou | Lum Berry | Pressure | Thunderbolt, Crunch, Calm Mind, Protect',
            'Moltres | White Herb | Pressure | Overheat, Hidden Power [Grass], Substitute, Protect',
            'Marowak | Thick Club | Lightning Rod | Earthquake, Bonemerang, Return, Protect',
        ]),
    ]),
    (15, '2024-12-07', 'GS Cup', [
        ('KrystalKiwii', [
            'Kyogre | Chesto Berry | Drizzle | Hydro Pump, Ice Beam, Thunder, Protect',
            'Latios | Quick Claw | Levitate | Solar Beam, Ice Beam, Thunder, Protect',
            'Groudon | Lum Berry | Drought | Earthquake, Rock Slide, Protect, Swords Dance',
            'Ludicolo | Bright Powder | Swift Swim | Fake Out, Icy Wind, Hydro Pump, Solar Beam',
            'Metagross | Leftovers | Clear Body | Explosion, Icy Wind, Protect, Meteor Mash',
            'Snorlax | Silk Scarf | Thick Fat | Return, Protect, Self-Destruct, Shadow Ball',
        ]),
        ('Mosquito', [
            'Kyogre | Leftovers | Drizzle | Hydro Pump, Thunder, Protect, Ice Beam',
            'Mewtwo | Lum Berry | Pressure | Ice Beam, Thunder, Protect, Self-Destruct',
            'Snorlax | Quick Claw | Thick Fat | Body Slam, Shadow Ball, Protect, Self-Destruct',
            'Ludicolo | Cheri Berry | Swift Swim | Hydro Pump, Ice Beam, Leech Seed, Fake Out',
            'Metagross | Chesto Berry | Clear Body | Meteor Mash, Shadow Ball, Protect, Explosion',
            'Gengar | Choice Band | Levitate | Shadow Ball, Sludge Bomb, Explosion, Confuse Ray',
        ]),
    ]),
    (14, '2024-10-26', 'Standard', [
        ('Josh M&S', [
            'Metagross | Lum Berry | Clear Body | Meteor Mash, Earthquake, Explosion, Protect',
            'Latios | Cheri Berry | Levitate | Psychic, Dragon Claw, Calm Mind, Protect',
            'Zapdos | Magnet | Pressure | Thunderbolt, Hidden Power [Grass], Substitute, Detect',
            'Clefable | Bright Powder | Cute Charm | Icy Wind, Sing, Protect, Follow Me',
            'Ninjask | White Herb | Speed Boost | Protect, Swords Dance, Substitute, Baton Pass',
            'Shedinja | Persim Berry | Wonder Guard | Shadow Ball, Hidden Power [Fighting], Protect, Swords Dance',
        ]),
        ('MISSINGNO', [
            'Snorlax | Quick Claw | Thick Fat | Return, Earthquake, Curse, Protect',
            'Metagross | Lum Berry | Clear Body | Meteor Mash, Earthquake, Protect, Explosion',
            'Zapdos | Leftovers | Pressure | Thunderbolt, Hidden Power [Ice], Substitute, Detect',
            'Gengar | White Herb | Levitate | Giga Drain, Fire Punch, Will-O-Wisp, Shadow Ball',
            'Latias | Cheri Berry | Levitate | Dragon Breath, Light Screen, Reflect, Swagger',
            'Swampert | Scope Lens | Torrent | Hydro Pump, Earthquake, Ice Beam, Protect',
        ]),
    ]),
    (13, '2024-06-29', 'Under', [
        ('Nnico Iosi', [
            'Kangaskhan | Lum Berry | Early Bird | Fake Out, Return, Earthquake, Protect',
            'Misdreavus | Cheri Berry | Levitate | Swagger, Thunder Wave, Shadow Ball, Protect',
            'Steelix | Persim Berry | Sturdy | Earthquake, Iron Tail, Explosion, Protect',
            'Crobat | Choice Band | Inner Focus | Sludge Bomb, Shadow Ball, Aerial Ace, Hidden Power [Ground]',
            'Lapras | Leftovers | Water Absorb | Hydro Pump, Ice Beam, Icy Wind, Protect',
            'Espeon | Bright Powder | Synchronize | Psychic, Calm Mind, Hidden Power [Ice], Protect',
        ]),
        ('zee', [
            'Shiftry | Bright Powder | Chlorophyll | Fake Out, Explosion, Shadow Ball, Protect',
            'Exeggutor | Petaya Berry | Chlorophyll | Sunny Day, Psychic, Solar Beam, Explosion',
            'Charizard | Charcoal | Blaze | Flamethrower, Fire Blast, Hidden Power [Ice], Protect',
            'Haunter | Lum Berry | Levitate | Sunny Day, Thunderbolt, Explosion, Destiny Bond',
            'Flygon | Leftovers | Levitate | Hidden Power [Rock], Earthquake, Substitute, Protect',
            'Kangaskhan | Silk Scarf | Early Bird | Fake Out, Double-Edge, Earthquake, Sunny Day',
        ]),
    ]),
    (12, '2024-04-27', 'Standard', [
        ('Mosquito', [
            'Metagross | Choice Band | Clear Body | Meteor Mash, Earthquake, Shadow Ball, Explosion',
            'Latias | Lum Berry | Levitate | Dragon Claw, Reflect, Protect, Light Screen',
            'Zapdos | Bright Powder | Pressure | Thunderbolt, Hidden Power [Grass], Detect, Substitute',
            'Snorlax | Leftovers | Thick Fat | Return, Earthquake, Protect, Curse',
            'Raikou | Magnet | Pressure | Thunderbolt, Crunch, Protect, Calm Mind',
            'Marowak | Thick Club | Lightning Rod | Earthquake, Hidden Power [Ghost], Protect, Ancient Power',
        ]),
        ('For 4LOM', [
            'Metagross | Leftovers | Clear Body | Protect, Explosion, Meteor Mash, Earthquake',
            'Latias | Lum Berry | Levitate | Protect, Thunder Wave, Reflect, Dragon Claw',
            'Zapdos | Magnet | Pressure | Protect, Substitute, Thunderbolt, Hidden Power [Grass]',
            'Snorlax | Silk Scarf | Thick Fat | Protect, Self-Destruct, Return, Earthquake',
            'Starmie | Mystic Water | Natural Cure | Protect, Hydro Pump, Ice Beam, Psychic',
            'Marowak | Thick Club | Lightning Rod | Protect, Earthquake, Ancient Power, Hidden Power [Ghost]',
        ]),
    ]),
    (11, '2023-12-02', 'JAA 2006', [
        ('Mosquito', [
            'Snorlax | Quick Claw | Thick Fat | Body Slam, Shadow Ball, Protect, Self-Destruct',
            'Mewtwo | Lum Berry | Pressure | Ice Beam, Thunderbolt, Protect, Substitute',
            'Lugia | Leftovers | Pressure | Icy Wind, Toxic, Protect, Substitute',
            'Shedinja | Rawst Berry | Wonder Guard | Shadow Ball, Toxic, Protect, Baton Pass',
            'Kyogre | White Herb | Drizzle | Hydro Pump, Ice Beam, Protect, Thunder',
            'Groudon | Salac Berry | Drought | Earthquake, Hidden Power [Ghost], Protect, Swords Dance',
        ]),
        ('Commode-O Dragon', [
            'Zapdos | Bright Powder | Pressure | Thunder Wave, Extrasensory, Detect, Thunderbolt',
            'Kyogre | Mystic Water | Drizzle | Ice Beam, Hydro Pump, Thunder, Protect',
            'Groudon | Leftovers | Drought | Bulk Up, Earthquake, Rock Slide, Protect',
            'Metagross | Silk Scarf | Clear Body | Shadow Ball, Protect, Brick Break, Explosion',
            'Lugia | Choice Band | Pressure | Aeroblast, Earthquake, Shadow Ball, Facade',
            'Mewtwo | Lum Berry | Pressure | Icy Wind, Reflect, Light Screen, Protect',
        ]),
    ]),
]
