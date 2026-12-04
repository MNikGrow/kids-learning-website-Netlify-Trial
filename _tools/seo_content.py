# -*- coding: utf-8 -*-
"""Hand-written page content (NGSS-aligned since 29 Nov 2026) for the static SEO pages (US English, worldwide-friendly).
Used by _tools/build_seo_pages.py. Edit text here, then re-run the builder.

Each science topic maps to one adventure inside the game app (key = adventure name in index.html).
"""

GRADES = {
    1: dict(ord="1st", age="6–7", emoji="🌱"),
    2: dict(ord="2nd", age="7–8", emoji="💡"),
    3: dict(ord="3rd", age="8–9", emoji="📖"),
    4: dict(ord="4th", age="9–10", emoji="🚀"),
    5: dict(ord="5th", age="10–11", emoji="🔭"),
    6: dict(ord="6th", age="11–12", emoji="🧪"),
}

GRADE_INTRO = {1: '1st grade science in the Next Generation Science Standards (NGSS) covers light and sound, how plant and animal parts help them survive, how '
    'parents help their young, and patterns of the Sun, Moon and stars. These free games follow those units with big pictures and read-aloud '
    'questions.',
 2: '2nd grade NGSS science covers matter and materials, how plants depend on water, light and animals, habitats around the world, and how land and '
    "water change Earth's surface. Each game is short and picture-based, with a hint instead of a red X.",
 3: '3rd grade NGSS science covers forces and magnets, life cycles and inherited traits, how animals survive in groups and changing habitats '
    '(including fossils), and weather and climate. Each question ends with a short fact to remember.',
 4: '4th grade NGSS science covers energy and circuits, waves and how information travels, the structures plants and animals use to survive, and how '
    'weathering, erosion, earthquakes and volcanoes shape Earth.',
 5: "5th grade NGSS science covers the properties of matter, food webs and how energy flows from the Sun, Earth's systems and water, and the Sun, "
    'stars and gravity. Questions ask kids to explain, not just name things.',
 6: '6th grade (middle school) NGSS science covers cells and body systems, ecosystems and interactions, forces, motion and energy, weather and '
    'climate, and the Earth-Sun-Moon system (moon phases, eclipses and seasons). The games work as quick review before a test or as a class warm-up.'}

