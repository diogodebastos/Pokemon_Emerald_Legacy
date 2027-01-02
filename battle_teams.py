"""Competitive teams for the Teams app's "Battle Frontier Teams" and "Smogon Singles" pages.

These are other players' real teams, credited and linked, never edited to fit this hack:
generate_guide.py marks anything the hack does differently. Each Pokémon is
"Name | Item | Ability | Nature | EVs | move, move, move, move". Where a source offered two
options for one slot, the first is kept.

Sources:
  Smogon OU      smogon.com/forums/threads/adv-ou-sample-teams.3687813 (sets on pokepast.es)
  Smogon Ubers   smogon.com/forums/threads/ubers-old-gens-hub.3714123/post-9462710
  Frontier       smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697
                 (records as of 2027-01-02) and the posts linked from each entry
  Speedrun       pastebin.com/c796fkZT (werster) and pastebin.com/sfm7CdS2 (a later runner)
"""

OU_URL = 'https://www.smogon.com/forums/threads/adv-ou-sample-teams.3687813/'
UBERS_URL = 'https://www.smogon.com/forums/threads/ubers-old-gens-hub.3714123/post-9462710'
RECORDS_URL = 'https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/'

# (name, author, style, paste url, what it does, team), easiest to learn first
OU = [
    ('Big 5 + Starmie', 'UD', 'Balance · Spikes + sand', 'https://pokepast.es/f6229d2c867e21d6',
     'The standard Tyranitar, Skarmory, Spikes team and the best one to learn the tier with. Skarmory lays Spikes, sand and Toxic wear everything down, Gengar stops Rapid Spin and threatens Explosion, and Starmie clears the other side’s Spikes.', [
        'Skarmory | Leftovers | Keen Eye | Careful | 252 HP / 8 Def / 248 SpD | Spikes, Protect, Roar, Toxic',
        'Blissey | Leftovers | Natural Cure | Modest | 252 Def / 252 SpA / 4 Spe | Soft-Boiled, Ice Beam, Toxic, Fire Blast',
        'Tyranitar | Leftovers | Sand Stream | Adamant | 248 HP / 196 Atk / 12 Def / 52 SpD | Focus Punch, Rock Slide, Hidden Power [Bug], Earthquake',
        'Swampert | Leftovers | Torrent | Relaxed | 240 HP / 136 Def / 40 SpA / 48 SpD / 44 Spe | Earthquake, Ice Beam, Hydro Pump, Protect',
        'Gengar | Leftovers | Levitate | Timid | 168 HP / 164 SpD / 176 Spe | Will-O-Wisp, Thunderbolt, Ice Punch, Explosion',
        'Starmie | Leftovers | Natural Cure | Timid | 4 HP / 252 SpA / 252 Spe | Hydro Pump, Ice Beam, Thunderbolt, Rapid Spin',
    ]),
    ('El clásico', 'Hclat', 'Offense · Spikes', 'https://pokepast.es/9283210847f806ee',
     'The same Spikes plan with no Blissey. Dragon Dance Tyranitar opens holes and Choice Band Aerodactyl cleans up. There is no Electric resist apart from Swampert, so play around Thunderbolts.', [
        'Tyranitar | Leftovers | Sand Stream | Adamant | 252 HP / 80 Atk / 176 Spe | Dragon Dance, Hidden Power [Bug], Earthquake, Rock Slide',
        'Skarmory | Leftovers | Keen Eye | Careful | 248 HP / 244 SpD / 16 Spe | Spikes, Drill Peck, Protect, Roar',
        'Swampert | Leftovers | Torrent | Bold | 252 HP / 168 Def / 88 SpD | Protect, Surf, Toxic, Refresh',
        'Gengar | Leftovers | Levitate | Modest | 80 HP / 16 SpA / 236 SpD / 176 Spe | Taunt, Will-O-Wisp, Giga Drain, Thunderbolt',
        'Zapdos | Leftovers | Pressure | Modest | 252 HP / 60 SpA / 196 Spe | Thunderbolt, Protect, Hidden Power [Ice], Toxic',
        'Aerodactyl | Choice Band | Rock Head | Jolly | 224 Atk / 32 SpD / 252 Spe | Earthquake, Rock Slide, Double-Edge, Hidden Power [Bug]',
    ]),
    ('Suicune + MiloDol (“Vir5in”)', 'Kerts', 'Stall · Spikes', 'https://pokepast.es/8cdc78b2d46f0515',
     'Wins the Spikes war slowly: Skarmory lays them, Claydol spins them away, Blissey and Milotic absorb hits, and Dugtrio traps what they can’t beat.', [
        'Blissey | Leftovers | Natural Cure | Bold | 4 HP / 252 Def / 252 SpA | Seismic Toss, Ice Beam, Aromatherapy, Soft-Boiled',
        'Skarmory | Leftovers | Keen Eye | Careful | 248 HP / 248 SpD / 12 Spe | Spikes, Drill Peck, Roar, Protect',
        'Milotic | Leftovers | Marvel Scale | Bold | 252 HP / 252 Def / 4 Spe | Surf, Toxic, Refresh, Recover',
        'Claydol | Leftovers | Levitate | Sassy | 252 HP / 116 Def / 44 SpA / 96 SpD | Earthquake, Psychic, Rapid Spin, Rest',
        'Suicune | Leftovers | Pressure | Bold | 252 HP / 240 Def / 16 Spe | Roar, Surf, Calm Mind, Rest',
        'Dugtrio | Choice Band | Arena Trap | Jolly | 252 Atk / 4 SpD / 252 Spe | Earthquake, Hidden Power [Bug], Aerial Ace, Screech',
    ]),
    ('Blue Offense', 'Noitu', 'Offense · Magneton', 'https://pokepast.es/63eda9d8d491d6a4',
     'Magneton traps and removes Skarmory. After that Salamence, Metagross, Snorlax and Heracross have nothing solid left to hit into.', [
        'Suicune | Leftovers | Pressure | Modest | 100 HP / 252 SpA / 156 Spe | Hydro Pump, Calm Mind, Ice Beam, Roar',
        'Snorlax | Leftovers | Immunity | Adamant | 16 HP / 244 Atk / 116 Def / 116 SpD / 16 Spe | Body Slam, Earthquake, Shadow Ball, Self-Destruct',
        'Magneton | Magnet | Magnet Pull | Timid | 68 HP / 252 SpA / 188 Spe | Thunderbolt, Hidden Power [Fire], Rain Dance, Thunder Wave',
        'Salamence | Leftovers | Intimidate | Rash | 4 Atk / 252 SpA / 252 Spe | Dragon Claw, Fire Blast, Hidden Power [Grass], Brick Break',
        'Metagross | Choice Band | Clear Body | Adamant | 68 HP / 252 Atk / 188 Spe | Meteor Mash, Earthquake, Rock Slide, Explosion',
        'Heracross | Salac Berry | Swarm | Adamant | 252 Atk / 4 SpD / 252 Spe | Substitute, Swords Dance, Megahorn, Rock Slide',
    ]),
    ('Quad Band', 'M Dragon', 'Offense · four Choice Bands', 'https://pokepast.es/61590463ee85d456',
     'Tyranitar and Metagross dent the walls early, Dugtrio finishes them, and Aerodactyl sweeps. The simplest team here to pilot.', [
        'Zapdos | Leftovers | Pressure | Calm | 252 HP / 20 Def / 236 SpD | Thunderbolt, Hidden Power [Grass], Toxic, Rest',
        'Tyranitar | Choice Band | Sand Stream | Adamant | 168 HP / 212 Atk / 128 Spe | Rock Slide, Focus Punch, Earthquake, Hidden Power [Bug]',
        'Swampert | Leftovers | Torrent | Bold | 252 HP / 216 Def / 28 SpD / 12 Spe | Surf, Toxic, Protect, Refresh',
        'Aerodactyl | Choice Band | Rock Head | Jolly | 4 HP / 252 Atk / 252 Spe | Rock Slide, Double-Edge, Earthquake, Hidden Power [Bug]',
        'Dugtrio | Choice Band | Arena Trap | Jolly | 252 Atk / 4 SpD / 252 Spe | Earthquake, Hidden Power [Bug], Aerial Ace, Rock Slide',
        'Metagross | Choice Band | Clear Body | Adamant | 196 HP / 252 Atk / 60 Spe | Meteor Mash, Explosion, Earthquake, Rock Slide',
    ]),
    ('Skarmory Beatdown', 'ADV Community', 'Offense · no Spikes', 'https://pokepast.es/e541f7be8713393c',
     'Metagross and Snorlax lure Skarmory in and wreck it with Explosion and Focus Punch, which clears the way for Dragon Dance Salamence and Calm Mind Suicune.', [
        'Metagross | Choice Band | Clear Body | Jolly | 252 Atk / 12 Def / 244 Spe | Meteor Mash, Earthquake, Explosion, Double-Edge',
        'Snorlax | Leftovers | Immunity | Adamant | 24 HP / 176 Atk / 108 Def / 184 SpD / 16 Spe | Body Slam, Focus Punch, Earthquake, Self-Destruct',
        'Suicune | Leftovers | Pressure | Modest | 228 HP / 212 SpA / 68 Spe | Calm Mind, Surf, Rest, Sleep Talk',
        'Claydol | Leftovers | Levitate | Adamant | 112 HP / 240 Atk / 8 Def / 148 Spe | Earthquake, Explosion, Rapid Spin, Rock Slide',
        'Tyranitar | Leftovers | Sand Stream | Quiet | 184 HP / 244 SpA / 80 Spe | Crunch, Pursuit, Fire Blast, Brick Break',
        'Salamence | Leftovers | Intimidate | Adamant | 116 HP / 252 Atk / 140 Spe | Dragon Dance, Hidden Power [Flying], Rock Slide, Earthquake',
    ]),
]

