"""
Official CBSE 2026-27 chapter lists (from cbseacademic.nic.in, read 15 Dec 2026) for
cbseclass9.com and cbseclass10.com. topic_picker.py uses them once a site's fixed topic
list is finished, so posts stay on real chapters of the right class.

Why: after 4 Dec 2026 the picker invented its own topics and wrote Class 8, 9 and 11
chapters "for CBSE Class 10" (and Class 10 chapters "for CBSE Class 9").

Each item: (subject, official chapter, words that show a title is on it, what the syllabus covers)
Class 9 moved to new NCERT books in 2026-27. Update this file each April.
"""
import re

CLASS9 = [
    ("Science", "Cell: The Building Block of Life", ["cell structure", "building block of life", "fundamental unit of life", "cell organelle"], "plant and animal cells, prokaryotic and eukaryotic cells, key organelles, permeability of membranes, diffusion and osmosis, cell division (mitosis and meiosis) and cancer"),
    ("Science", "Tissues in Action", ["tissue"], "meristematic and permanent plant tissues, epithelial, connective, muscular and nervous tissues, musculoskeletal system and its care"),
    ("Science", "Describing Motion Around Us", ["motion around us", "motion for cbse", "kinematic", "distance-time", "velocity-time", "describing motion"], "displacement, velocity, acceleration, distance-time and velocity-time graphs, equations of motion, uniform circular motion"),
    ("Science", "Exploring Mixtures and their Separation", ["mixture", "colloid", "separation"], "homogeneous and heterogeneous mixtures, solutions, suspensions, colloids, mass/volume percentage, crystallisation, distillation, chromatography, sublimation, centrifugation, coagulation"),
    ("Science", "How Forces Affect Motion", ["forces affect motion", "laws of motion", "newton's law"], "balanced and unbalanced forces, friction, Newton's three laws of motion"),
    ("Science", "Work, Energy, and Simple Machines", ["simple machine", "work and energy", "work, energy"], "work by a constant force, work-energy theorem, kinetic and potential energy, conservation of energy, levers and mechanical advantage"),
    ("Science", "Journey Inside the Atom", ["inside the atom", "structure of the atom", "atomic model", "isotope"], "Thomson, Rutherford and Bohr models, electron distribution up to 18 elements, valency, atomic number, mass number, isotopes, isobars"),
    ("Science", "Atomic Foundations of Matter", ["atomic foundations", "atoms and molecules", "chemical formula"], "law of conservation of mass, law of constant proportion, Dalton's theory, molecules, ions and ionic compounds, writing formulae, molecular mass, formula unit mass (NOT the mole concept)"),
    ("Science", "Sound Waves: Characteristics and Applications", ["sound"], "production and propagation of sound, characteristics of sound waves, reflection of sound, uses of ultrasound"),
    ("Science", "Reproduction: How Life Continues", ["reproduc"], "asexual and sexual reproduction, flower parts, pollination, fertilisation, seed dispersal, human reproductive systems, menstrual cycle, reproductive health, birth control"),
    ("Science", "Patterns in Life: Diversity and Classification", ["diversity", "classification of living", "five kingdom"], "importance of classification, five kingdoms, major divisions of plants and animals, binomial nomenclature, viruses"),
    ("Science", "Earth as a System: Energy, Matter, and Life", ["earth as a system", "biogeochemical", "carbon cycle", "nitrogen cycle"], "solar radiation, uneven heating of the Earth and winds, water, carbon, nitrogen and oxygen cycles, human impact"),
    ("Maths", "Number System", ["number system", "rational number", "irrational"], "rational numbers on the number line, density of rationals, decimal representation, irrational numbers, proof that root 2 and root 3 are irrational, square root spiral"),
    ("Maths", "Introduction to Polynomials", ["polynomial"], "degree of a polynomial, linear polynomials, linear growth and decay, slope and y-intercept of y = ax + b"),
    ("Maths", "Sequences and Progressions", ["sequence", "progression"], "explicit and recursive rules, arithmetic progressions (nth term), sum of first n natural numbers, geometric progressions (nth term), fractals"),
    ("Maths", "Exploring Algebraic Identities", ["algebraic identit", "factorisation"], "identities shown with geometry, factorisation using identities, algebra tiles, simplifying rational expressions"),
    ("Maths", "Linear Equations in Two Variables", ["linear equation"], "graph of a linear equation, pair of linear equations, graphical method, consistency, substitution and elimination"),
    ("Maths", "Coordinate Geometry", ["coordinate"], "Cartesian plane, distance between two points, midpoint of a line segment"),
    ("Maths", "Introduction to Euclid's Geometry: Axioms and Postulates", ["euclid"], "Baudhayana's Sulbasutras, Euclid's definitions, axioms and postulates"),
    ("Maths", "Lines and Angles", ["lines and angles", "parallel lines"], "intersecting lines, pairs of angles, theorems on parallel lines"),
    ("Maths", "Triangles: Congruence Theorems", ["triangle", "congruen"], "congruence conditions with proofs, theorems on triangles and their converses"),
    ("Maths", "4-gons (Quadrilaterals)", ["quadrilateral", "parallelogram", "midpoint theorem"], "properties of parallelograms, midpoint theorem, central symmetry"),
    ("Maths", "Circles", ["circle"], "chords and the angles they subtend, perpendicular bisectors of chords, angle subtended by an arc, cyclic points"),
    ("Maths", "Mensuration: Area and Perimeter", ["perimeter", "heron", "brahmagupta", "area of"], "perimeter of a circle and pi, arc length, area of a circle and sector, Heron's formula, Brahmagupta's formula"),
    ("Maths", "Mensuration: Surface Area and Volume", ["surface area", "volume"], "surface areas and volumes of spheres, hemispheres and right circular cones"),
    ("Maths", "Statistics", ["statistic", "mean, median"], "graphs of data, mean, median and mode"),
    ("Maths", "Introduction to Probability", ["probability"], "randomness, probability scale, experimental and theoretical probability, tree diagrams and tables"),
    ("Social Science", "Understanding Social Science", ["understanding social science"], "meaning and scope of Social Science, the Indian perspective"),
    ("Geography", "Shaping of the Earth's Surface", ["earth's surface", "plate tectonic", "weathering", "landform"], "plate tectonics, interior of the Earth, weathering and erosion, rivers, wind, glaciers and waves, landforms, earthquakes, landslides, avalanches, glacial lake floods"),
    ("Geography", "Atmosphere and Climate", ["atmosphere", "climate", "monsoon"], "structure and composition of the atmosphere, weather and climate, seasons of India and monsoon, climate change, floods, carbon footprint"),
    ("History", "Early Humans and Beginning of Civilisation", ["early human", "palaeolithic", "neolithic", "harappan", "mesopotamia"], "archaeological ages, Palaeolithic, Mesolithic and Neolithic life, beginning of farming, Harappan, Mesopotamian, Egyptian and Chinese civilisations"),
    ("History", "State and Society (up to 1000 CE)", ["state and society", "vedic age", "early empires"], "Vedic age, administration of early empires, educational institutions and knowledge traditions, trade routes, guilds and crafts"),
    ("Political Science", "Democracy", ["democracy", "democratic system"], "meaning, features and types of democracy, roots of democracy in India, challenges, democratic systems in the world"),
    ("Political Science", "Elections", ["election", "electoral"], "why elections matter, electoral systems, Delimitation Commission, Election Commission of India, constituencies and electoral rolls, party system"),
    ("Economics", "Building Blocks in Economics", ["building blocks in economics", "opportunity cost", "economic system"], "scarcity, opportunity cost, what, how and for whom to produce, market, planned and mixed economies, welfare economy"),
    ("Economics", "The Price Puzzle: What Drives the Market", ["price puzzle", "demand and supply", "what drives the market"], "laws of demand and supply, necessities and luxury goods, price ceilings, market failure, externalities, public goods"),
    ("Geography", "Oceans and Life", ["ocean", "tsunami", "cyclone"], "ocean relief, waves, tides and currents, marine resources, fishing and livelihoods, cyclones, tsunamis and warning systems, maritime rules"),
    ("Geography", "Life on Earth", ["life on earth", "biome", "biosphere reserve", "wildlife"], "biomes, biosphere reserves in India, forests, ecotourism, forest dwellers, forest and wildlife conservation"),
    ("History", "Resistance and Resilience (1000 CE to 1700 CE)", ["resistance and resilience", "bhakti", "forts and"], "resistance, alliances and confederacies, regional art, architecture, language and literature, Bhakti tradition, forts, growth of economy and state"),
    ("History", "India and the World-I (1900 BCE to 1200 CE)", ["india and the world"], "trade with Mesopotamia, Greece, Rome, China and Southeast Asia, cultural links, Indian medicine, mathematics and astronomy"),
    ("Political Science", "Authority", ["authority", "kautilya"], "roots of authority in Kautilya and Shukraniti, danda, nyaya and bala, justice and security in the Constitution, types of authority"),
    ("Economics", "From Ideas to Startups", ["startup", "start-up", "entrepreneur"], "what entrepreneurship is, creative destruction, start-up ecosystem in India, Make in India, MSMEs, business plan, basic accounting ideas"),
]