# slug, keyword (H1), meta, intro, try-at-home ideas, NGSS code + topic (empty ngss = health bonus topic)
TOPICS = {'Light & Sound': {'slug': 'light-and-sound-game-1st-grade',
                   'kw': 'Light and Sound Game for 1st Grade',
                   'meta': 'Free 1st grade light and sound game (NGSS 1-PS4): shadows, mirrors, light sources and vibrations. Picture quiz with '
                           'hints. No ads.',
                   'intro': 'This free game covers the 1st grade NGSS unit on light and sound: why we need light to see, how shadows form, what '
                            'mirrors do, and how vibrating objects make sound. Every question has pictures and a hint, so early readers can play on '
                            'their own.',
                   'home': ['Hold a rubber band tight and pluck it. Watch it vibrate and listen to the sound.',
                            'Make shadow puppets with a flashlight, then try a clear glass and a book. Which one makes a shadow?'],
                   'ngss': '1-PS4',
                   'ngss_label': 'Waves: Light and Sound'},
 'Plant & Animal Parts': {'slug': 'plant-and-animal-parts-game-1st-grade',
                          'kw': 'Plant and Animal Parts Game for 1st Grade',
                          'meta': 'Free 1st grade game on plant and animal parts (NGSS 1-LS1-1): roots, stems, leaves, wings, gills and more. '
                                  'Picture quiz, no ads.',
                          'intro': 'Kids learn how plant and animal parts help them survive: roots drink water, stems hold plants up, leaves make '
                                   'food, wings help birds fly and gills let fish breathe. It matches the 1st grade NGSS idea that body parts have '
                                   'jobs.',
                          'home': ['Pull up a weed and look at its roots, stem and leaves. What does each part do?',
                                   'Look at a bird, a cat and a fish in pictures. Which body parts help each one move?'],
                          'ngss': '1-LS1-1',
                          'ngss_label': 'Structure, Function, and Information Processing'},
 'Animal Parents & Babies': {'slug': 'animal-parents-and-babies-game-1st-grade',
                             'kw': 'Animal Parents and Babies Game for 1st Grade',
                             'meta': 'Free 1st grade game about animal parents and babies (NGSS 1-LS1-2, 1-LS3-1): how parents help young and why '
                                     'babies look like parents.',
                             'intro': 'This game explores how animal parents feed and protect their young, why babies call out, and how young '
                                      'animals look like their parents but are not exactly the same — the 1st grade NGSS life science ideas.',
                             'home': ['Look at family photos. Which features do you share with your parents?',
                                      'Watch a video of a mother bird feeding chicks and count the trips she makes.'],
                             'ngss': '1-LS1-2, 1-LS3-1',
                             'ngss_label': 'Structure, Function, and Information Processing'},
 'Sun, Moon & Stars': {'slug': 'sun-moon-and-stars-game-1st-grade',
                       'kw': 'Sun, Moon and Stars Game for 1st Grade',
                       'meta': 'Free 1st grade space game (NGSS 1-ESS1): patterns of the Sun, Moon and stars, day and night, and daylight in '
                               'different seasons. No ads.',
                       'intro': 'Kids discover the patterns in the sky from the 1st grade NGSS space unit: the Sun rises in the east, the Moon seems '
                                'to change shape, stars shine at night, and summer days are longer than winter days.',
                       'home': ['Draw the Moon every night for two weeks and compare the shapes.',
                                'Write down sunset time once a week. Are the days getting longer or shorter?'],
                       'ngss': '1-ESS1',
                       'ngss_label': 'Space Systems: Patterns and Cycles'},
 'Matter & Materials': {'slug': 'matter-and-materials-game-2nd-grade',
                        'kw': 'Matter and Materials Game for 2nd Grade',
                        'meta': "Free 2nd grade matter game (NGSS 2-PS1): solids and liquids, choosing materials, and changes you can or can't undo. "
                                'Picture quiz, no ads.',
                        'intro': 'This 2nd grade NGSS game helps kids sort solids and liquids, choose the best material for a job, and tell which '
                                 'changes can be reversed (melting ice) and which cannot (cooking an egg).',
                        'home': ['Freeze juice into ice pops, then let one melt. Can you freeze it again?',
                                 'Test which materials soak up water: paper towel, foil, cloth and plastic.'],
                        'ngss': '2-PS1',
                        'ngss_label': 'Structure and Properties of Matter'},
 'Plants, Pollinators & Seeds': {'slug': 'plants-and-pollinators-game-2nd-grade',
                                 'kw': 'Plants and Pollinators Game for 2nd Grade',
                                 'meta': 'Free 2nd grade game on what plants need, pollination and seed dispersal (NGSS 2-LS2). Picture quiz with '
                                         'fun facts. No ads.',
                                 'intro': 'Kids learn what plants need to grow and how animals help them: bees carry pollen between flowers, and '
                                          'birds and furry animals spread seeds. These are the 2nd grade NGSS ecosystem ideas.',
                                 'home': ['Grow two bean plants: one with water and light, one without water. Compare after a week.',
                                          'Wear an old sock over your shoe on a nature walk and see which seeds hitch a ride.'],
                                 'ngss': '2-LS2',
                                 'ngss_label': 'Interdependent Relationships in Ecosystems'},
 'Habitats Around the World': {'slug': 'animal-habitats-game-2nd-grade',
                               'kw': 'Animal Habitats Game for 2nd Grade',
                               'meta': 'Free 2nd grade habitats game (NGSS 2-LS4-1): nests, hives, burrows, deserts and ponds — where living things '
                                       'live and why. No ads.',
                               'intro': 'This game compares habitats — deserts, ponds, forests and underground burrows — and the living things that '
                                        'call them home, matching the 2nd grade NGSS standard on diversity of life in different habitats.',
                               'home': ['Visit a park and list the plants and animals you see in two different spots.',
                                        'Build a shoebox habitat for a toy animal and explain what it needs.'],
                               'ngss': '2-LS4-1',
                               'ngss_label': 'Interdependent Relationships in Ecosystems'},
 'Land & Water on Earth': {'slug': 'land-and-water-game-2nd-grade',
                           'kw': 'Land and Water Game for 2nd Grade',
                           'meta': 'Free 2nd grade earth science game (NGSS 2-ESS1, 2-ESS2): erosion, volcanoes, maps, oceans and the Grand Canyon. '
                                   'Picture quiz, no ads.',
                           'intro': 'Kids explore how land changes — slowly by wind and water erosion, or quickly by volcanoes and earthquakes — and '
                                    "where water is found on Earth. It follows the 2nd grade NGSS Earth's systems unit.",
                           'home': ['Build a sand hill and pour water down it. Watch erosion carve a path.',
                                    'Find your town, a river and an ocean on a map or globe.'],
                           'ngss': '2-ESS1, 2-ESS2',
                           'ngss_label': "Earth's Systems: Processes That Shape the Earth"},
 'Healthy Habits': {'slug': 'healthy-habits-game-for-kids',
                    'kw': 'Healthy Habits Game for Kids',
                    'meta': 'Free healthy habits game for kids: hand washing, brushing teeth, sleep, exercise and smart snacks. A health bonus '
                            'topic. No ads.',
                    'intro': 'A health bonus topic for early grades: why we wash our hands, brush twice a day, sleep well, cover sneezes and play '
                             'actively every day.',
                    'home': ['Sing “Happy Birthday” twice while washing hands — that is about 20 seconds.',
                             'Make a morning routine chart together with pictures.'],
                    'ngss': '',
                    'ngss_label': 'Health bonus (not NGSS)'},
 'Forces & Magnets': {'slug': 'forces-and-magnets-game-3rd-grade',
                      'kw': 'Forces and Magnets Game for 3rd Grade',
                      'meta': 'Free 3rd grade forces game (NGSS 3-PS2): pushes and pulls, patterns of motion, magnets, poles and compasses. Quiz '
                              'with hints. No ads.',
                      'intro': 'This game covers the 3rd grade NGSS forces unit: pushes and pulls change motion, some motion repeats in patterns, '
                               'and magnets attract or repel without touching.',
                      'home': ['Test 10 objects with a fridge magnet and sort them into “sticks” and “doesn’t stick”.',
                               'Time a swing going back and forth 10 times. Does it repeat in a pattern?'],
                      'ngss': '3-PS2',
                      'ngss_label': 'Forces and Interactions'},
 'Life Cycles & Traits': {'slug': 'life-cycles-game-3rd-grade',
                          'kw': 'Life Cycles Game for 3rd Grade',
                          'meta': 'Free 3rd grade life cycles and traits game (NGSS 3-LS1, 3-LS3): butterflies, frogs, seeds, inherited traits and '
                                  'learned behaviors.',
                          'intro': 'Kids learn the life cycles of plants, butterflies and frogs, and the difference between traits inherited from '
                                   'parents and behaviors that are learned — the 3rd grade NGSS life cycles and traits unit.',
                          'home': ['Plant a bean seed and draw it every two days to make a life cycle book.',
                                   'Make a family chart of eye and hair color. Which traits do relatives share?'],
                          'ngss': '3-LS1, 3-LS3',
                          'ngss_label': 'Inheritance and Variation of Traits: Life Cycles and Traits'},
 'Survival & Fossils': {'slug': 'adaptations-and-fossils-game-3rd-grade',
                        'kw': 'Adaptations and Fossils Game for 3rd Grade',
                        'meta': 'Free 3rd grade game on adaptations, animal groups, habitat change and fossils (NGSS 3-LS2, 3-LS4). Picture quiz, no '
                                'ads.',
                        'intro': 'This game explains how animals survive: living in groups, camouflage, body features suited to their habitat, and '
                                 'what fossils tell us about life long ago. It follows the 3rd grade NGSS ecosystems standards.',
                        'home': ['Press a shell or leaf into play dough to make a “fossil” print.',
                                 'Hide colored paper “bugs” on a green lawn. Which colors are hardest to find?'],
                        'ngss': '3-LS2, 3-LS4',
                        'ngss_label': 'Interdependent Relationships in Ecosystems'},
 'Weather & Climate': {'slug': 'weather-and-climate-game-3rd-grade',
                       'kw': 'Weather and Climate Game for 3rd Grade',
                       'meta': 'Free 3rd grade weather and climate game (NGSS 3-ESS2, 3-ESS3): thermometers, wind vanes, climates and staying safe '
                               'in storms. No ads.',
                       'intro': 'Kids learn the tools that measure weather, the difference between weather and climate, climates around the world, '
                                'and how people stay safe from hazards like tornadoes and floods — the 3rd grade NGSS weather unit.',
                       'home': ['Record the temperature at the same time every day for a week and graph it.',
                                'Make a simple wind vane with a straw, paper arrow and pencil.'],
                       'ngss': '3-ESS2, 3-ESS3',
                       'ngss_label': 'Weather and Climate'},
 'Energy': {'slug': 'energy-game-4th-grade',
            'kw': 'Energy Game for 4th Grade',
            'meta': 'Free 4th grade energy game (NGSS 4-PS3): speed and energy, collisions, circuits, heat, light and renewable energy. Quiz with '
                    'hints. No ads.',
            'intro': 'This game covers the 4th grade NGSS energy unit: faster objects have more energy, energy moves in collisions, circuits carry '
                     'electricity, and energy changes form into light, heat and sound.',
            'home': ['Roll two toy cars down ramps of different heights. Which one knocks a block farther?',
                     'Rub your hands together for 10 seconds and feel the heat from friction.'],
            'ngss': '4-PS3, 4-ESS3-1',
            'ngss_label': 'Energy'},
 'Waves & Information': {'slug': 'waves-game-4th-grade',
                         'kw': 'Waves Game for 4th Grade',
                         'meta': 'Free 4th grade waves game (NGSS 4-PS4): water waves, sound, how we see, echoes and sending codes. Picture quiz '
                                 'with hints. No ads.',
                         'intro': 'Kids explore waves — crests and troughs, sound vibrations, light reflecting into our eyes — and how patterns like '
                                  'Morse code and phone signals carry information, matching the 4th grade NGSS waves unit.',
                         'home': ['Float a cork in a tub and make waves. Does the cork travel or bob up and down?',
                                  'Send a message to a friend using flashlight flashes in a simple code.'],
                         'ngss': '4-PS4',
                         'ngss_label': 'Waves: Waves and Information'},
 'Animal & Plant Structures': {'slug': 'animal-and-plant-structures-game-4th-grade',
                               'kw': 'Animal and Plant Structures Game for 4th Grade',
                               'meta': 'Free 4th grade structures game (NGSS 4-LS1): animal senses, shells, thorns, roots and stems, and how the '
                                       'brain gets messages. No ads.',
                               'intro': 'This game shows how internal and external structures help plants and animals survive — thorns and shells '
                                        'protect, roots and stems move water, and senses send information to the brain — the 4th grade NGSS '
                                        'standard.',
                               'home': ['Do a blindfolded smell test with 5 kitchen spices.',
                                        'Put a celery stick in colored water and see the stem carry it to the leaves.'],
                               'ngss': '4-LS1',
                               'ngss_label': 'Structure, Function, and Information Processing'},
 'Earth Changes': {'slug': 'earth-changes-game-4th-grade',
                   'kw': 'Earth Changes Game for 4th Grade',
                   'meta': 'Free 4th grade earth science game (NGSS 4-ESS1, 4-ESS2, 4-ESS3): weathering, rock layers, earthquakes, volcanoes and '
                           'deltas. No ads.',
                   'intro': "Kids learn how Earth's surface changes: weathering breaks rock, erosion moves it, rock layers record history, and "
                            "earthquakes and volcanoes happen along plate edges. It follows the 4th grade NGSS Earth's systems unit.",
                   'home': ['Shake sugar cubes in a jar for a minute to see how rocks weather.',
                            'Stack colored play dough layers and cut them to model rock layers.'],
                   'ngss': '4-ESS1, 4-ESS2, 4-ESS3',
                   'ngss_label': "Earth's Systems: Processes That Shape the Earth"},
 'Matter & Its Properties': {'slug': 'matter-properties-game-5th-grade',
                             'kw': 'Properties of Matter Game for 5th Grade',
                             'meta': 'Free 5th grade matter game (NGSS 5-PS1): particles, states of water, mixtures, dissolving, conservation of '
                                     'mass and reactions. No ads.',
                             'intro': 'This 5th grade NGSS game covers matter made of tiny particles, states of water, separating mixtures, why '
                                      'total weight stays the same when things dissolve, and how reactions make new substances.',
                             'home': ['Weigh a cup of water and a spoon of salt, mix them, and weigh again.',
                                      'With an adult, mix baking soda and vinegar in a bottle and catch the gas in a balloon.'],
                             'ngss': '5-PS1',
                             'ngss_label': 'Structure and Properties of Matter'},
 'Food Webs & Energy': {'slug': 'food-webs-game-5th-grade',
                        'kw': 'Food Webs Game for 5th Grade',
                        'meta': 'Free 5th grade food web game (NGSS 5-LS1-1, 5-LS2-1): producers, consumers, decomposers and how plants grow from '
                                'air and water. No ads.',
                        'intro': 'Kids trace energy from the Sun through producers, consumers and decomposers, and learn that plants build their '
                                 'bodies mostly from air and water — the 5th grade NGSS matter and energy in ecosystems unit.',
                        'home': ['Draw a food web for your backyard or a park, starting with the Sun.',
                                 'Keep a slice of bread in a sealed bag for a week and watch decomposers (mold) at work — don’t open it.'],
                        'ngss': '5-PS3-1, 5-LS1-1, 5-LS2-1',
                        'ngss_label': 'Matter and Energy in Organisms and Ecosystems'},
 'Earth Systems & Water': {'slug': 'earth-systems-and-water-game-5th-grade',
                           'kw': "Earth's Systems and Water Game for 5th Grade",
                           'meta': "Free 5th grade Earth's systems game (NGSS 5-ESS2, 5-ESS3): water cycle, oceans, ice, Earth's spheres and "
                                   'protecting resources. No ads.',
                           'intro': "This game covers Earth's four systems — land, water, air and living things — where Earth's water is found, the "
                                    "water cycle, and how communities protect Earth's resources, following the 5th grade NGSS standards.",
                           'home': ['Make a water cycle in a sealed bag taped to a sunny window.',
                                    'Do a one-week home water audit and find two ways to save water.'],
                           'ngss': '5-ESS2, 5-ESS3',
                           'ngss_label': "Earth's Systems"},
 'Sun, Stars & Gravity': {'slug': 'sun-stars-and-gravity-game-5th-grade',
                          'kw': 'Sun, Stars and Gravity Game for 5th Grade',
                          'meta': 'Free 5th grade space game (NGSS 5-PS2-1, 5-ESS1): gravity, why the Sun looks bright, shadows, orbits and seasonal '
                                  'constellations. No ads.',
                          'intro': "Kids learn why the Sun looks brighter than other stars, how gravity pulls objects down, and how Earth's spin and "
                                   'orbit cause changing shadows and seasonal star patterns — the 5th grade NGSS space unit.',
                          'home': ['Trace a toy’s shadow with chalk at 9 am, noon and 3 pm.',
                                   'Find the Big Dipper in the night sky and check again in a month.'],
                          'ngss': '5-PS2-1, 5-ESS1',
                          'ngss_label': 'Space Systems: Stars and the Solar System'},
 'Healthy Eating': {'slug': 'nutrition-game-for-kids',
                    'kw': 'Nutrition Game for Kids',
                    'meta': 'Free nutrition game for kids: proteins, carbohydrates, vitamins, minerals, fiber, water and balanced meals. A health '
                            'bonus topic. No ads.',
                    'intro': 'A health bonus topic for older elementary kids: the main nutrients, what each one does, and how to build a balanced '
                             'meal.',
                    'home': ['Read a food label together and find the protein and fiber.', 'Plan one balanced dinner for the family.'],
                    'ngss': '',
                    'ngss_label': 'Health bonus (not NGSS)'},
 'Cells & Body Systems': {'slug': 'cells-and-body-systems-game-6th-grade',
                          'kw': 'Cells and Body Systems Game for 6th Grade',
                          'meta': 'Free 6th grade life science game (NGSS MS-LS1): cells, chloroplasts, digestion, heart, lungs and senses. Quiz '
                                  'with hints. No ads.',
                          'intro': 'This middle school NGSS game covers cells as the building blocks of life and how body systems work together — '
                                   'digestion, circulation, breathing and the senses.',
                          'home': ['Look at an onion skin under a magnifying glass or microscope.',
                                   'Measure your pulse at rest and after 1 minute of jumping jacks.'],
                          'ngss': 'MS-LS1',
                          'ngss_label': 'Structure, Function, and Information Processing'},
 'Ecosystems & Interactions': {'slug': 'ecosystems-game-6th-grade',
                               'kw': 'Ecosystems Game for 6th Grade',
                               'meta': 'Free 6th grade ecosystems game (NGSS MS-LS2): competition, mutualism, food webs, predators and how matter '
                                       'and energy move. No ads.',
                               'intro': 'Kids explore how living things interact — competition, mutualism and predation — and how matter cycles '
                                        'while energy flows through ecosystems, following the middle school NGSS standards.',
                               'home': ['Watch a bird feeder for 15 minutes and note which birds compete for food.',
                                        'Build a food web with string connecting cards of plants and animals.'],
                               'ngss': 'MS-LS2',
                               'ngss_label': 'Matter and Energy in Organisms and Ecosystems'},
 'Forces, Motion & Energy': {'slug': 'forces-and-motion-game-6th-grade',
                             'kw': 'Forces and Motion Game for 6th Grade',
                             'meta': 'Free 6th grade physics game (NGSS MS-PS2, MS-PS3): force pairs, friction, mass, potential energy and '
                                     'electromagnets. No ads.',
                             'intro': 'This middle school NGSS game covers equal and opposite forces, friction, how mass affects motion, potential '
                                      'and kinetic energy, and electromagnets.',
                             'home': ['Slide a book across carpet, wood and tile. Which surface has the most friction?',
                                      'With an adult, wrap wire around a nail and connect a battery to make an electromagnet.'],
                             'ngss': 'MS-PS2, MS-PS3',
                             'ngss_label': 'Forces and Interactions; Energy'},
 'Weather, Water & Climate': {'slug': 'weather-and-climate-game-6th-grade',
                              'kw': 'Weather and Climate Game for 6th Grade',
                              'meta': 'Free 6th grade weather game (NGSS MS-ESS2): water cycle energy, fronts, air pressure, ocean effects and '
                                      'climate vs weather. No ads.',
                              'intro': 'Kids learn what drives the water cycle, how air masses and fronts change the weather, why oceans moderate '
                                       'climate, and how scientists measure air pressure — the middle school NGSS weather and climate unit.',
                              'home': ['Track air pressure from a weather app for a week and compare it with the weather.',
                                       'Compare the yearly temperatures of a coastal city and an inland city.'],
                              'ngss': 'MS-ESS2',
                              'ngss_label': 'Weather and Climate'},
 'Moon, Eclipses & Seasons': {'slug': 'moon-phases-eclipses-and-seasons-game-6th-grade',
                              'kw': 'Moon Phases, Eclipses and Seasons Game for 6th Grade',
                              'meta': 'Free 6th grade space game (NGSS MS-ESS1-1): why the Moon has phases, how solar and lunar eclipses '
                                      'happen, and what causes seasons. No ads.',
                              'intro': 'Middle schoolers use the Sun, Earth and Moon as a moving model: why we see a crescent one week and a '
                                       'full moon two weeks later, why an eclipse needs a near-perfect lineup, and why Earth\u2019s tilt \u2014 '
                                       'not its distance from the Sun \u2014 gives us summer and winter.',
                              'how': ['Pick 6th Grade, then the Moon, Eclipses & Seasons adventure.',
                                      'Read the question and picture where the Sun, Earth and Moon are before you choose.',
                                      'Stuck? Tap the hint \u2014 it points to the part of the model to think about without giving the answer away.',
                                      'Read the short explanation after each answer; it is the fact to remember for the test.'],
                              'tip': 'Do the classic lamp-and-ball model together: in a dark room, one person holds a ball at arm\u2019s '
                                     'length and slowly turns in a circle around a lamp. Watching the lit part of the ball grow and shrink '
                                     'makes the phases click far faster than a diagram does, and lining the ball up with the lamp shows '
                                     'why eclipses are rare.',
                              'home': ['Sketch the Moon\u2019s shape each clear evening for two weeks and label waxing or waning.',
                                       'Look up today\u2019s sunrise and sunset times, then check again in a month. Is the day getting '
                                       'longer or shorter?'],
                              'ngss': 'MS-ESS1-1',
                              'ngss_label': 'Space Systems: the Earth-Sun-Moon system'}}