# Same shape; the sets are written out in the thread itself, so there is no paste to link.
UBERS = [
    ('Rain Boomspam', 'Holy Ghost', 'Offense · rain', '',
     'Kyogre’s rain makes Thunder never miss. Mewtwo, Snorlax, Forretress and Metagross trade themselves for the special walls with Explosion and Self-Destruct, and then Latios sweeps.', [
        'Mewtwo | Lum Berry | Pressure | Hasty | 4 Def / 252 SpA / 252 Spe | Thunder, Ice Beam, Self-Destruct, Fire Blast',
        'Latios | Soul Dew | Levitate | Timid | 4 HP / 252 SpA / 252 Spe | Recover, Refresh, Thunder, Ice Beam',
        'Kyogre | Leftovers | Drizzle | Bold | 252 HP / 240 Def / 16 Spe | Hydro Pump, Ice Beam, Calm Mind, Thunder Wave',
        'Snorlax | Leftovers | Thick Fat | Adamant | 76 HP / 96 Atk / 84 Def / 252 SpD | Body Slam, Self-Destruct, Curse, Rest',
        'Forretress | Leftovers | Sturdy | Relaxed | 252 HP / 4 Atk / 252 Def | Spikes, Rapid Spin, Explosion, Earthquake',
        'Metagross | Choice Band | Clear Body | Adamant | 240 HP / 240 Atk / 28 Spe | Meteor Mash, Earthquake, Pursuit, Explosion',
    ]),
    ('Heracross Rain', '0kay', 'Offense · rain + Spikes', '',
     'Skarmory’s Spikes plus Choice Band Deoxys soften everything for a Swords Dance Heracross or Calm Mind Latios finish.', [
        'Kyogre | Leftovers | Drizzle | Bold | 252 HP / 232 Def / 24 Spe | Surf, Roar, Calm Mind, Rest',
        'Blissey | Leftovers | Natural Cure | Calm | 188 HP / 68 Def / 252 SpD | Soft-Boiled, Toxic, Seismic Toss, Aromatherapy',
        'Latios | Soul Dew | Levitate | Modest | 4 HP / 252 SpA / 252 Spe | Calm Mind, Ice Beam, Thunder, Recover',
        'Skarmory | Leftovers | Keen Eye | Bold | 252 HP / 252 Def / 4 SpD | Pursuit, Toxic, Spikes, Whirlwind',
        'Heracross | Salac Berry | Swarm | Adamant | 12 HP / 244 Atk / 252 Spe | Megahorn, Hidden Power [Rock], Substitute, Swords Dance',
        'Deoxys-Attack | Choice Band | Pressure | Lonely | 252 Atk / 4 SpA / 252 Spe | Shadow Ball, Superpower, Extreme Speed, Pursuit',
    ]),
    ('SubCM Mewtwo Rain', 'Inspirited', 'Balance · rain + Spikes', '',
     'Mewtwo sets up Calm Mind behind a Substitute while Kyogre spreads paralysis and Forretress keeps Spikes up.', [
        'Kyogre | Leftovers | Drizzle | Modest | 236 HP / 220 Def / 16 SpA / 36 Spe | Thunder Wave, Ice Beam, Hydro Pump, Thunder',
        'Mewtwo | Leftovers | Pressure | Modest | 204 HP / 84 SpA / 220 Spe | Calm Mind, Thunder, Ice Beam, Substitute',
        'Latios | Soul Dew | Levitate | Modest | 4 HP / 252 SpA / 252 Spe | Thunder, Ice Beam, Recover, Refresh',
        'Forretress | Leftovers | Sturdy | Impish | 248 HP / 84 Atk / 176 SpD | Spikes, Rapid Spin, Explosion, Earthquake',
        'Snorlax | Leftovers | Immunity | Adamant | 104 HP / 140 Atk / 252 SpD / 12 Spe | Body Slam, Curse, Protect, Shadow Ball',
        'Deoxys-Attack | Choice Band | Pressure | Lonely | 252 Atk / 4 SpA / 252 Spe | Superpower, Shadow Ball, Extreme Speed, Pursuit',
    ]),
    ('Spikes-Stacking Rainstall', 'various users', 'Stall · rain + Spikes', '',
     'Lugia phazes, Forretress and Deoxys-Defense control the field, and Calm Mind Latias or Kyogre ends it.', [
        'Kyogre | Leftovers | Drizzle | Bold | 252 HP / 224 Def / 32 Spe | Surf, Calm Mind, Rest, Roar',
        'Forretress | Leftovers | Sturdy | Adamant | 252 HP / 80 Atk / 168 SpD / 8 Spe | Spikes, Rapid Spin, Explosion, Earthquake',
        'Blissey | Leftovers | Natural Cure | Calm | 4 HP / 252 Def / 252 SpD | Heal Bell, Seismic Toss, Soft-Boiled, Toxic',
        'Lugia | Leftovers | Pressure | Impish | 252 HP / 160 Def / 96 Spe | Reflect, Toxic, Whirlwind, Recover',
        'Latias | Soul Dew | Levitate | Timid | 160 HP / 96 SpA / 252 Spe | Thunder, Ice Beam, Recover, Calm Mind',
        'Deoxys-Defense | Leftovers | Pressure | Calm | 252 HP / 76 Def / 180 SpD | Toxic, Knock Off, Taunt, Recover',
    ]),
    ('Dusclops Sunstall (“RED!”)', 'Exiline', 'Stall · sun + Spikes', '',
     'Groudon’s sun weakens Kyogre, Dusclops blocks Rapid Spin so Spikes stay, and Ho-Oh and Lugia outlast the rest.', [
        'Groudon | Leftovers | Drought | Adamant | 252 HP / 196 SpD / 60 Spe | Earthquake, Hidden Power [Ghost], Overheat, Swords Dance',
        'Forretress | Leftovers | Sturdy | Careful | 248 HP / 244 SpD / 16 Spe | Hidden Power [Fire], Explosion, Spikes, Rapid Spin',
        'Ho-Oh | Leftovers | Pressure | Adamant | 192 HP / 252 Atk / 64 Spe | Hidden Power [Flying], Shadow Ball, Sacred Fire, Recover',
        'Blissey | Leftovers | Natural Cure | Calm | 252 Def / 252 SpD / 4 Spe | Toxic, Light Screen, Heal Bell, Soft-Boiled',
        'Lugia | Leftovers | Pressure | Bold | 252 HP / 176 Def / 72 SpD / 8 Spe | Toxic, Reflect, Whirlwind, Recover',
        'Dusclops | Leftovers | Pressure | Sassy | 252 HP / 44 Atk / 20 Def / 12 SpA / 180 SpD | Shadow Ball, Pursuit, Will-O-Wisp, Rest',
    ]),
    ('Deoxys-Attack Sunstall', 'Ismakhil', 'Stall · sun + Spikes', '',
     'A similar sun core, with Deoxys-Attack in the last slot to revenge-kill anything that gets through.', [
        'Groudon | Leftovers | Drought | Careful | 252 HP / 24 Def / 232 SpD | Earthquake, Hidden Power [Ghost], Toxic, Protect',
        'Forretress | Leftovers | Sturdy | Calm | 252 HP / 244 SpD / 12 Spe | Hidden Power [Fire], Explosion, Rapid Spin, Spikes',
        'Blissey | Leftovers | Natural Cure | Careful | 8 HP / 252 Def / 248 SpD | Seismic Toss, Toxic, Heal Bell, Soft-Boiled',
        'Latias | Soul Dew | Levitate | Bold | 252 HP / 192 Def / 64 Spe | Thunder, Ice Beam, Calm Mind, Recover',
        'Ho-Oh | Leftovers | Pressure | Careful | 252 HP / 80 Atk / 92 Def / 84 SpD | Shadow Ball, Sacred Fire, Toxic, Recover',
        'Deoxys-Attack | Spell Tag | Pressure | Naughty | 252 Atk / 4 SpA / 252 Spe | Superpower, Shadow Ball, Extreme Speed, Fire Punch',
    ]),
]