CLASS10 = [
    ("Science", "Chemical Reactions and Equations", ["chemical reaction", "redox"], "balancing equations, combination, decomposition, displacement, double displacement, precipitation, endothermic and exothermic reactions, oxidation and reduction"),
    ("Science", "Acids, Bases and Salts", ["acids, bases", "ph scale", "acid"], "indicators, properties, neutralisation, pH in everyday life, sodium hydroxide, bleaching powder, baking soda, washing soda, plaster of Paris"),
    ("Science", "Metals and Non-metals", ["metal"], "properties, reactivity series, ionic compounds, basic metallurgy, corrosion and its prevention"),
    ("Science", "Carbon and its Compounds", ["carbon", "hydrocarbon"], "covalent bonds, homologous series, nomenclature, chemical properties, ethanol and ethanoic acid, soaps and detergents"),
    ("Science", "Life Processes", ["life process", "nutrition", "excretion"], "nutrition, respiration, transport and excretion in plants and animals"),
    ("Science", "Control and Coordination", ["control and coordination", "nervous system", "hormone"], "tropic movements, plant hormones, nervous system, reflex action, animal hormones"),
    ("Science", "How do Organisms Reproduce?", ["reproduc"], "asexual and sexual reproduction in plants and animals, reproductive health, family planning"),
    ("Science", "Heredity", ["hered", "mendel"], "Mendel's laws of inheritance, sex determination (evolution is not assessed in the board exam)"),
    ("Science", "Light: Reflection and Refraction", ["light", "mirror", "lens", "refraction"], "spherical mirrors, mirror formula, laws of refraction, refractive index, lens formula, magnification, power of a lens"),
    ("Science", "The Human Eye and the Colourful World", ["human eye", "prism", "defects of vision"], "lens in the eye, defects of vision, prism, dispersion, scattering of light"),
    ("Science", "Electricity", ["electricity", "ohm", "resistor", "electric current for", "electric power"], "potential difference, Ohm's law, resistance and resistivity, series and parallel resistors, heating effect, electric power"),
    ("Science", "Magnetic Effects of Electric Current", ["magnetic"], "field lines, field of a conductor, coil and solenoid, Fleming's left hand rule, AC and DC, domestic circuits (motor, induction and generator are not assessed in the board exam)"),
    ("Science", "Our Environment", ["environment", "ozone", "food chain"], "ecosystem, ozone depletion, waste and its solutions, biodegradable and non-biodegradable substances"),
    ("Maths", "Real Numbers", ["real number", "hcf", "irrational"], "Fundamental Theorem of Arithmetic, proofs that root 2, root 3 and root 5 are irrational"),
    ("Maths", "Polynomials", ["polynomial"], "zeros of a polynomial, relation between zeros and coefficients of quadratic polynomials"),
    ("Maths", "Pair of Linear Equations in Two Variables", ["linear equation"], "graphical method, consistency, substitution and elimination, word problems"),
    ("Maths", "Quadratic Equations", ["quadratic"], "factorisation, quadratic formula, nature of roots, word problems"),
    ("Maths", "Arithmetic Progressions", ["arithmetic progression"], "nth term, sum of first n terms, daily life problems"),
    ("Maths", "Coordinate Geometry", ["coordinate"], "distance formula, section formula"),
    ("Maths", "Triangles", ["triangle", "similarity", "proportionality"], "Basic Proportionality Theorem with proof, criteria for similarity"),
    ("Maths", "Circles", ["circles for", "tangent"], "tangent is perpendicular to the radius, equal tangents from an outside point, with proofs"),
    ("Maths", "Introduction to Trigonometry and Identities", ["trigonometr"], "ratios of acute angles, values at standard angles, the identity sin2A + cos2A = 1 and its use"),
    ("Maths", "Heights and Distances", ["heights and distances", "angle of elevation"], "angles of elevation and depression, simple problems with 30, 45 and 60 degrees"),
    ("Maths", "Areas Related to Circles", ["areas related", "sector", "segment"], "areas of sectors and segments"),
    ("Maths", "Surface Areas and Volumes", ["surface area", "volume"], "combinations of two solids: cubes, cuboids, spheres, hemispheres, cylinders and cones"),
    ("Maths", "Statistics", ["statistic", "mean, median"], "mean, median and mode of grouped data"),
    ("Maths", "Probability", ["probability"], "classical definition, simple problems"),
    ("History", "The Rise of Nationalism in Europe", ["nationalism in europe"], "French Revolution and the nation, making of Germany and Italy, visualising the nation"),
    ("History", "Nationalism in India", ["nationalism in india"], "Khilafat and Non-Cooperation, Civil Disobedience, sense of collective belonging, map work"),
    ("History", "The Making of a Global World", ["global world"], "pre-modern world, conquest, disease and trade (subtopics 1 to 1.3 for the board exam; the rest is project work)"),
    ("History", "Print Culture and the Modern World", ["print culture"], "print in East Asia and Europe, print revolution and its impact, print in India"),
    ("Geography", "Resources and Development", ["resources and development"], "types of resources, resource planning, land use, soil types and conservation"),
    ("Geography", "Forest and Wildlife Resources", ["forest and wildlife"], "conservation of forest and wildlife, community and conservation"),
    ("Geography", "Water Resources", ["water resource"], "water scarcity, multi-purpose river projects, rainwater harvesting"),
    ("Geography", "Agriculture", ["agriculture", "cropping"], "types of farming, cropping pattern, major crops, reforms"),
    ("Geography", "Minerals and Energy Resources", ["mineral", "energy resource"], "types of minerals, conventional and non-conventional energy, conservation"),
    ("Geography", "Manufacturing Industries", ["manufacturing"], "importance, classification of industries, pollution and control"),
    ("Political Science", "Power-sharing", ["power sharing", "power-sharing"], "Belgium and Sri Lanka, why power sharing is desirable, forms of power sharing"),
    ("Political Science", "Federalism", ["federalism"], "what federalism is, how it works in India, decentralisation"),
    ("Political Science", "Gender, Religion and Caste", ["gender, religion"], "gender and politics, religion and politics, caste and politics"),
    ("Political Science", "Political Parties", ["political part"], "functions, need, national and state parties, challenges and reform"),
    ("Political Science", "Outcomes of Democracy", ["outcomes of democracy"], "accountable government, economic growth, inequality, dignity and freedom"),
    ("Economics", "Development", ["development for cbse", "per capita income"], "different goals, income and other criteria, public facilities, sustainability"),
    ("Economics", "Sectors of the Indian Economy", ["sectors of the"], "primary, secondary and tertiary sectors, organised and unorganised, public and private, GDP"),
    ("Economics", "Money and Credit", ["money and credit"], "double coincidence of wants, banks, terms of credit, formal and informal credit, self-help groups"),
    ("Economics", "Globalisation and the Indian Economy", ["globalisation"], "what globalisation is and what has enabled it (board exam part)"),
]

BY_DOMAIN = {"cbseclass9.com": ("9", CLASS9), "cbseclass10.com": ("10", CLASS10)}
NOT_SYLLABUS = re.compile(r"NEET|JEE|Class (?!9\b|10\b)\d+", re.I)


def matches(title, item):
    t = str(title).lower().replace("’", "'")
    return any(w in t for w in item[2]) or item[1].lower() in t


def syllabus_for(domain):
    """Class number and chapters for this site, or (None, [])."""
    return BY_DOMAIN.get(domain.replace("www.", ""), (None, []))


def next_chapters(domain, titles_newest_first, how_many=5):
    """Chapters this site has covered least; among equals the one not written for longest."""
    _, items = syllabus_for(domain)
    scored = []
    for i, it in enumerate(items):
        hits = [n for n, t in enumerate(titles_newest_first) if matches(t, it)]
        newest = hits[0] if hits else 10**6
        if hits and newest < 10:  # written in the last 10 posts: wait
            continue
        scored.append((len(hits), -newest, i, it))
    scored.sort(key=lambda x: x[:3])
    return [s[3] for s in scored[:how_many]]


def find(title, domain):
    for it in syllabus_for(domain)[1]:
        if matches(title, it):
            return it
    return None