BRAIN = {  # id in BGAMES -> page
    "mem": dict(slug="memory-games-for-kids", name="Memory Lights", kw="Memory Games for Kids", skill="working memory",
        intro="Memory Lights is a free memory game for kids: lights flash in a pattern and your child repeats it. The pattern grows one step at a time, so kids stretch their working memory without getting stuck.",
        how=["Watch the lights flash.", "Tap them back in the same order.", "Each round adds one more light."]),
    "pat": dict(slug="pattern-games-for-kids", name="Pattern Train", kw="Pattern Games for Kids", skill="logic",
        intro="Pattern Train asks kids what comes next in a row of numbers or shapes. Spotting patterns is a core math and logic skill, and the train makes it feel like a game.",
        how=["Look at the carriages on the train.", "Find the rule (bigger, repeating, counting up).", "Pick the carriage that comes next."]),
    "odd": dict(slug="odd-one-out-game-for-kids", name="Odd One Out", kw="Odd One Out Game for Kids", skill="reasoning",
        intro="Odd One Out shows a set of pictures and asks which one doesn't belong. Kids practice sorting by color, shape, use or category — the same thinking used in science and math.",
        how=["Look at all the pictures.", "Find what most of them have in common.", "Tap the one that is different."]),
    "cnt": dict(slug="quick-math-games-for-kids", name="Quick Count", kw="Quick Math Games for Kids", skill="speed",
        intro="Quick Count is a fast counting and mental math game. Kids count objects and do quick sums against the clock, building number sense and speed.",
        how=["Count the objects or solve the sum.", "Tap the right answer before time runs out.", "Answer three in a row to level up."]),
    "foc": dict(slug="focus-games-for-kids", name="Focus Finder", kw="Focus and Attention Games for Kids", skill="attention",
        intro="Focus Finder hides one different picture in a busy grid. Kids train attention and visual scanning — useful for reading, puzzles and everyday tasks.",
        how=["Scan the grid carefully.", "Find the one picture that is different.", "Grids get bigger as your child improves."]),
    "shd": dict(slug="shadow-matching-game-for-kids", name="Shadow Match", kw="Shadow Matching Game for Kids", skill="spatial thinking",
        intro="Shadow Match asks kids to match a shape with its turned or flipped shadow. It builds spatial thinking, which supports geometry, building and map reading.",
        how=["Look at the colored shape.", "Imagine it turned or flipped.", "Pick the matching shadow."]),
}