# The one team for every facility except the Factory: what all-Gold-Symbols speedrunners use.
SPEEDRUN = [
    'Latios | Lum Berry | Levitate | Modest | 28 HP / 252 SpA / 228 Spe | Psychic, Thunderbolt, Dragon Claw, Calm Mind',
    'Metagross | Choice Band | Clear Body | Adamant | 44 HP / 252 Atk / 212 Spe | Meteor Mash, Earthquake, Shadow Ball, Explosion',
    'Swampert | Leftovers | Torrent | Brave | 100 HP / 132 Atk / 28 Def / 140 SpA / 108 Spe | Surf, Earthquake, Ice Beam, Protect',
]

# What changes between facilities in the speedrun: (facility, lead order, set changes)
SPEEDRUN_SWAPS = [
    ('Tower', 'Latios, Metagross, Swampert', 'None'),
    ('Dome', 'Chosen each match', 'None'),
    ('Palace', 'Metagross, Latios, Swampert', 'Delete Latios’s Calm Mind and Metagross’s Shadow Ball and Explosion. Swampert swaps Protect for Rock Slide.'),
    ('Arena', 'Latios, Metagross, Swampert; Metagross first from battle 43', 'Swampert swaps Protect for Rock Slide. From battle 43, give Quick Claw to Metagross and Choice Band to Swampert.'),
    ('Pike', 'Latios, Metagross, Swampert', 'None'),
    ('Pyramid', 'Depends on the round’s wild Pokémon', 'Metagross swaps Explosion for Brick Break.'),
]

# (anchor, facility, [(mode, streak, player, level and platform, source, video, why, team)], notes)
FRONTIER = [
    ('tower', 'Battle Tower', [
        ('Singles', '3,003 wins and still going', 'Adedede', 'Lv. 50, emulator',
         'https://pokepast.es/dd440666810a9ed9', '',
         'Nothing here tries to win fast. Blissey and Skarmory drain the lead’s PP and lower its Attack, then Latios sets up Calm Mind behind a Substitute in front of something harmless. It is slow: expect long battles.', [
            'Skarmory | Chesto Berry | Sturdy | Bold | 252 HP / 140 Def / 116 SpD | Protect, Rest, Whirlwind, Torment',
            'Blissey | Leftovers | Natural Cure | Timid | 52 HP / 252 Def / 28 SpD / 172 Spe | Protect, Substitute, Soft-Boiled, Growl',
            'Latios | Lum Berry | Levitate | Timid | 172 HP / 108 Def / 4 SpA / 4 SpD / 220 Spe | Substitute, Calm Mind, Recover, Dragon Claw',
        ]),
        ('Doubles', '1,120 wins and still going', 'derekrw', 'Lv. 50, real cartridge',
         'https://www.smogon.com/forums/posts/11070329', '',
         'Latios and Tauros hit first from turn 1. Latios, Gengar and their Levitate let Tauros click Choice Band Earthquake freely, and Intimidate covers the rest. Use Protect on Latios or Gengar when a slow Quick Claw user is out.', [
            'Latios | Lum Berry | Levitate | Timid | 28 HP / 12 Def / 236 SpA / 4 SpD / 228 Spe | Thunderbolt, Ice Beam, Psychic, Protect',
            'Tauros | Choice Band | Intimidate | Jolly | 36 HP / 252 Atk / 220 Spe | Return, Earthquake, Double-Edge, Hidden Power [Ghost]',
            'Gengar | Cheri Berry | Levitate | Timid | 4 HP / 44 Def / 236 SpA / 4 SpD / 220 Spe | Thunderbolt, Ice Punch, Perish Song, Protect',
            'Metagross | Leftovers | Clear Body | Jolly | 4 HP / 252 Atk / 252 Spe | Shadow Ball, Earthquake, Brick Break, Protect',
        ]),
    ], [
        'For just the Gold Symbol (70 wins), the all-in-one team above is enough and much faster.',
    ]),
    ('dome', 'Battle Dome', [
        ('Singles', '125 tournaments and still going', 'Kommo-o', 'Lv. 50, real cartridge',
         'https://www.smogon.com/forums/posts/8871509', '',
         'You see the other team first and pick two, so three attackers that each win a different matchup beat a balanced trio. Slaking removes one Pokémon at once, Latias or Suicune sets up on the other.', [
            'Slaking | Choice Band | Truant | Jolly | 252 Atk / 60 SpD / 198 Spe | Hyper Beam, Earthquake, Shadow Ball, Double-Edge',
            'Latias | Lum Berry | Levitate | Modest | 92 HP / 188 SpA / 230 Spe | Psychic, Ice Beam, Calm Mind, Thunderbolt',
            'Suicune | Leftovers | Pressure | Bold | 236 HP / 124 Def / 2 SpD / 148 Spe | Surf, Rest, Calm Mind, Substitute',
        ]),
        ('Doubles', '200 tournaments', 'Jheisinho', 'Lv. 50, emulator',
         'https://www.smogon.com/forums/posts/10423956', '',
         'Perish Song: Kangaskhan’s Fake Out buys the turn, Lapras sings, and both stall behind Protect and Substitute. Bring Latios with Kangaskhan when you would rather just attack. It relies on ties counting as wins, which needs the top seed.', [
            'Lapras | Lum Berry | Shell Armor | Calm | 108 HP / 244 Def / 60 SpD / 96 Spe | Protect, Rest, Substitute, Perish Song',
            'Kangaskhan | Leftovers | Early Bird | Jolly | 252 HP / 4 Atk / 4 Def / 116 SpD / 132 Spe | Fake Out, Protect, Substitute, Double-Edge',
            'Latios | Cheri Berry | Levitate | Timid | 28 HP / 32 Def / 248 SpA / 4 SpD / 196 Spe | Psychic, Ice Beam, Thunderbolt, Hidden Power [Fire]',
        ]),
    ], [
        '<b>Different here:</b> in the original game a bug gave every Dome opponent 3 IVs. This hack fixes it, so later opponents are faster and bulkier than the ones these records beat.',
    ]),
    ('palace', 'Battle Palace', [
        ('Singles', '224 wins', 'potatobagel', 'Lv. 50, emulator',
         'https://www.smogon.com/forums/posts/10618094', 'https://www.youtube.com/watch?v=0fGX-IasF9w',
         'Natures pick the moves, so each set is built around its nature. Sassy Salamence attacks almost every turn, and Choice Band locks it into something useful. Brave Snorlax attacks while healthy and rests when hurt, and Modest is the least bad nature for Calm Mind Suicune. Battles 1 to 42 were played with Sassy Metagross, Hasty Latios and Brave Swampert.', [
            'Salamence | Choice Band | Intimidate | Sassy | 252 Atk / 4 SpD / 252 Spe | Aerial Ace, Earthquake, Rock Slide, Brick Break',
            'Snorlax | Leftovers | Immunity | Brave | 36 HP / 220 Def / 252 SpD | Body Slam, Amnesia, Curse, Rest',
            'Suicune | Lum Berry | Pressure | Modest | 252 HP / 204 Def / 52 Spe | Surf, Rest, Calm Mind, Roar',
        ]),
        ('Doubles', '122 wins (140 with the Lv. 50 version)', 'derekrw', 'Lv. 100 set shown, real cartridge',
         'https://www.smogon.com/forums/posts/10720243', '',
         'Latios and Gyarados are Hasty: Substitute or attack while healthy, attack when hurt. Both ignore Metagross’s Earthquake.', [
            'Latios | Lum Berry | Levitate | Hasty | 12 HP / 28 Def / 252 SpA / 216 Spe | Psychic, Thunderbolt, Ice Beam, Substitute',
            'Metagross | Chesto Berry | Clear Body | Brave | 200 HP / 252 Atk / 16 SpD / 40 Spe | Meteor Mash, Shadow Ball, Earthquake, Rest',
            'Gyarados | Bright Powder | Intimidate | Hasty | 4 HP / 252 Atk / 176 SpD / 76 Spe | Hidden Power [Flying], Earthquake, Substitute, Surf',
        ]),
    ], [
    ]),
    ('arena', 'Battle Arena', [
        ('Singles', '317 wins', 'submenceisop', 'Lv. 50, emulator',
         'https://www.smogon.com/forums/posts/9540798', '',
         'You can’t switch and judges decide after three turns. Snorlax uses Yawn, then attacks and rests while the opponent sleeps, which wins the judging. Latios sweeps from behind a Substitute, and Medicham’s Endure + Reversal is the last resort. Order matters: Snorlax, Latios, Medicham.', [
            'Snorlax | Lum Berry | Thick Fat | Impish | 236 HP / 4 Atk / 244 Def / 20 SpD / 4 Spe | Yawn, Shadow Ball, Earthquake, Rest',
            'Latios | Petaya Berry | Levitate | Timid | 36 HP / 4 Def / 244 SpA / 4 SpD / 220 Spe | Substitute, Ice Beam, Thunderbolt, Psychic',
            'Medicham | Salac Berry | Pure Power | Adamant | 252 Atk / 4 Def / 252 Spe | Brick Break, Shadow Ball, Endure, Reversal',
        ]),
    ], [
        '<b>Different here:</b> Greta’s Gold team in this hack is Heracross, Deoxys (Speed) and Tyranitar, so the record holder’s “guaranteed win” against her doesn’t carry over.',
    ]),
    ('factory', 'Battle Factory', [
    ], [
        'You only use rentals, so there is no team to bring. The best streaks are <a href="https://www.smogon.com/forums/posts/10253232" target="_blank" rel="noopener">259 wins in doubles</a> (Goomer22, Lv. 100) and 210 in singles (Wildcat Formation, Lv. 100), both on emulator.',
    ]),
    ('pike', 'Battle Pike', [
        ('Singles', '1,163 rooms', 'submenceisop', 'Lv. 50, emulator',
         'https://www.smogon.com/forums/posts/9373683', '',
         'Blissey is the reason this works: Aromatherapy clears the status rooms and Softboiled can pass HP to the others between rooms. Latios sweeps, and Choice Band Swampert covers physical attackers and the double battle rooms.', [
            'Latios | Lum Berry | Levitate | Timid | 28 HP / 12 Def / 244 SpA / 4 SpD / 220 Spe | Calm Mind, Psychic, Thunderbolt, Ice Beam',
            'Swampert | Choice Band | Torrent | Adamant | 32 HP / 228 Atk / 80 Def / 168 Spe | Earthquake, Hidden Power [Rock], Return, Roar',
            'Blissey | Leftovers | Natural Cure | Bold | 252 HP / 252 Def / 4 Spe | Protect, Soft-Boiled, Toxic, Aromatherapy',
        ]),
    ], [
        '<b>Doors:</b> take “nostalgia” (a partial heal, or status that Aromatherapy fixes) and “whispering” (a free room or a double battle). Skip “Is it… a Trainer?” unless your team is already statused. Speedrunners only stop to ask for the hint on the last room or when the team is hurt.',
    ]),
    ('pyramid', 'Battle Pyramid', [
        ('Singles', '2,100 floors and still going', 'Ghost14196', 'Lv. 100, real cartridge',
         'https://www.smogon.com/forums/posts/10857588', '',
         'Salamence leads because Intimidate also lowers the wild encounter rate. Blissey heals the team and walls special attackers, and Latios finishes what Salamence can’t. This trio covers most rounds; the full run rotated the lead by round and always kept Blissey.', [
            'Blissey | Leftovers | Natural Cure | Bold | 252 HP / 252 Def / 4 Spe | Soft-Boiled, Seismic Toss, Counter, Toxic',
            'Salamence | Choice Band | Intimidate | Naughty | 252 Atk / 4 SpA / 252 Spe | Aerial Ace, Earthquake, Brick Break, Flamethrower',
            'Latios | Lum Berry | Levitate | Timid | 40 HP / 252 SpA / 216 Spe | Thunderbolt, Ice Beam, Psychic, Surf',
        ]),
    ], [
        'Your Pokémon start without held items. The ones on the cards are what to give them once you find them on the floors.',
        '<b>Different here:</b> wild battles in this hack are double battles, so Earthquake also hits your partner. Lead Salamence with Latios, which is immune to it, and keep Blissey in the back.',
    ]),
]

FACTORY_TIPS = [
    '<b>Draft order:</b> pick the lead first, then something that switches into what beats it. Water types and Pokémon with reliable recovery are safe picks, and Blissey is good in every round.',
    '<b>Picks speedrunners aim for:</b> Heracross, Aerodactyl and Kingdra in round 5; Starmie, Heracross and Swampert in round 6. Early on, Graveler, Combusken, Hitmonlee and Swellow.',
    '<b>Explosion and Destiny Bond</b> get you out of bad matchups. Don’t leave an Explosion user for last.',
    '<b>Your first rentals have better IVs</b> than what you swap for, and the gap grows each round. Swap freely early to raise the quality of your next draft, and less often later.',
    '<b>Ask for the hint.</b> If the next trainer has a favourite type, imagine facing a legendary of that type and swap if your team would lose to it.',
]