ARCADE = {  # id -> page (qc..qk are question games; fc is the home-page Fruit Catch)
    "fc": dict(slug="fruit-catch-healthy-food-game", name="Fruit Catch", kw="Healthy Food Game for Kids",
        intro="Fruit Catch is a 5-minute healthy eating game: move the basket to catch fruits and vegetables and dodge the junk food. Kids learn to tell healthy and unhealthy food apart while they play.",
        how=["Move your finger or mouse to slide the basket left and right.", "Catch fruits, vegetables and stars to score points.", "Dodge the junk food — catching it costs points."],
        practice="Fast matching builds quick visual recognition — the same skill kids use to sort healthy from less-healthy choices without stopping to think it through.",
        tip="Ask what made a food “healthy” in the game afterward. The conversation teaches more than the score does."),
    "qc": dict(slug="answer-catch-science-game", name="Answer Catch", kw="Answer Catch Science Game",
        intro="Answers fall from the sky — catch the one that matches the science question. A fun way to review any grade's science topics.",
        how=["Read the science question at the top of the screen.", "Move to catch the answer that matches it as it falls.", "A new question appears after each catch."],
        practice="Catching the right answer under light time pressure is quick-retrieval practice: recalling a fact fast, not just recognizing it on a page.",
        tip="If your child catches the wrong answer, let them try the same question again instead of telling them the answer."),
    "qm": dict(slug="memory-match-science-game", name="Memory Match", kw="Science Memory Match Game",
        intro="Flip the cards and match each picture with its word. It mixes memory practice with science vocabulary.",
        how=["Tap a card to flip it face up.", "Tap a second card to look for a match.", "Matched pairs stay open; unmatched pairs flip back so you can try again."],
        practice="Matching pairs builds working memory — holding one card's position in mind while hunting for its match.",
        tip="There's no clock to beat in Memory Match, which makes it a calmer pick for a child who finds timed games stressful."),
    "qt": dict(slug="true-or-false-science-game", name="True or False", kw="True or False Science Game for Kids",
        intro="Kids decide quickly whether a science fact is true or false. It is a great quick check before a quiz or test.",
        how=["Read the science statement on screen.", "Tap True or False.", "Read the short explanation before the next statement appears."],
        practice="Quick true-or-false calls build the same judgment a test asks for: decide fast, then check the reasoning.",
        tip="Encourage your child to read the explanation even when they get it right — that's where the actual learning happens."),
    "qb": dict(slug="balloon-pop-science-game", name="Balloon Pop", kw="Balloon Pop Science Game",
        intro="Pop the balloon that carries the correct answer. Short rounds keep young kids engaged while they review.",
        how=["Watch several balloons float up, each carrying an answer.", "Tap the one with the correct answer before they drift off-screen.", "A new question appears after each pop."],
        practice="Spotting the right balloon among several wrong ones builds visual scanning and quick decision-making.",
        tip="Keep Balloon Pop sessions short — two or three minutes is plenty before switching to something else."),
    "qs": dict(slug="trail-quest-science-game", name="Trail Quest", kw="Trail Quest Science Game", grade=1,
        intro="Steer your pal along a trail to collect the right answers. Trail Quest is the special game for 1st grade.",
        how=["Read (or listen to) the question.", "Steer your pal left and right along the trail.", "Collect the answer that matches — picking a wrong one costs a life."],
        tip="If the trail feels too fast at first, watch one round together before your 1st grader takes over."),
    "qw": dict(slug="pop-up-pals-science-game", name="Pop-Up Pals", kw="Pop-Up Pals Science Game", grade=2,
        intro="Tap the pal who pops up holding the right answer — a whack-a-mole style review game. The special game for 2nd grade.",
        how=["Watch the pals pop up from their holes.", "Tap the pal holding the correct answer.", "The pace picks up a little each round, like whack-a-mole."],
        tip="If your 2nd grader keeps missing pals, slow down together and read each answer out loud before tapping."),
    "qr": dict(slug="road-dash-science-game", name="Road Dash", kw="Road Dash Science Game", grade=3,
        intro="Switch lanes and drive into the correct answer. Road Dash is the special game for 3rd grade.",
        how=["Read the question and the answers posted on each lane.", "Switch lanes to drive into the correct one.", "Dodge the wrong-answer lanes and obstacles."],
        tip="Road Dash moves fast, so it works best as a quick review after your 3rd grader has already seen the questions once."),
    "qx": dict(slug="rocket-blaster-science-game", name="Rocket Blaster", kw="Rocket Blaster Science Game", grade=4,
        intro="Fly a rocket and blast the right answer. The special game for 4th grade.",
        how=["Read the question as the rocket flies.", "Aim at the answer that matches it.", "Tap or drag to fire — each correct hit sends the rocket higher."],
        tip="Ask your 4th grader to say why an answer is right before they fire. That turns a quick tap into a real review."),
    "qz": dict(slug="lab-maze-science-game", name="Lab Maze", kw="Lab Maze Science Game", grade=5,
        intro="Find your way through a science-lab maze to the correct answer. The special game for 5th grade.",
        how=["Read the question, then look at the paths through the maze.", "Steer toward the answer that matches.", "Backtrack if a path leads to a wrong answer — there's no penalty for turning around."],
        tip="Lab Maze rewards thinking a path through over reacting fast — a good choice for a 5th grader who likes to reason things out."),
    "qk": dict(slug="slingshot-quest-science-game", name="Slingshot Quest", kw="Slingshot Quest Science Game", grade=6,
        intro="Aim, stretch and fling the ball at the right answer. The special game for 6th grade.",
        how=["Read the question.", "Pull back the slingshot and aim at the matching answer.", "Release to fire — harder questions appear as your child answers correctly."],
        tip="Slingshot Quest is built for middle-school review — try it the night before a test rather than as the first time your child sees the material."),
}
